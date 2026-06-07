# 비용 최적화

## 이 단계에서 하는 일

Morning Briefing Agent를 운영할 때 어떤 리소스에서 비용이 발생하는지 확인하고, 목적에 맞는 대안 아키텍처를 비교합니다.

## 왜 필요한가

Agentic App은 기능을 많이 붙이는 것이 아니라, 어떤 기능을 계속 운영할 가치가 있는지 판단하는 것이 중요합니다. 실습용으로는 Full Architecture가 학습 효과가 크지만, 개인 자동화나 소규모 팀 운영에서는 비용 구조를 다르게 설계할 수 있습니다.

## 현재 Full Architecture 비용 구조

Full Architecture는 Foundry IQ와 Azure AI Search를 유지합니다. 이 구조에서 비용 대부분은 Azure AI Search Standard 1 Search Unit에서 발생합니다. 지역과 환율, 과금 기준에 따라 달라질 수 있지만, 예시로 월 약 33만 원대 비용이 발생할 수 있습니다.

반면 Azure Function App, Blob Storage, 소량의 모델 호출은 상대적으로 비용 비중이 작습니다. 매일 한 번 브리핑을 생성하는 정도라면 Function과 Storage 비용은 대개 크지 않습니다.

!!! warning "비용 주의"
    Azure AI Search는 리소스를 만들어 둔 것만으로도 시간 단위 비용이 발생할 수 있습니다. 실습 후 계속 운영하지 않을 리소스는 삭제하세요.

## 아키텍처 비교

| 구분 | 구성 | 적합한 대상 | 장점 | 비용 관점 |
| --- | --- | --- | --- | --- |
| Enterprise Full Architecture | Foundry IQ, Azure AI Search, Blob Storage, Web Search, Azure Function, Notion | 기업, 다중 데이터 소스, 권한 관리, 검색 품질, 거버넌스가 필요한 팀 | 검색 품질과 운영 통제가 좋고 확장에 적합 | 비용 높음. Azure AI Search Standard 1 Search Unit이 비용 대부분을 차지할 수 있음 |
| Small Team Architecture | File Search, Web Search, Azure Function, Notion | 문서 수가 적고 비용을 줄이고 싶은 팀 | 구성 단순, 검색 리소스 비용 절감 | 월 5만 원 이하 가능성이 있음. 사용량과 모델 호출량에 따라 달라짐 |
| Personal Automation Architecture | Agent Instructions, Web Search, Azure Function, Notion | 개인용 자동화, 발표 데모, 가벼운 브리핑 | 가장 단순하고 저렴함 | Foundry IQ와 Azure AI Search 제거로 고정비를 크게 줄일 수 있음 |

## 월 5만 원 이하 운영을 위한 대안

월 5만 원 이하 운영을 목표로 한다면 먼저 Azure AI Search가 꼭 필요한지 판단합니다. 기준 문서가 4~10개 수준이고 변경 주기가 낮다면 Foundry IQ 대신 File Search 또는 Agent Instructions에 핵심 기준을 직접 넣는 방식을 검토할 수 있습니다.

소규모 운영에서는 다음 전략이 유효합니다.

- Foundry IQ와 Azure AI Search를 제거하고 File Search로 전환합니다.
- 기준 문서를 짧고 명확하게 줄입니다.
- Routine 실행 횟수를 하루 1회 또는 평일 1회로 제한합니다.
- Web Search 결과 수와 브리핑 길이를 제한합니다.
- Azure Function은 Consumption 또는 Flex Consumption으로 운영합니다.
- Azure Cost Management에서 예산 알림을 설정합니다.

## 확인 방법

- Azure Portal Cost Management에서 Azure AI Search 비용 비중을 확인합니다.
- 실습 후 사용하지 않는 Search, Storage, Function 리소스를 삭제할지 결정합니다.
- 운영 목적에 따라 Full, Small Team, Personal 중 하나의 구조를 선택합니다.

## 자주 발생하는 문제

!!! failure "실습 후 비용이 계속 발생함"
    Azure AI Search 리소스는 실습이 끝나도 삭제하지 않으면 비용이 계속 발생할 수 있습니다. 발표 데모 후에는 리소스 그룹 단위로 삭제하거나 필요한 리소스만 남기세요.

!!! warning "무조건 저렴한 구조가 정답은 아님"
    기업 환경에서는 비용보다 권한 관리, 검색 품질, 감사 가능성이 더 중요할 수 있습니다. 운영 목적과 데이터 중요도를 기준으로 선택하세요.

## 다음 단계

다음 문서에서는 실습을 확장할 수 있는 방향을 정리합니다.
