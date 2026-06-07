# 아키텍처

## 이 단계에서 하는 일

최종 시스템의 구성요소와 데이터 흐름을 확인합니다. 이 단계에서는 각 서비스가 왜 필요한지, 어떤 경계에서 책임이 나뉘는지 이해하는 것이 중요합니다.

## 최종 아키텍처

```mermaid
flowchart LR
    A[Routine] --> B[Microsoft Foundry Agent Service]
    B --> C[Foundry IQ / Azure AI Search]
    B --> D[Web Search]
    B --> E[OpenAPI Tool]
    E --> F[Azure Function App]
    F --> G[Notion API]
    G --> H[Notion Database]
```

## 구성요소 역할

| 구성요소 | 역할 |
| --- | --- |
| Microsoft Foundry Agent Service | Agent를 생성하고 Instructions, Knowledge, Tool, 실행 흐름을 관리합니다. |
| Foundry IQ | 기준 문서와 관심사 프로필을 Agent가 검색 가능한 Knowledge로 사용할 수 있게 합니다. |
| Azure AI Search | Foundry IQ의 검색 인덱스 역할을 수행합니다. 문서 검색 품질과 권한 관리의 핵심입니다. |
| Azure Blob Storage | Markdown 기준 문서를 저장하는 원본 저장소입니다. |
| Web Search / Grounding | 모델 학습 시점 이후의 최신 정보, 뉴스, 제품 업데이트를 수집합니다. |
| Routine | 정해진 시간 또는 Cron 표현식에 따라 Agent를 자동 실행합니다. |
| OpenAPI Tool | Agent가 외부 HTTP API를 도구처럼 호출할 수 있게 하는 연결 지점입니다. |
| Azure Function App | Notion Token을 안전하게 보관하고 Notion API 호출 로직을 실행합니다. |
| Notion API | Database에 페이지를 생성하고 본문 Block을 추가하는 외부 API입니다. |
| Notion Database | 최종 Morning Briefing 결과가 저장되는 사용자 업무 공간입니다. |
| VS Code Azure Functions Extension | 로컬 Function 개발, 테스트, Azure 배포를 돕는 개발 도구입니다. |

## 왜 필요한가

Agent에게 모든 것을 직접 맡기면 Secret 관리, API 호출 오류 처리, Notion Block 변환 같은 운영 이슈가 프롬프트 안으로 들어가게 됩니다. 이 실습에서는 Agent가 판단과 조합을 담당하고, Azure Function이 외부 시스템 호출과 Secret 처리를 담당하도록 역할을 분리합니다.

## 사전 조건

아키텍처를 구현하려면 Azure 리소스 생성 권한, Foundry 프로젝트 접근 권한, Notion Integration 생성 권한이 필요합니다. 자세한 목록은 다음 장에서 확인합니다.

## 확인 방법

다음 흐름을 말로 설명할 수 있어야 합니다.

1. Routine이 Agent를 실행합니다.
2. Agent가 Knowledge Base와 Web Search를 함께 사용합니다.
3. Agent가 OpenAPI Tool을 호출합니다.
4. Azure Function이 Notion API를 호출합니다.
5. Notion Database에 페이지가 저장됩니다.

## 자주 발생하는 문제

!!! warning "주의"
    Foundry IQ와 Web Search를 같은 기능으로 오해하지 마세요. Foundry IQ는 브리핑 작성 기준과 사용자 관심사를 제공하고, Web Search는 최신 정보를 보강합니다.

## 다음 단계

다음 문서에서는 Azure, Notion, 개발 환경에서 필요한 준비물을 확인합니다.
