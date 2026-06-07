# 트러블슈팅

## 이 단계에서 하는 일

실습 중 자주 발생하는 오류를 오류 메시지, 발생 위치, 원인, 해결 방법 기준으로 정리합니다. 실제 실습에서는 권한, 인덱싱, OpenAPI 입력 형식, Notion Database 구조 문제를 자주 만나게 됩니다.

## 왜 필요한가

Agentic App은 여러 서비스가 연결되어 있기 때문에 한 곳의 오류가 다른 곳의 문제처럼 보일 수 있습니다. 예를 들어 Routine이 Completed여도 Notion 저장 결과가 없을 수 있고, Function은 정상이어도 Notion Database 컬럼명 때문에 실패할 수 있습니다.

## 트러블슈팅 표

| 오류 메시지 / 증상 | 발생 위치 | 원인 | 해결 방법 |
| --- | --- | --- | --- |
| Blob 파일을 바꿨는데 Foundry IQ가 예전 내용을 답함 | Foundry IQ, Agent Playground | 인덱스 재동기화 지연 또는 기존 Knowledge Base 캐시 | 파일명을 `v2`로 바꾸어 업로드하고 Knowledge Source 재동기화를 실행합니다. 그래도 반영되지 않으면 Knowledge Base를 재생성하고 새 채팅에서 테스트합니다. |
| Project Managed Identity is not supported | Foundry IQ Knowledge Source 연결 | Foundry IQ 연결 인증 방식이 현재 리소스 구성과 맞지 않음 | Switch authentication에서 Microsoft Entra ID 또는 API Key 인증으로 변경한 뒤 다시 연결합니다. |
| MCP 403 Forbidden | Agent가 Foundry IQ Knowledge Base MCP endpoint 호출 | Foundry Agent 또는 Foundry Project Managed Identity가 Azure AI Search 인덱스를 읽을 권한이 부족함 | Azure AI Search IAM에서 Foundry Project Managed Identity에 Search Index Data Reader 권한을 부여합니다. 권한 반영 후 새 채팅에서 다시 테스트합니다. |
| Routine trigger cannot be changed after creation | Routine 설정 | Routine Trigger는 생성 후 수정할 수 없음 | 기존 Routine을 삭제하고 원하는 Cron으로 새 Routine을 생성합니다. 테스트 시간은 현재 시간 기준 7~10분 뒤로 잡습니다. |
| Routine이 Completed인데 결과 본문이 안 보임 | Routine 실행 기록 | Response ID는 생기지만 UI에서 본문 확인이 제한적일 수 있음. Tracing은 App Insights 연결이 필요할 수 있음 | 결과 확인 위치를 Notion으로 설계합니다. 상세 실행 추적이 필요하면 Application Insights를 연결합니다. |
| Summary is not a property that exists | Azure Function, Notion API | Notion Database에 `Summary` 컬럼명이 정확히 없음 | Notion Database의 실제 컬럼명을 `Summary`로 변경합니다. Text 또는 Rich text 타입인지 확인합니다. |
| Invalid JSON format | OpenAPI Tool Schema 입력 | OpenAPI Tool에 YAML을 입력했거나 JSON 문법이 깨짐 | OpenAPI 3.0 Schema를 JSON 형식으로 입력합니다. 따옴표, 쉼표, 중괄호를 검증합니다. |
| Notion에 글이 깨져 보임 | Notion Database 페이지 본문 | Notion API는 Markdown을 자동 렌더링하지 않음 | Agent에게 Markdown 표와 중첩 목록을 쓰지 않도록 지시합니다. Function에서 heading, paragraph, list 등 Notion Block 변환 로직을 추가합니다. |
| Missing NOTION_TOKEN or NOTION_DATABASE_ID | Azure Function | Function App 환경 변수가 없거나 이름이 잘못됨 | Azure Function Configuration에서 `NOTION_TOKEN`, `NOTION_DATABASE_ID` 이름으로 설정했는지 확인하고 Function App을 재시작합니다. |
| Notion API error 404 | Azure Function, Notion API | Database ID가 틀렸거나 Connection이 Database에 연결되지 않음 | Database URL에서 ID를 다시 추출하고, Notion Database 메뉴에서 Connection을 추가합니다. |
| Notion API error 400 | Azure Function, Notion API | Notion property 타입 또는 payload 구조가 Database와 맞지 않음 | `Name`은 Title, `Date`는 Date, `Category`는 Select, `Summary`는 Text/Rich text인지 확인합니다. |
| Agent가 Tool을 호출하지 않음 | Agent Playground, Routine | Instructions 또는 Routine Prompt에 저장 지시가 약함 | "브리핑 생성 후 OpenAPI Tool을 호출해 Notion Database에 저장"이라는 지시를 Agent Instructions와 Routine Prompt에 모두 넣습니다. |

## 확인 방법

오류가 발생하면 다음 순서로 범위를 좁힙니다.

1. Function 단독 호출이 성공하는지 확인합니다.
2. Notion Database 컬럼과 Connection을 확인합니다.
3. OpenAPI Tool Schema가 JSON으로 유효한지 확인합니다.
4. Agent Playground에서 Tool 호출이 되는지 확인합니다.
5. Routine Test run과 실제 Trigger를 각각 확인합니다.

## 자주 발생하는 문제

!!! tip "실습 팁"
    전체 흐름이 실패하면 Routine부터 보지 말고 Azure Function 단독 테스트부터 확인하세요. 가장 바깥의 자동화보다 가장 안쪽의 API 호출이 먼저 안정화되어야 합니다.

!!! warning "주의"
    권한을 부여한 직후에는 반영에 시간이 걸릴 수 있습니다. IAM 변경 후 같은 채팅에서 계속 테스트하면 캐시된 실패처럼 보일 수 있으니 새 채팅 또는 새 실행으로 확인하세요.

## 다음 단계

오류를 해결했다면 운영 비용을 검토하고, 실습 이후 어떤 아키텍처로 유지할지 결정합니다.
