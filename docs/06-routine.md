# Routine 설정

## 이 단계에서 하는 일

Routine을 생성해 Morning Briefing Agent가 정해진 시간에 자동 실행되도록 설정합니다. Custom Cron, Test run, 실제 Trigger 테스트까지 확인합니다.

## 왜 필요한가

Morning Briefing은 사용자가 매번 직접 실행하는 것보다 정해진 시간에 자동으로 생성되는 것이 자연스럽습니다. Routine은 Agentic App에서 시간 기반 실행을 담당합니다.

## 사전 조건

- Foundry Agent가 생성되어 있어야 합니다.
- Agent Instructions가 기본적으로 안정화되어 있어야 합니다.
- Web Search와 Knowledge 연결이 완료되어 있으면 더 좋은 테스트가 가능합니다.

## 단계별 실습

### 1. Routine 생성

Foundry에서 Routine 메뉴로 이동하고 새 Routine을 만듭니다. 실행 대상 Agent로 `morning-briefing-agent`를 선택합니다.

### 2. Custom Cron 설정

실습 중에는 실제 Trigger 테스트를 위해 현재 시간 기준 최소 7분에서 10분 뒤로 설정합니다.

!!! tip "실습 팁"
    Trigger 테스트는 최소 7~10분 뒤 시간으로 설정하는 것이 안전합니다. 너무 가까운 시간으로 설정하면 스케줄 등록이 완료되기 전에 시간이 지나갈 수 있습니다.

운영용 Cron 예시는 다음과 같습니다.

```text
0 9 * * *      매일 오전 9시
40 16 * * *    매일 16:40
*/5 * * * *    5분마다
```

### 3. Routine Prompt 작성

Routine Prompt에는 브리핑 생성뿐 아니라 Notion 저장 지시까지 포함합니다.

```text
오늘의 Morning Briefing을 생성하세요.

작업 순서:
1. Foundry IQ Knowledge Base에서 사용자 관심사, 브리핑 템플릿, 작성 스타일, 재무 안전 정책을 확인합니다.
2. 최신 AI, Microsoft Foundry, Agentic App, 개발자 도구 관련 정보는 Web Search로 확인합니다.
3. 개발자 관점, 기획자 관점, IT 전문가 관점을 분리해 브리핑 본문을 작성합니다.
4. 투자 조언, 매수/매도 추천, 수익률 예측은 하지 않습니다.
5. Markdown 형식으로 작성하되 Notion 저장을 위해 Markdown 표와 중첩 목록은 사용하지 않습니다.
6. OpenAPI Tool을 호출해 Notion Database에 브리핑 페이지를 저장합니다.

OpenAPI Tool 호출 시 JSON 필드:
- title: "Morning Briefing - YYYY-MM-DD"
- category: "AI"
- summary: 브리핑 전체를 2~3문장으로 요약한 내용
- content_markdown: 브리핑 본문만 포함

저장 성공 후 최종 응답에는 생성된 Notion URL만 명확히 포함하세요.
저장 실패 시 오류 원인과 확인해야 할 항목을 간단히 설명하세요.
```

### 4. Test run 실행

Routine 화면에서 Test run을 실행합니다. Test run은 스케줄을 기다리지 않고 Prompt가 Agent에서 실행되는지 확인하는 용도입니다.

### 5. 실제 Trigger 테스트

Custom Cron 시간을 현재 시간 기준 7분에서 10분 뒤로 설정하고 Routine을 저장합니다. 지정한 시간이 지난 뒤 실행 기록을 확인합니다.

!!! warning "주의"
    Routine Trigger는 생성 후 수정할 수 없습니다. 시간이 잘못되었거나 테스트 시간을 바꾸고 싶다면 기존 Routine을 삭제하고 새로 생성해야 합니다.

## 확인 방법

- Routine이 생성되어 있습니다.
- Test run이 Completed 상태로 끝납니다.
- 실제 Trigger 시간이 지난 뒤 실행 기록이 생성됩니다.
- OpenAPI Tool 연결 이후에는 Notion Database에 새 페이지가 생성됩니다.

## 자주 발생하는 문제

!!! failure "Routine은 Completed인데 결과 본문이 보이지 않음"
    일부 화면에서는 Response ID만 보이고 본문 확인이 어렵습니다. 실습에서는 결과 확인 위치를 Notion으로 설계하는 것이 좋습니다. 상세 Trace가 필요하면 Application Insights 연결을 검토하세요.

## 다음 단계

다음 문서에서는 Notion Database와 Connection을 준비합니다.
