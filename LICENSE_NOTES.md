# LICENSE_NOTES.md — n8n Fair-Code 경계 · Cal.com 제외 · 후순위 상품

> 참고: 아래 n8n 라이선스 요약은 n8n 공식 문서(n8n Docs "License FAQ"·"Community license", 2026-12 확인)와 n8n GitHub `LICENSE.md`를 근거로 정리한 것입니다. 계약 전 최신 원문을 한 번 더 확인하세요. 이 문서는 법률 자문이 아닙니다.

---

## 1. n8n Sustainable Use License (fair-code) 요약

n8n Community edition(self-hosted)은 오픈소스(OSI) 라이선스가 아니라 **Sustainable Use License(SUL)** 라는 fair-code 라이선스입니다. n8n Cloud는 별도 유료 약관입니다.

### 허용 (이 상품 구조가 지키는 것)

| 허용 행위 | 이 상품에서의 적용 |
|---|---|
| 내 사업 운영에 n8n을 사용 | 운영자(우리)의 self-hosted 인스턴스 1개에서 운영 |
| 고객을 위해 **내 인스턴스에서** 자동화를 구축·운영하고 **구축·설치·유지보수 용역비를 청구** | 구축비 $490 + 월 $149 |
| 고객이 워크플로를 만들거나 수정할 수 없는 한 **여러 고객**을 같은 인스턴스로 서비스 | 고객 수 제한 없음. 단 전원 결과물만 수령 |
| 고객이 **자기 계정**(이메일 발송 도구 등)을 내가 만든 자동화에 연결 | 매장 이메일/SMS 발송 도구를 어댑터로 연결 |
| 고객이 **미리 만든 워크플로를 웹훅·API로 실행(trigger)**하는 것 | `POST /salon/inquiry`, `POST /salon/visit-completed` |

### 금지 (이 상품이 절대 하지 않는 것)

| 금지 행위 | 지키는 방법 |
|---|---|
| n8n을 **서비스로 호스팅·판매**하거나 n8n 접속 권한을 파는 것 | 클라이언트에게 n8n 로그인·초대·에디터 접근을 **주지 않음** |
| 고객이 워크플로를 **직접 생성·수정·구성**하게 하는 것 (커스텀 UI·API·MCP·AI 에이전트를 통해서도) | 변경 요청은 운영자가 대신 반영. 클라이언트용 편집 UI·API 키를 만들지 않음 |
| n8n을 화이트라벨·포크해서 자체 자동화 제품을 내는 것 | n8n 브랜드·라이선스 고지를 제거하지 않음. n8n을 제품인 것처럼 팔지 않음 |
| 엔터프라이즈 기능(라이선스 키 필요)을 Enterprise 라이선스 없이 쓰는 것 | Community edition 기능만 사용 |
| 고객의 자체 서버에 n8n을 설치·관리하면서 **호스팅까지** 맡는 것 | 이 상품은 운영자 호스팅 단일형. 고객 서버 설치는 범위 밖 |

### 계약·문구에 쓰는 한 줄

> "You receive the results — auto-replies, staff alerts, reminders, review requests — not access to the automation tool. The workflow is built and maintained by me, and changes are made on request."

### 검증

- `scripts/validate_n8n.py`가 워크플로 JSON에 Cal.com·Cal.diy 참조가 **0건**임을 확인합니다.
- n8n 라이선스 경계 위반 요소(고객용 에디터 링크, 워크플로 내보내기 기능, 고객 계정 초대)는 워크플로 JSON·저장소에 **포함하지 않았습니다**.

---

## 2. Cal.com(및 Cal.diy) 제외 이유

- 이 상품 라인은 **Cal.com과 Cal.diy를 사용하지 않습니다.** (워크플로 노드·링크·임베드·예약 페이지·문자열 0건 — 검증 스크립트가 확인)
- 이유: 이 프로젝트의 상품 기준에서 Cal.com/Cal.diy를 금지하고 있기 때문입니다. 예약 기능이 필요한 자리는 **고객이 이미 쓰는 예약 시스템을 HTTP 어댑터로 조회·발송 표시**하는 방식으로만 해결합니다.
- 예약 소프트웨어를 새로 붙이지 않으므로 고객은 쓰던 도구를 그대로 유지합니다. (질문 시 답변: "I don't replace your booking system — I connect to it.")
- 검증 명령: `python3 scripts/validate_n8n.py workflow/salon-lead-automation.json` → `Cal.com / Cal.diy references = 0` PASS.

---

## 3. 후순위 상품 (1번 판매 후에만 착수)

> **원칙: `salon-lead-automation` 1번 판매(첫 결제) 전에는 아래 상품을 만들지 않습니다.**

| 상품 | 라이선스 | 가격(가안) | 메모 |
|---|---|---|---|
| **Chatwoot 기반 문의 통합함** | Chatwoot Community Edition — **MIT** | **$390 구축 + $99/월** | 여러 채널(웹채팅·이메일·SNS) 문의를 한 수신함으로 모으는 고객 응대 자동화. MIT라 커스터마이즈·재판매 제약이 적음. n8n과 같은 "결과물만 전달" 원칙 유지 |
| **Listmonk 기반 뉴스레터·재방문 캠페인** | Listmonk — **AGPLv3** | **$290 구축 + $79/월** | 고객 명단 관리·캠페인 발송. AGPL이므로 **소스 수정본을 고객에게 제공/공개해야 할 의무**가 생길 수 있음 → 수정 없이 그대로 운영하거나, 수정 시 소스 공개 범위를 사전에 정리 |

- 두 상품 모두 **첫 판매 이후에만** 착수하고, 착수 전 라이선스 원문을 다시 확인합니다.
- 가격은 가안이며 판매 전에 확정하지 않습니다.
