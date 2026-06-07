---
name: Build 2026 Agentic App 해석 기준
description: MS Build 2026 관점에서 AI Agent를 해석하는 핵심 프레임워크
type: project
---

## Build 2026 핵심 메시지

Microsoft Build 2026의 중심 주제는 **"Agentic AI의 실용화"** — 단순한 챗봇을 넘어 실제 업무를 자율적으로 수행하는 Agent 앱.

## AI Agent 해석 프레임

### 1. Agent = 도구를 사용하는 LLM
- LLM이 단독으로 동작하지 않고, Tool(함수/API/서비스)을 호출해 실제 작업 수행
- 예: 이메일 읽기 → 요약 → 캘린더 등록 → 슬랙 알림

### 2. Orchestration 레이어
- 여러 Agent를 조율하는 Orchestrator Agent 존재
- Azure AI Foundry가 이 오케스트레이션 인프라 제공

### 3. Memory + State
- Agent는 단발성이 아닌 **지속적 컨텍스트** 유지
- 대화 히스토리, 사용자 프로필, 이전 작업 결과를 활용

### 4. Human-in-the-Loop
- 완전 자율 vs. 승인 기반 작업 구분
- 중요 액션(결제, 발송 등)은 사용자 확인 단계 포함

### 5. Multi-Agent 협업
- 단일 Agent → Multi-Agent 시스템으로 진화
- 각 Agent가 전문 역할 담당 (Research / Writing / Action Agent 등)

## Foundry IQ 데모 연결점
- 이 데모는 위 5가지 원칙을 실제로 보여주는 사례
- 강연 중 각 기능을 설명할 때 위 프레임으로 해석 제공

**Why:** MS Build 2026 강연에서 청중에게 AI Agent를 직관적으로 설명하기 위한 공통 언어가 필요함.

**How to apply:** Foundry IQ 관련 질문, 데모 설명, 슬라이드 작성 시 이 프레임 기준으로 답변.
