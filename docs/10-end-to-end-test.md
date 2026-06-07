# End-to-End 테스트

## 이 단계에서 하는 일

Azure Function, Agent Playground, Routine Test run, 실제 Trigger, Notion Database 저장까지 전체 흐름을 검증합니다.

## 왜 필요한가

각 구성요소가 개별적으로 동작해도 전체 연결이 실패할 수 있습니다. OpenAPI Schema, Function Key, Notion 권한, Routine 실행 시점은 서로 다른 실패 지점을 갖습니다. End-to-End 테스트는 어디에서 문제가 생기는지 분리해 확인하는 과정입니다.

## 사전 조건

- Foundry Agent가 생성되어 있습니다.
- Foundry IQ와 Web Search가 연결되어 있습니다.
- Azure Function이 배포되어 있습니다.
- OpenAPI Tool이 Agent에 연결되어 있습니다.
- Routine이 생성되어 있습니다.
- Notion Database와 Connection이 준비되어 있습니다.

## 단계별 실습

### 1. Azure Function 단독 테스트

Function URL에 POST 요청을 보내 Notion 저장이 되는지 먼저 확인합니다.

```bash
curl -X POST "https://<FUNCTION_APP_NAME>.azurewebsites.net/api/create-briefing-page?code=<FUNCTION_KEY>" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Morning Briefing Function Test",
    "category": "AI",
    "summary": "Function 단독 테스트입니다.",
    "content_markdown": "# Function Test\n\nAzure Function이 Notion 페이지를 생성하는지 확인합니다."
  }'
```

성공하면 응답에 `notion_url`이 포함됩니다.

### 2. Agent Playground에서 Notion 저장 테스트

Agent Playground에서 다음 메시지를 입력합니다.

```text
테스트용 Morning Briefing을 짧게 작성하고 Notion에 저장해줘. 저장 후 URL을 알려줘.
```

Agent가 OpenAPI Tool을 호출하고 Notion URL을 반환하는지 확인합니다.

### 3. Routine Test run

Routine 화면에서 Test run을 실행합니다. 이 테스트는 스케줄을 기다리지 않고 Prompt가 Agent와 Tool까지 정상 실행되는지 확인합니다.

### 4. 실제 Trigger 테스트

현재 시간 기준 최소 7분에서 10분 뒤의 Cron으로 Routine을 새로 만들고 저장합니다. 지정 시간이 지난 뒤 실행 기록을 확인합니다.

```text
예: 현재 시간이 16:30이면 16:40 실행으로 설정
40 16 * * *
```

### 5. Notion Database 확인

Notion Database를 열고 새 행이 생성되었는지 확인합니다. 생성된 페이지를 열어 본문이 Morning Briefing 형태로 저장되었는지도 확인합니다.

## 성공 기준

| 테스트 | 성공 기준 |
| --- | --- |
| Azure Function 단독 테스트 | 응답에 `notion_url`이 포함됩니다. |
| Agent Playground 테스트 | Agent가 Notion 저장 후 URL을 반환합니다. |
| Routine Test run | 실행 기록이 Completed 상태입니다. |
| 실제 Trigger 테스트 | Trigger 시간 이후 실행 기록이 생성됩니다. |
| Notion Database 확인 | 새 행과 페이지 본문이 생성됩니다. |

최종적으로 다음 조건을 모두 만족해야 합니다.

- Notion Database에 새 행이 생성됩니다.
- 페이지 본문에 Morning Briefing이 저장됩니다.
- Agent 응답에 Notion URL이 반환됩니다.
- Routine 실행 기록이 Completed입니다.
- 실제 Trigger 시간 이후 새 Notion 페이지가 생성됩니다.

## 확인 방법

테스트 결과를 다음 순서로 확인합니다.

1. Function 응답 JSON
2. Agent Playground 응답
3. Routine 실행 기록
4. Notion Database 새 행
5. Notion 페이지 본문

## 자주 발생하는 문제

!!! failure "Routine만 실패함"
    Playground에서는 성공하지만 Routine에서 실패하면 Routine Prompt에 Tool 호출 지시가 빠졌거나, Routine 실행 시점에 필요한 Tool 권한이 연결되지 않았을 수 있습니다.

!!! failure "Notion URL은 반환되지만 본문이 이상함"
    Notion API는 Markdown을 자동 렌더링하지 않습니다. Markdown 표와 중첩 목록을 피하고, Function의 Notion Block 변환 로직을 개선하세요.

## 다음 단계

문제가 발생했다면 다음 트러블슈팅 문서에서 오류 메시지별 원인과 해결 방법을 확인합니다.
