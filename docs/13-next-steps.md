# 다음 단계

## 이 단계에서 하는 일

기본 Morning Briefing Agent를 완성한 뒤 확장할 수 있는 방향을 정리합니다. 실습을 발표 데모로 끝내지 않고 실제 업무 자동화로 발전시키려면 운영, 배포, 관찰성, 비용 알림까지 함께 고려해야 합니다.

## 확장 방향

### File Search 버전으로 최적화

문서 수가 적고 비용을 줄이고 싶다면 Foundry IQ와 Azure AI Search 대신 File Search 기반 구성을 검토합니다. 개인 자동화나 소규모 팀에서는 이 방식이 더 현실적일 수 있습니다.

### Teams 또는 Outlook으로 링크 전달

Notion URL을 생성한 뒤 Teams 채널이나 Outlook 메일로 전달하면 사용자가 Notion을 직접 열지 않아도 브리핑을 받을 수 있습니다. 이 경우 Azure Function에 Teams Webhook 또는 Microsoft Graph 호출을 추가할 수 있습니다.

### Application Insights로 Traces 연결

Routine 실행 기록만으로는 Agent 내부 실행과 Tool 호출 흐름을 충분히 보기 어렵습니다. Application Insights를 연결하면 실패 지점, 응답 시간, Function 오류를 더 체계적으로 추적할 수 있습니다.

### Notion Markdown 렌더링 개선

Notion API는 Markdown을 자동 렌더링하지 않습니다. 현재 Function에 heading, paragraph, list 변환을 추가하고, 필요하면 callout, quote, code block 변환도 구현할 수 있습니다.

### MCP Server 방식으로 Notion 연결

OpenAPI Tool 대신 MCP Server로 Notion을 연결하면 Agent 도구 구성을 더 확장성 있게 설계할 수 있습니다. 다만 권한 모델과 운영 방식이 달라지므로 별도 실습으로 분리하는 것이 좋습니다.

### GitHub Actions로 Function 자동 배포

Function 코드가 안정화되면 GitHub Actions로 자동 배포를 구성합니다. Secret은 GitHub Actions Secrets 또는 Azure Federated Credentials를 사용해 관리합니다.

### 비용 알림 설정

Azure Cost Management에서 예산과 알림을 설정합니다. 특히 Azure AI Search를 유지하는 경우 월별 예상 비용을 반드시 확인합니다.

## 확인 방법

다음 중 다음 실습 목표를 하나 선택합니다.

- 비용 절감을 위해 File Search 버전으로 바꿉니다.
- Teams 또는 Outlook으로 Notion URL을 전송합니다.
- Application Insights로 Function과 Agent 실행을 추적합니다.
- GitHub Actions로 Function 배포를 자동화합니다.

## 자주 발생하는 문제

!!! warning "확장을 한 번에 많이 붙이지 않기"
    Agentic App은 연결 지점이 늘어날수록 테스트해야 할 실패 지점도 늘어납니다. Notion 저장이 안정화된 뒤 알림, 관찰성, 자동 배포를 순서대로 추가하세요.

## 마무리

이 실습의 핵심은 Agent가 답변만 생성하는 것이 아니라, Routine으로 실행되고, Knowledge와 Web Search를 결합하고, Tool을 통해 외부 시스템에 결과를 남기는 전체 흐름을 경험하는 것입니다. 이 구조를 이해하면 Morning Briefing뿐 아니라 회의록 저장, 장애 요약, 릴리스 노트 생성, 고객 문의 분류 같은 다른 Agentic App으로 확장할 수 있습니다.
