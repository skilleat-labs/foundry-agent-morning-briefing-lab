# Notion 설정

## 이 단계에서 하는 일

Morning Briefing을 저장할 Notion Database를 만들고, Azure Function에서 사용할 Notion Connection과 Database ID를 준비합니다.

## 왜 필요한가

Agent가 만든 결과를 채팅 응답에만 남기면 업무 흐름에 연결되지 않습니다. Notion Database에 저장하면 날짜별 브리핑을 계속 쌓고, 검색하고, 공유할 수 있습니다.

## 사전 조건

- Notion 계정이 있어야 합니다.
- Workspace에서 Connection 또는 Integration을 생성할 권한이 있어야 합니다.
- Database에 Connection을 연결할 수 있어야 합니다.

## 단계별 실습

### 1. Notion Database 생성

Notion에서 새 페이지를 만들고 Database를 추가합니다. Table 형태의 Database를 선택합니다.

올바른 Database 컬럼은 다음과 같습니다.

```text
Name | Date | Category | Summary
```

컬럼 타입은 다음처럼 설정합니다.

```text
Name      -> Title
Date      -> Date
Category  -> Select
Summary   -> Text / Rich text
```

### 2. 잘못된 구조와 올바른 구조 비교

초보자가 자주 하는 실수는 Database 자체를 만드는 대신 속성 설명표를 만드는 것입니다.

잘못된 예는 다음과 같습니다.

```text
Name | 타입 | 용도
Name | Title | 브리핑 제목
Date | Date | 브리핑 날짜
```

이 구조는 Notion Database 속성이 아니라 설명용 표입니다. Notion API는 이 표를 Database 컬럼으로 인식하지 않습니다. 실제 Database의 상단 컬럼명이 `Name`, `Date`, `Category`, `Summary`로 존재해야 합니다.

### 3. Notion Connection 생성

Notion의 Integrations 또는 Connections 관리 화면에서 새 Connection을 만듭니다. 이름은 다음처럼 지정할 수 있습니다.

```text
Morning Briefing Function
```

생성 후 Internal Integration Token을 복사합니다. 이 값은 Azure Function 환경 변수 `NOTION_TOKEN`으로 저장할 예정입니다.

!!! warning "Secret 관리"
    Notion Token은 한 번 노출되면 해당 Integration에 부여된 페이지 접근 권한을 사용할 수 있습니다. 문서, Git 저장소, Agent Prompt, 발표 화면에 넣지 마세요.

### 4. Database에 Connection 연결

Notion Database 페이지에서 메뉴를 열고 Connection을 추가합니다. 방금 만든 `Morning Briefing Function` Connection이 Database에 접근할 수 있어야 Notion API가 페이지를 생성할 수 있습니다.

### 5. Database ID 추출

Notion Database URL에서 Database ID를 추출합니다. 일반적으로 URL 안에 긴 32자리 문자열이 포함되어 있습니다.

```text
https://www.notion.so/<WORKSPACE>/<DATABASE_ID>?v=<VIEW_ID>
```

Azure Function 환경 변수에는 다음처럼 저장합니다.

```text
NOTION_DATABASE_ID=<NOTION_DATABASE_ID>
```

## 확인 방법

- Notion Database의 실제 컬럼이 `Name`, `Date`, `Category`, `Summary`입니다.
- `Name` 컬럼 타입이 Title입니다.
- Connection이 Database에 연결되어 있습니다.
- Notion Token과 Database ID를 안전한 위치에 따로 보관했습니다.

## 자주 발생하는 문제

!!! failure "Summary is not a property that exists"
    Function은 `Summary`라는 컬럼명을 기준으로 Notion API를 호출합니다. Notion Database에 `Summary` 컬럼이 정확히 존재하는지 확인하세요. 공백, 한글명, 대소문자 차이도 오류 원인이 됩니다.

!!! failure "Connection 권한 누락"
    Token이 맞아도 Database에 Connection을 연결하지 않으면 API가 Database를 찾거나 수정할 수 없습니다.

## 다음 단계

다음 문서에서는 Notion API를 호출하는 Azure Function을 만들고 배포합니다.
