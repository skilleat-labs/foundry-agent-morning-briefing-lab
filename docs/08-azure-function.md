# Azure Function

## 이 단계에서 하는 일

Notion API를 호출하는 Azure Function App을 만들고 배포합니다. 이 Function은 Agent가 직접 Secret을 알지 않아도 Notion Database에 페이지를 생성할 수 있게 해줍니다.

## 왜 필요한가

Notion Token을 Agent Prompt에 넣으면 Secret이 대화와 로그에 노출될 수 있습니다. Azure Function은 Secret을 환경 변수로 보관하고, Agent에게는 OpenAPI Tool 호출 인터페이스만 제공합니다. 또한 Markdown을 Notion Block으로 변환하는 로직을 Function 안에서 관리할 수 있습니다.

## 사전 조건

- VS Code와 Azure Functions Extension이 설치되어 있어야 합니다.
- Python 3.11 또는 3.12 환경이 준비되어 있어야 합니다.
- Azure Function App을 생성할 권한이 있어야 합니다.
- Notion Token과 Database ID를 준비해두어야 합니다.

## 단계별 실습

### 1. Function App 생성

VS Code Azure Functions Extension에서 새 Function App을 만듭니다. Runtime은 Python을 선택하고, Hosting은 Flex Consumption 또는 Consumption을 선택합니다.

```text
Runtime: Python
Hosting: Flex Consumption 또는 Consumption
```

### 2. 파일 구조 준비

Function 프로젝트의 기본 파일 구조는 다음과 같습니다.

```text
function_app.py
host.json
requirements.txt
```

`requirements.txt`에는 다음 패키지가 필요합니다.

```text
azure-functions
requests
```

### 3. 환경 변수 설정

Azure Portal의 Function App Configuration 또는 VS Code의 Application Settings에서 다음 환경 변수를 추가합니다.

```text
NOTION_TOKEN
NOTION_DATABASE_ID
```

잘못된 예는 다음과 같습니다.

```text
이름: <NOTION_DATABASE_ID>
```

올바른 예는 다음과 같습니다.

```text
이름: NOTION_DATABASE_ID
값: <NOTION_DATABASE_ID>
```

!!! warning "주의"
    Database ID 값을 환경 변수 이름으로 넣는 실수가 자주 발생합니다. 이름은 항상 `NOTION_DATABASE_ID`이고, 값에 실제 Database ID를 넣어야 합니다.

### 4. Python 코드 예시

다음 코드는 Notion Database에 페이지를 만들고, Markdown 본문을 간단한 Notion Block으로 변환하는 예시입니다. Secret 값은 코드에 넣지 않습니다.

```python
import azure.functions as func
import json
import os
import requests
from datetime import datetime, timezone

app = func.FunctionApp()
NOTION_VERSION = "2022-06-28"


def rich_text(content: str) -> list[dict]:
    return [{"type": "text", "text": {"content": content[:1800]}}]


def paragraph_block(text: str) -> dict:
    return {
        "object": "block",
        "type": "paragraph",
        "paragraph": {"rich_text": rich_text(text)}
    }


def build_notion_children(markdown: str) -> list[dict]:
    blocks = []
    for line in markdown.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        blocks.append(paragraph_block(stripped))
        if len(blocks) >= 90:
            break
    return blocks


@app.route(route="create-briefing-page", methods=["POST"], auth_level=func.AuthLevel.FUNCTION)
def create_briefing_page(req: func.HttpRequest) -> func.HttpResponse:
    notion_token = os.getenv("NOTION_TOKEN")
    notion_database_id = os.getenv("NOTION_DATABASE_ID")

    if not notion_token or not notion_database_id:
        return func.HttpResponse(
            json.dumps({"error": "Missing NOTION_TOKEN or NOTION_DATABASE_ID"}, ensure_ascii=False),
            status_code=500,
            mimetype="application/json"
        )

    body = req.get_json()
    title = body.get("title") or f"Morning Briefing - {datetime.now().strftime('%Y-%m-%d')}"
    content_markdown = body.get("content_markdown") or ""
    summary = body.get("summary") or content_markdown[:500]
    category = body.get("category") or "AI"
    today = datetime.now(timezone.utc).date().isoformat()

    notion_payload = {
        "parent": {"database_id": notion_database_id},
        "properties": {
            "Name": {"title": [{"text": {"content": title[:2000]}}]},
            "Date": {"date": {"start": today}},
            "Category": {"select": {"name": category}},
            "Summary": {"rich_text": [{"text": {"content": summary[:1800]}}]}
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
            json.dumps({"error": "Notion API error", "details": response.text}, ensure_ascii=False),
            status_code=500,
            mimetype="application/json"
        )

    result = response.json()
    return func.HttpResponse(
        json.dumps({"notion_url": result.get("url"), "page_id": result.get("id")}, ensure_ascii=False),
        status_code=200,
        mimetype="application/json"
    )
```

### 5. VS Code에서 배포

Azure Functions Extension에서 Deploy to Function App을 선택합니다. 배포가 완료되면 Function URL을 가져옵니다.

```text
https://<FUNCTION_APP_NAME>.azurewebsites.net/api/create-briefing-page?code=<FUNCTION_KEY>
```

### 6. Function 테스트

다음 JSON으로 Function을 테스트합니다.

```json
{
  "title": "Morning Briefing - 2026-06-07",
  "category": "AI",
  "summary": "테스트 브리핑입니다. Azure Function과 Notion API 연결을 확인합니다.",
  "content_markdown": "# Morning Briefing\n\n## 핵심 요약\nAzure Function이 Notion Database에 페이지를 생성하는지 확인합니다."
}
```

## 확인 방법

- Function App이 Azure에 배포되어 있습니다.
- `NOTION_TOKEN`, `NOTION_DATABASE_ID` 환경 변수가 설정되어 있습니다.
- Function URL로 POST 요청을 보내면 Notion Database에 새 페이지가 생성됩니다.
- 응답 JSON에 `notion_url`이 포함됩니다.

## 자주 발생하는 문제

!!! failure "Missing NOTION_TOKEN or NOTION_DATABASE_ID"
    Function App 환경 변수 이름을 확인하세요. 특히 Database ID 값을 변수 이름 칸에 넣는 실수가 많습니다.

!!! failure "Notion API error"
    Notion Connection이 Database에 연결되어 있는지, Database 컬럼명이 정확한지, Token이 올바른지 확인합니다.

## 다음 단계

다음 문서에서는 이 Function을 Foundry Agent의 OpenAPI Tool로 연결합니다.
