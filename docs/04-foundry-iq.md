# Foundry IQ 구성

## 이 단계에서 하는 일

Azure Blob Storage에 기준 Markdown 문서를 업로드하고, Azure AI Search와 Foundry IQ Knowledge Source를 통해 Agent가 참고할 Knowledge Base를 만듭니다.

## 왜 필요한가

Morning Briefing Agent는 단순히 최신 뉴스를 요약하는 도구가 아닙니다. 사용자 관심사, 브리핑 템플릿, 재무 안전 정책, 작성 스타일 같은 기준을 따라야 합니다. Foundry IQ는 이러한 기준 문서를 검색 가능한 Knowledge로 제공하는 역할을 합니다.

## 사전 조건

- Azure Storage Account를 생성할 권한이 있어야 합니다.
- Azure AI Search 리소스를 생성할 권한이 있어야 합니다.
- Foundry 프로젝트에서 Knowledge Source를 만들 수 있어야 합니다.

## 단계별 실습

### 1. Azure Blob Storage 생성

Azure Portal에서 Storage Account를 생성합니다. 실습용이면 기존 리소스 그룹을 사용해도 됩니다. 생성 후 Blob service에서 Container를 하나 만듭니다.

```text
morning-briefing-knowledge
```

### 2. Markdown 기준 문서 업로드

Container에 다음 문서를 업로드합니다.

```text
morning-briefing-template.md
user-interest-profile.md
financial-safety-policy.md
writing-style-guide.md
```

각 문서는 Agent가 브리핑을 만들 때 따라야 할 기준입니다.

| 문서 | 용도 |
| --- | --- |
| morning-briefing-template.md | 브리핑 섹션과 출력 구조를 정의합니다. |
| user-interest-profile.md | 사용자의 관심 분야와 우선순위를 정의합니다. |
| financial-safety-policy.md | 투자 조언 금지와 금융 정보 처리 기준을 정의합니다. |
| writing-style-guide.md | 한국어 문체, 기술 용어 병기, 문장 길이 기준을 정의합니다. |

### 3. Azure AI Search / Foundry IQ Knowledge Source 생성

Microsoft Foundry 프로젝트에서 Knowledge 또는 Foundry IQ 메뉴로 이동합니다. Azure Blob Storage를 원본으로 선택하고, Azure AI Search를 검색 인덱스로 연결합니다. 새 Search 리소스를 만들 수도 있고, 기존 리소스를 사용할 수도 있습니다.

### 4. Knowledge Base 생성

업로드한 Markdown 문서를 대상으로 Knowledge Base를 만듭니다. 문서 수가 적더라도 인덱싱이 끝날 때까지 기다린 뒤 테스트해야 합니다.

### 5. Agent에 Knowledge 연결

Agent 설정으로 돌아가 Knowledge 또는 Tools 영역에서 생성한 Knowledge Base를 연결합니다. 연결 후 Playground에서 다음처럼 질문합니다.

```text
내 브리핑 작성 기준에서 투자 조언과 관련된 제한 사항을 요약해줘.
```

## 권한 설정

Foundry IQ가 Blob Storage와 Azure AI Search를 읽으려면 권한이 필요합니다.

| 대상 | 필요한 권한 |
| --- | --- |
| Azure AI Search Managed Identity -> Storage Account | Storage Blob Data Reader |
| Foundry Agent / Project -> Azure AI Search Knowledge Base | Search Index Data Reader 또는 서비스에서 요구하는 Knowledge 접근 권한 |

!!! warning "권한 확인"
    Storage와 Search가 같은 리소스 그룹에 있어도 자동으로 데이터 읽기 권한이 부여되지는 않습니다. Managed Identity와 IAM 역할을 별도로 확인하세요.

## 확인 방법

- Blob Container에 Markdown 문서가 업로드되어 있습니다.
- Knowledge Source 생성이 완료되어 있습니다.
- Knowledge Base 인덱싱 상태가 완료되었습니다.
- Agent Playground에서 기준 문서에 대한 질문에 답할 수 있습니다.

## 자주 발생하는 문제

!!! failure "인덱스가 예전 내용을 답함"
    Blob 파일을 바꿔도 Foundry IQ 인덱스가 즉시 바뀌지 않을 수 있습니다. 필요하면 파일명을 `morning-briefing-template_v2.md`처럼 바꾸어 업로드하고 Knowledge Source 재동기화 또는 Knowledge Base 재생성을 진행하세요.

!!! failure "Project Managed Identity is not supported"
    연결 인증 방식이 맞지 않을 때 발생할 수 있습니다. Switch authentication에서 Microsoft Entra ID 또는 API Key 방식을 선택해 다시 연결합니다.

## 다음 단계

다음 문서에서는 최신 정보를 수집하기 위해 Web Search를 연결하고, Foundry IQ와의 역할 차이를 정리합니다.
