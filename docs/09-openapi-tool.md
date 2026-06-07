# OpenAPI Tool 연결

## 이 단계에서 하는 일

Foundry Agent에 Azure Function을 OpenAPI Tool로 연결합니다. Agent는 이 Tool을 호출해 Notion Database에 Morning Briefing을 저장합니다.

## 왜 필요한가

Agent가 외부 시스템에 작업을 수행하려면 명확한 API 계약이 필요합니다. OpenAPI Tool은 Agent에게 어떤 endpoint를 어떤 JSON 형식으로 호출해야 하는지 알려줍니다.

## 사전 조건

- Azure Function App이 배포되어 있어야 합니다.
- Function URL과 Function Key를 확인할 수 있어야 합니다.
- Agent가 생성되어 있어야 합니다.

## 단계별 실습

### 1. Tool 추가

Foundry Agent 설정에서 다음 경로로 이동합니다.

```text
Tools -> Add -> Custom -> OpenAPI Tool
```

Tool 이름과 설명은 다음처럼 입력합니다.

```text
Name: create_notion_briefing_page
Description: Morning Briefing Markdown content를 Notion Database 페이지로 저장하고 생성된 Notion URL을 반환합니다.
```

### 2. Authentication 설정

Authentication은 Anonymous로 선택합니다. Function Key는 OpenAPI 서버 URL의 query parameter `code`로 전달합니다.

```text
https://<FUNCTION_APP_NAME>.azurewebsites.net/api?code=<FUNCTION_KEY>
```

!!! warning "주의"
    Function Key는 Secret입니다. 문서, 화면 캡처, 저장소에 실제 값을 넣지 말고 `<FUNCTION_KEY>` placeholder로 표시하세요.

### 3. OpenAPI Schema 입력

OpenAPI Tool에는 JSON 형식의 Schema를 입력합니다. YAML을 입력하면 `Invalid JSON format` 오류가 발생할 수 있습니다.

```json
{
  "openapi": "3.0.0",
  "info": {
    "title": "Morning Briefing Notion API",
    "version": "1.0.0"
  },
  "servers": [
    {
      "url": "https://<FUNCTION_APP_NAME>.azurewebsites.net/api"
    }
  ],
  "paths": {
    "/create-briefing-page": {
      "post": {
        "operationId": "createBriefingPage",
        "summary": "Create a Notion page for a morning briefing",
        "description": "Creates a Notion database page from briefing markdown and returns the Notion page URL.",
        "parameters": [
          {
            "name": "code",
            "in": "query",
            "required": true,
            "schema": {
              "type": "string",
              "example": "<FUNCTION_KEY>"
            }
          }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "title",
                  "content_markdown"
                ],
                "properties": {
                  "title": {
                    "type": "string"
                  },
                  "category": {
                    "type": "string",
                    "default": "AI"
                  },
                  "summary": {
                    "type": "string"
                  },
                  "content_markdown": {
                    "type": "string"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Notion page created",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "notion_url": {
                      "type": "string"
                    },
                    "page_id": {
                      "type": "string"
                    },
                    "message": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

### 4. Agent Instructions에 Tool 호출 지시 추가

Agent Instructions에 다음 내용을 추가합니다.

```text
Morning Briefing 생성이 끝나면 create_notion_briefing_page Tool을 호출해 Notion Database에 저장합니다.
Tool 호출 시 title, category, summary, content_markdown 필드를 채웁니다.
content_markdown에는 사용자가 읽을 브리핑 본문만 넣고, JSON 설명이나 Tool 호출 과정을 넣지 않습니다.
Notion 저장용 본문에는 Markdown 표를 사용하지 않습니다.
Tool 응답의 notion_url을 최종 응답에 포함합니다.
```

### 5. Playground에서 Tool 테스트

다음 메시지로 Tool 호출을 테스트합니다.

```text
테스트용 Morning Briefing을 짧게 작성하고 Notion에 저장해줘. 저장 후 URL을 알려줘.
```

## 확인 방법

- OpenAPI Tool이 Agent Tools에 추가되어 있습니다.
- Schema 입력 시 Invalid JSON 오류가 발생하지 않습니다.
- Playground 테스트 후 Notion Database에 새 페이지가 생성됩니다.
- Agent 응답에 Notion URL이 포함됩니다.

## 자주 발생하는 문제

!!! failure "Invalid JSON format"
    OpenAPI Tool 입력란에 YAML을 넣으면 오류가 날 수 있습니다. OpenAPI 3.0 Schema를 JSON 형식으로 입력하세요.

!!! failure "Function 호출은 됐지만 Notion 저장 실패"
    OpenAPI Schema 문제가 아니라 Azure Function 또는 Notion 권한 문제일 수 있습니다. Function 단독 테스트를 먼저 다시 진행하세요.

## 다음 단계

다음 문서에서는 Function 단독 테스트부터 Routine 실제 Trigger까지 End-to-End로 검증합니다.
