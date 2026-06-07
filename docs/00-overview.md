# 실습 개요

## 이 단계에서 하는 일

이 문서에서는 Morning Briefing Agent를 만드는 이유와 전체 실습 목표를 정리합니다. 단순히 질문에 답하는 챗봇과, 정해진 업무 흐름을 실행하는 Agentic App이 어떻게 다른지도 비교합니다.

## 왜 필요한가

아침마다 기술 뉴스, Microsoft Build 이후 발표 내용, 제품 업데이트, 관심 분야 변화를 확인하는 일은 반복적입니다. 하지만 반복적이라고 해서 단순하지는 않습니다. 최신 정보는 Web Search가 필요하고, 작성 기준은 조직이나 개인의 Knowledge Base를 따라야 하며, 결과는 사람이 다시 복사하지 않아도 업무 도구에 저장되어야 합니다.

Morning Briefing Agent는 이 흐름을 하나의 실습으로 압축합니다. 개발자는 Agent가 어떤 정보를 참고하고, 어떤 도구를 호출하며, 어떤 외부 시스템까지 연결해야 실제 업무 자동화가 되는지 경험할 수 있습니다.

## 기존 챗봇과 Agentic App의 차이

| 구분 | 기존 챗봇 | Agentic App |
| --- | --- | --- |
| 실행 방식 | 사용자가 질문할 때 응답 | Routine, 이벤트, 사용자 요청으로 실행 |
| 지식 활용 | 모델 지식 또는 단일 문서 참고 | Knowledge Base, Search, Tool 결과를 함께 사용 |
| 최신성 | 모델 학습 시점에 제한될 수 있음 | Web Search로 최신 정보를 보강 |
| 외부 시스템 연동 | 대화 안에서 안내하는 수준 | OpenAPI Tool, Function, API를 호출해 실제 작업 수행 |
| 결과물 | 채팅 응답 | Notion 페이지, 업무 티켓, 메일, 보고서 등 |
| 운영 관점 | 프롬프트 품질 중심 | 권한, 비용, 로그, 장애 대응, 보안까지 포함 |

## 실습 목표

이 실습의 목표는 다음과 같습니다.

- Microsoft Foundry Agent Service에서 Agent를 생성합니다.
- Foundry IQ 또는 Azure AI Search 기반 Knowledge Base를 연결합니다.
- Web Search를 사용해 최신 정보를 수집합니다.
- Routine으로 Agent 실행 시간을 예약합니다.
- Azure Function을 OpenAPI Tool로 연결합니다.
- Notion API를 호출해 브리핑 페이지를 저장합니다.
- 트러블슈팅과 비용 최적화 관점까지 함께 이해합니다.

## 완성 후 동작 흐름

완성된 시스템은 매일 지정된 시간에 Routine으로 실행됩니다. Routine은 Agent에게 Morning Briefing 생성을 요청하고, Agent는 Knowledge Base에서 작성 기준과 관심사 정보를 참고합니다. 최신 뉴스나 제품 업데이트는 Web Search로 확인합니다. Agent는 최종 브리핑 본문을 만들고 OpenAPI Tool을 호출해 Azure Function에 전달합니다. Azure Function은 Notion API로 Database에 페이지를 만들고, 생성된 URL을 Agent에게 반환합니다.

## 발표/교육에서 이 실습을 다루는 이유

Microsoft Build 이후 Agentic App을 설명할 때 모델 성능만 이야기하면 실제 개발자가 무엇을 만들어야 하는지 감이 잘 오지 않습니다. 이 실습은 Agent, Knowledge, Search, Tool, Routine, External System이 함께 연결되는 구조를 한 번에 보여줍니다. 또한 실습 중 발생하기 쉬운 권한, 인덱싱, OpenAPI Schema, Notion Database 컬럼 문제를 함께 다루므로 발표 이후 혼자 따라 해보는 개발자에게도 도움이 됩니다.

## 확인 방법

다음 질문에 답할 수 있으면 이 단계의 목표를 이해한 것입니다.

- 이 실습에서 Agent는 어떤 외부 시스템에 결과를 저장하는가?
- Foundry IQ와 Web Search는 각각 어떤 역할을 하는가?
- Azure Function을 중간에 두는 이유는 무엇인가?

## 자주 발생하는 문제

!!! failure "자주 발생하는 오류"
    이 실습을 단순히 "챗봇이 Notion에 글을 쓰는 예제"로 이해하면 Routine, Knowledge, Tool 권한 설정의 중요성을 놓치기 쉽습니다. 전체 흐름을 먼저 이해한 뒤 각 단계를 진행하세요.

## 다음 단계

다음 문서에서는 전체 아키텍처와 각 구성요소의 역할을 살펴봅니다.
