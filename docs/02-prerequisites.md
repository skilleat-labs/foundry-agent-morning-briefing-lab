# 사전 준비

## 이 단계에서 하는 일

실습을 진행하기 전에 필요한 계정, 권한, 도구를 준비합니다. 준비 단계에서 권한이 부족하면 뒤쪽 단계에서 오류가 발생하므로 먼저 확인하는 것이 좋습니다.

## 왜 필요한가

이 실습은 Foundry Agent 하나만 만드는 과정이 아닙니다. Azure AI Search, Storage, Azure Function, Notion API, OpenAPI Tool이 함께 연결됩니다. 각 서비스마다 생성 권한과 접근 권한이 필요합니다.

## 준비물

| 항목 | 필요 여부 | 설명 |
| --- | --- | --- |
| Azure 구독 | 필수 | Foundry, Search, Storage, Function 리소스를 생성합니다. |
| Microsoft Foundry 사용 권한 | 필수 | Project와 Agent를 생성하고 Tools를 연결합니다. |
| Azure AI Search 생성 권한 | 필수 | Foundry IQ Knowledge Source에 사용합니다. |
| Storage Account 생성 권한 | 필수 | 기준 Markdown 문서를 Blob Container에 업로드합니다. |
| Azure Function App 생성 권한 | 필수 | Notion API 호출용 Function을 배포합니다. |
| Notion 계정 | 필수 | 브리핑을 저장할 Database를 만듭니다. |
| Notion Connection 생성 권한 | 필수 | Notion API Access Token을 발급합니다. |
| VS Code | 필수 | Function 개발과 배포에 사용합니다. |
| Azure Functions Extension | 필수 | VS Code에서 Function App을 생성하고 배포합니다. |
| Python 3.11 또는 3.12 | 필수 | Azure Functions Python Runtime에 맞춰 사용합니다. |
| Azure CLI | 선택 | 리소스 확인, 로그 조회, 배포 자동화에 유용합니다. |

## 보안 주의

!!! warning "Secret 관리"
    Notion Token을 Agent Prompt에 직접 넣지 마세요. Agent Instructions, 문서, 스크린샷, Git 저장소에 Secret이 남으면 외부 시스템에 접근할 수 있는 권한이 노출됩니다.

!!! warning "Function Key 관리"
    Function Key와 Notion Token은 문서나 발표 화면에 노출하지 마세요. 실습 중 화면을 공유한다면 Azure Portal의 Keys, Configuration 화면을 열기 전에 값이 보이지 않는지 확인합니다.

환경 변수 이름은 다음처럼 관리합니다.

```text
NOTION_TOKEN
NOTION_DATABASE_ID
```

실제 값은 Azure Function App의 Configuration 또는 로컬 개발용 `local.settings.json`에 저장합니다. 문서에는 항상 placeholder만 사용합니다.

```text
<NOTION_TOKEN>
<NOTION_DATABASE_ID>
<FUNCTION_KEY>
```

## 확인 방법

다음을 확인합니다.

- Azure Portal에서 리소스 그룹을 만들 수 있습니다.
- Microsoft Foundry 프로젝트에 접근할 수 있습니다.
- Notion에서 Connection을 생성할 수 있습니다.
- VS Code에 Azure Functions Extension이 설치되어 있습니다.
- 터미널에서 Python 버전을 확인할 수 있습니다.

```bash
python --version
```

## 자주 발생하는 문제

!!! failure "권한 부족"
    Azure AI Search 또는 Function App 생성 단계에서 권한 오류가 발생하면 구독 또는 리소스 그룹의 Contributor 권한을 확인하세요. 조직 계정에서는 별도 승인 절차가 필요할 수 있습니다.

## 다음 단계

준비가 끝났다면 Foundry Agent를 생성하고 기본 Instructions를 작성합니다.
