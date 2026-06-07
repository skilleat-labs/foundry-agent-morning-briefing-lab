import azure.functions as func
import json
import os
import requests
from datetime import datetime, timezone

app = func.FunctionApp()

NOTION_VERSION = "2022-06-28"

def chunk_text(text: str, max_len: int = 1800) -> list[str]:
    if not text:
        return []
    return [text[i:i + max_len] for i in range(0, len(text), max_len)]


def rich_text(content: str) -> list[dict]:
    return [
        {
            "type": "text",
            "text": {
                "content": content[:1800]
            }
        }
    ]


def paragraph_block(text: str) -> dict:
    return {
        "object": "block",
        "type": "paragraph",
        "paragraph": {
            "rich_text": rich_text(text)
        }
    }


def heading_block(text: str, level: int) -> dict:
    block_type = {
        1: "heading_1",
        2: "heading_2",
        3: "heading_3"
    }.get(level, "heading_3")

    return {
        "object": "block",
        "type": block_type,
        block_type: {
            "rich_text": rich_text(text)
        }
    }


def bulleted_block(text: str) -> dict:
    return {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {
            "rich_text": rich_text(text)
        }
    }


def numbered_block(text: str) -> dict:
    return {
        "object": "block",
        "type": "numbered_list_item",
        "numbered_list_item": {
            "rich_text": rich_text(text)
        }
    }


def divider_block() -> dict:
    return {
        "object": "block",
        "type": "divider",
        "divider": {}
    }


def code_block(text: str) -> dict:
    return {
        "object": "block",
        "type": "code",
        "code": {
            "rich_text": rich_text(text[:1800]),
            "language": "markdown"
        }
    }


def is_markdown_table_line(line: str) -> bool:
    stripped = line.strip()
    return stripped.startswith("|") and stripped.endswith("|")


def flush_paragraph(buffer: list[str], blocks: list[dict]) -> None:
    if not buffer:
        return

    text = "\n".join(buffer).strip()
    if text:
        for chunk in chunk_text(text):
            blocks.append(paragraph_block(chunk))

    buffer.clear()


def build_notion_children(markdown: str) -> list[dict]:
    """
    Markdown을 Notion block 구조로 변환합니다.
    - # 제목      → heading_1
    - ## 제목     → heading_2
    - ### 제목    → heading_3
    - - 항목      → bullet list
    - 1. 항목     → numbered list
    - ---         → divider
    - Markdown 표 → code block
    - 일반 문장   → paragraph
    """
    blocks = []
    paragraph_buffer = []
    table_buffer = []

    lines = markdown.splitlines()

    for raw_line in lines:
        line = raw_line.rstrip()
        stripped = line.strip()

        if len(blocks) >= 90:
            break

        # 빈 줄이면 문단 종료
        if not stripped:
            flush_paragraph(paragraph_buffer, blocks)

            if table_buffer:
                blocks.append(code_block("\n".join(table_buffer)))
                table_buffer.clear()

            continue

        # Markdown 표는 code block으로 보존
        if is_markdown_table_line(stripped):
            flush_paragraph(paragraph_buffer, blocks)
            table_buffer.append(stripped)
            continue

        if table_buffer:
            blocks.append(code_block("\n".join(table_buffer)))
            table_buffer.clear()

        # 구분선
        if stripped in ["---", "***", "___"]:
            flush_paragraph(paragraph_buffer, blocks)
            blocks.append(divider_block())
            continue

        # 제목
        if stripped.startswith("# "):
            flush_paragraph(paragraph_buffer, blocks)
            blocks.append(heading_block(stripped[2:].strip(), 1))
            continue

        if stripped.startswith("## "):
            flush_paragraph(paragraph_buffer, blocks)
            blocks.append(heading_block(stripped[3:].strip(), 2))
            continue

        if stripped.startswith("### "):
            flush_paragraph(paragraph_buffer, blocks)
            blocks.append(heading_block(stripped[4:].strip(), 3))
            continue

        # bullet list
        if stripped.startswith("- ") or stripped.startswith("* "):
            flush_paragraph(paragraph_buffer, blocks)
            blocks.append(bulleted_block(stripped[2:].strip()))
            continue

        # numbered list: "1. 내용"
        if len(stripped) > 3 and stripped[0].isdigit() and ". " in stripped[:5]:
            flush_paragraph(paragraph_buffer, blocks)
            text = stripped.split(". ", 1)[1].strip()
            blocks.append(numbered_block(text))
            continue

        # 일반 문장
        paragraph_buffer.append(stripped)

    flush_paragraph(paragraph_buffer, blocks)

    if table_buffer and len(blocks) < 90:
        blocks.append(code_block("\n".join(table_buffer)))

    return blocks[:90]
@app.route(route="create-briefing-page", methods=["POST"], auth_level=func.AuthLevel.FUNCTION)
def create_briefing_page(req: func.HttpRequest) -> func.HttpResponse:
    notion_token = os.getenv("NOTION_TOKEN")
    notion_database_id = os.getenv("NOTION_DATABASE_ID")

    if not notion_token or not notion_database_id:
        return func.HttpResponse(
            json.dumps({
                "error": "Missing NOTION_TOKEN or NOTION_DATABASE_ID"
            }, ensure_ascii=False),
            status_code=500,
            mimetype="application/json"
        )

    try:
        body = req.get_json()
    except ValueError:
        return func.HttpResponse(
            json.dumps({"error": "Invalid JSON body"}, ensure_ascii=False),
            status_code=400,
            mimetype="application/json"
        )

    title = body.get("title") or f"Morning Briefing - {datetime.now().strftime('%Y-%m-%d')}"
    content_markdown = body.get("content_markdown") or ""
    summary = body.get("summary") or content_markdown[:500]
    category = body.get("category") or "AI"
    today = datetime.now(timezone.utc).date().isoformat()

    notion_payload = {
        "parent": {
            "database_id": notion_database_id
        },
        "properties": {
            "Name": {
                "title": [
                    {
                        "text": {
                            "content": title[:2000]
                        }
                    }
                ]
            },
            "Date": {
                "date": {
                    "start": today
                }
            },
            "Category": {
                "select": {
                    "name": category
                }
            },
            "Summary": {
                "rich_text": [
                    {
                        "text": {
                            "content": summary[:1800]
                        }
                    }
                ]
            }
        },
        "children": build_notion_children(content_markdown)
    }

    response = requests.post(
        "https://api.notion.com/v1/pages",
        headers={
            "Authorization": f"Bearer {notion_token}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": "application/json"
        },
        json=notion_payload,
        timeout=20
    )

    if response.status_code >= 400:
        return func.HttpResponse(
            json.dumps({
                "error": "Notion API error",
                "status_code": response.status_code,
                "details": response.text
            }, ensure_ascii=False),
            status_code=500,
            mimetype="application/json"
        )

    result = response.json()

    return func.HttpResponse(
        json.dumps({
            "notion_url": result.get("url"),
            "page_id": result.get("id"),
            "message": "Notion page created successfully"
        }, ensure_ascii=False),
        status_code=200,
        mimetype="application/json"
    )
