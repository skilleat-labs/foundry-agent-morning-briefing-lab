# Web Search 연결

## 이 단계에서 하는 일

Morning Briefing Agent에 Web Search 또는 Grounding 기능을 연결하고, Foundry IQ와 Web Search를 함께 사용하는 방식을 이해합니다.

## 왜 필요한가

Foundry IQ는 작성 기준과 사용자의 관심사를 안정적으로 제공합니다. 하지만 오늘 발표된 제품 업데이트, 최신 뉴스, 변경된 문서, 당일 이슈는 Knowledge Base에 들어 있지 않을 수 있습니다. Web Search는 이 최신성 문제를 보완합니다.

## Foundry IQ와 Web Search의 차이

| 구분 | Foundry IQ | Web Search |
| --- | --- | --- |
| 주 역할 | 작성 기준, 조직 문서, 사용자 관심사 참고 | 최신 정보 수집 |
| 데이터 성격 | 사전에 업로드하고 인덱싱한 문서 | 공개 웹의 최신 정보 |
| 강점 | 일관성, 통제 가능성, 내부 기준 반영 | 최신성, 외부 변화 반영 |
| 약점 | 인덱싱 지연, 문서 업데이트 필요 | 출처 품질 확인 필요 |
| Morning Briefing에서의 역할 | 무엇을 중요하게 볼지 결정 | 오늘 무엇이 새로 나왔는지 확인 |

## 사전 조건

- Foundry Agent가 생성되어 있어야 합니다.
- 프로젝트에서 Web Search 또는 Grounding 도구를 사용할 수 있어야 합니다.
- 조직 정책상 외부 웹 검색 사용이 허용되어야 합니다.

## 단계별 실습

### 1. Agent Tools 메뉴 열기

Foundry Agent 설정에서 Tools 영역으로 이동합니다. 사용 가능한 도구 목록에서 Web Search 또는 Grounding 관련 도구를 추가합니다.

### 2. Web Search 사용 의도를 Instructions에 반영

기본 Instructions에 다음 내용을 추가합니다.

```text
최신 제품 발표, 공식 문서 업데이트, 당일 기술 뉴스처럼 최신성이 중요한 항목은 Web Search를 사용해 확인합니다.
Foundry IQ는 작성 기준과 사용자 관심사 판단에 사용하고, Web Search는 최신 정보 확인에 사용합니다.
검색 결과가 불확실하거나 출처가 약하면 단정하지 말고 "확인 필요"로 표시합니다.
```

### 3. Playground에서 검색 테스트

다음 질문으로 Web Search가 동작하는지 확인합니다.

```text
최근 Microsoft Foundry Agent Service와 관련해 개발자가 확인할 만한 업데이트를 찾아 요약해줘. 아직 Notion에는 저장하지 마.
```

## 확인 방법

- Agent Tools에 Web Search 또는 Grounding 도구가 추가되어 있습니다.
- 최신 정보가 필요한 질문에서 검색 결과를 반영합니다.
- Foundry IQ 기준 문서와 최신 검색 결과를 구분해 설명합니다.

## 자주 발생하는 문제

!!! warning "주의"
    Web Search 결과를 그대로 신뢰하지 마세요. 공식 문서, 제품 블로그, 신뢰할 수 있는 출처를 우선하도록 Instructions에 명시하는 것이 좋습니다.

!!! failure "Knowledge와 Search가 섞여 답함"
    Agent가 기준 문서와 최신 정보를 구분하지 못하면 "Foundry IQ는 기준, Web Search는 최신 정보"라는 역할 분리를 Instructions에 다시 적어주세요.

## 다음 단계

다음 문서에서는 Routine을 만들어 Agent를 정해진 시간에 실행합니다.
