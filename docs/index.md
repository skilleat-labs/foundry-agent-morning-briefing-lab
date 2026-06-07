# Morning Briefing Agent 만들기

Microsoft Foundry Agent Service를 사용해 매일 아침 필요한 정보를 수집하고, 기준 문서에 맞춰 요약한 뒤, Notion Database에 자동 저장하는 Agentic App을 구축합니다.

!!! quote "핵심 메시지"
    Agentic App은 모델 하나로 완성되지 않습니다. Knowledge, Search, Tool, Routine, External System이 연결되어야 실제 업무 흐름을 수행하는 Agent가 됩니다.

## 이 실습에서 만드는 것

이 실습에서는 정해진 시간에 실행되는 Morning Briefing Agent를 만듭니다. Agent는 Foundry IQ 또는 Azure AI Search 기반 Knowledge Base를 참고해 작성 기준을 이해하고, Web Search로 최신 정보를 수집한 다음, OpenAPI Tool을 통해 Azure Function을 호출합니다. Azure Function은 Notion API를 호출해 브리핑 페이지를 Notion Database에 저장하고, 최종적으로 생성된 Notion URL을 반환합니다.

## 최종 결과물

실습을 완료하면 다음 결과를 확인할 수 있습니다.

- Routine 실행 기록이 Completed 상태로 남습니다.
- Agent가 Markdown 형식의 Morning Briefing을 생성합니다.
- Azure Function이 Notion API를 호출합니다.
- Notion Database에 새 브리핑 페이지가 생성됩니다.
- Agent 응답에 생성된 Notion URL이 포함됩니다.

## 전체 실습 흐름

```mermaid
flowchart TD
    A[사전 준비] --> B[Foundry Agent 생성]
    B --> C[Foundry IQ Knowledge 연결]
    C --> D[Web Search 연결]
    D --> E[Routine 설정]
    E --> F[Notion Database 준비]
    F --> G[Azure Function 배포]
    G --> H[OpenAPI Tool 연결]
    H --> I[End-to-End 테스트]
```

## 예상 소요 시간

처음부터 따라 하는 경우 약 90분에서 150분 정도가 필요합니다. Azure 리소스 생성 권한, Notion Connection 설정 경험, Azure Functions 배포 경험에 따라 시간이 달라질 수 있습니다.

## 사용 서비스 목록

| 구분 | 서비스 |
| --- | --- |
| Agent 실행 | Microsoft Foundry Agent Service |
| 기준 문서 검색 | Foundry IQ, Azure AI Search |
| 문서 저장소 | Azure Blob Storage |
| 최신 정보 수집 | Web Search / Grounding |
| 예약 실행 | Routine |
| 외부 호출 | OpenAPI Tool |
| 비즈니스 로직 | Azure Function App |
| 외부 시스템 | Notion API, Notion Database |
| 개발 도구 | VS Code, Azure Functions Extension |

!!! warning "비용 주의"
    Azure AI Search Standard 1 Search Unit을 사용하는 Full Architecture는 실습 후에도 비용이 계속 발생할 수 있습니다. 실습이 끝나면 리소스를 중지하거나 삭제하고, 운영 목적이라면 비용 최적화 아키텍처를 검토하세요.

## 다음 단계

먼저 [실습 개요](00-overview.md)에서 이 실습이 단순 챗봇이 아니라 Agentic App 흐름을 다루는 이유를 확인합니다.
