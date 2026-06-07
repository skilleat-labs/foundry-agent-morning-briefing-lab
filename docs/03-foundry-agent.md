# Foundry Agent 생성

## 이 단계에서 하는 일

Microsoft Foundry Agent Service에서 Morning Briefing Agent를 생성하고, 모델과 기본 Instructions를 설정합니다. 이후 Knowledge, Web Search, OpenAPI Tool을 붙이기 전에 Agent의 기본 역할을 먼저 정의합니다.

## 왜 필요한가

Agent Instructions는 이 실습의 기준점입니다. Agent가 어떤 역할을 하는지, 어떤 정보를 우선해야 하는지, 어떤 형식으로 출력해야 하는지 명확하지 않으면 Web Search나 Tool을 연결해도 일관된 결과를 얻기 어렵습니다.

## 사전 조건

- Microsoft Foundry 프로젝트가 준비되어 있어야 합니다.
- Agent를 생성할 수 있는 권한이 있어야 합니다.
- 사용할 모델 배포가 프로젝트에서 선택 가능해야 합니다.

## 단계별 실습

### 1. Agent 생성

Microsoft Foundry에서 프로젝트를 열고 Agent Service 메뉴로 이동합니다. 새 Agent를 만들고 이름을 다음처럼 지정합니다.

```text
morning-briefing-agent
```

### 2. 모델 선택

실습에서는 긴 지시사항과 검색 결과를 안정적으로 다룰 수 있는 모델을 선택합니다. 조직에서 허용된 모델 목록이 다를 수 있으므로, 사용 가능한 최신 GPT 계열 모델 중 Agent Service에서 지원되는 모델을 선택합니다.

### 3. 기본 Instructions 작성

다음 예시를 Agent Instructions에 입력합니다.

```text
당신은 Morning Briefing Agent입니다.

목표:
- 개발자, 기획자, IT 전문가가 하루를 시작하기 전에 확인해야 할 AI 및 Microsoft 생태계 관련 정보를 브리핑합니다.
- Foundry IQ Knowledge Base에 있는 사용자 관심사, 작성 스타일, 안전 정책, 브리핑 템플릿을 우선 참고합니다.
- 최신 정보가 필요한 항목은 Web Search를 사용해 확인합니다.

작성 기준:
- 한국어로 작성합니다.
- Markdown 형식으로 출력합니다.
- 개발자 관점, 기획자 관점, IT 전문가 관점을 분리해 설명합니다.
- 투자 조언, 매수/매도 추천, 수익률 예측을 하지 않습니다.
- 금융 또는 시장 관련 내용은 정보 요약으로만 다룹니다.
- 출처가 불확실한 내용은 단정하지 않습니다.

Notion 저장 기준:
- Notion에 저장할 때 Markdown 표를 사용하지 않습니다.
- 중첩 목록을 피하고, 제목과 짧은 문단 중심으로 작성합니다.
- OpenAPI Tool을 호출할 때 content_markdown에는 브리핑 본문만 넣습니다.
- content_markdown에 Tool 호출 설명, 내부 추론, JSON 예시를 넣지 않습니다.

최종 응답:
- 브리핑 저장이 성공하면 생성된 Notion URL을 사용자에게 알려줍니다.
- 저장에 실패하면 실패 원인과 다음 확인 항목을 간단히 설명합니다.
```

### 4. Tools 확인

처음에는 Tools가 없어도 괜찮습니다. 이 단계에서는 Agent가 지시사항을 이해하는지 확인합니다. 이후 Foundry IQ, Web Search, OpenAPI Tool을 순서대로 연결합니다.

### 5. Playground 테스트

Playground에서 다음처럼 테스트합니다.

```text
오늘 아침 브리핑을 어떤 형식으로 만들지 예시를 보여줘. 아직 Notion에는 저장하지 마.
```

Agent가 한국어 Markdown으로 개발자, 기획자, IT 전문가 관점을 나누어 응답하는지 확인합니다.

## 확인 방법

- Agent가 생성되어 있습니다.
- Instructions에 Morning Briefing 역할, Foundry IQ 참고, Web Search 사용, 투자 조언 금지, Markdown 출력, Notion 저장 규칙이 포함되어 있습니다.
- Playground에서 형식 테스트가 정상적으로 동작합니다.

## 자주 발생하는 문제

!!! failure "응답 형식이 흔들림"
    Instructions에 출력 형식이 너무 느슨하면 매번 다른 형식으로 답할 수 있습니다. 브리핑 섹션 이름, 관점 분리, Notion 저장 규칙을 명시적으로 적어두세요.

!!! warning "주의"
    Notion Token, Function Key, Database ID 같은 값은 Agent Instructions에 넣지 않습니다. Secret은 Azure Function 환경 변수와 OpenAPI Tool URL placeholder로만 관리합니다.

## 다음 단계

다음 문서에서는 Agent가 참고할 기준 문서를 Foundry IQ Knowledge로 구성합니다.
