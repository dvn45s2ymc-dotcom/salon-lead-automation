# salon-lead-automation

미용실·네일샵·치과·메드스파 같은 예약제 소상공인을 위한 **문의 1분 내 자동 답장 + 리뷰 요청 + 24시간 전 리마인더 + 노쇼 재예약 유도** 자동화 패키지입니다.
운영자가 **직접 구축·운영(done-for-you)** 하고, 클라이언트는 완성된 결과물(자동 답장·직원 알림·리마인더·리뷰 요청)만 받습니다.

> 상태: **결제 가능 (Live)** — Gumroad에 결제 링크 2종이 공개·발행되어 있습니다(2026-12-31, HTTP 200 확인). 영업 메시지 발송·홍보는 아직 하지 않았습니다.
>
> | 상품 | 가격 | 결제 링크 |
> |---|---|---|
> | One-Time Setup (일회성 구축) | **$490** | https://howler27050.gumroad.com/l/salon-lead-automation-setup |
> | Monthly Care (월 멤버십) | **$149 / month** | https://howler27050.gumroad.com/l/salon-lead-automation-monthly |
>
> 약정 없음(월 단위, 언제든 해지). **No guaranteed bookings or revenue** — 예약 수·매출·리뷰 증가를 보장하지 않으며, 시스템이 실제로 하는 일(자동 답장·직원 알림·리뷰 요청·리마인더·노쇼 재예약 안내)만 제공합니다.

---

## 1. 상품 요약

| 항목 | 내용 |
|---|---|
| 상품명 | `salon-lead-automation` |
| 구축비 | **$490 선불 (1회)** — 워크플로 구축·어댑터 연결·테스트·직원 알림 세팅·1회 조정 포함 |
| 월 이용료 | **$149 / 월** — 운영·호스팅·모니터링·월 1회 조정·어댑터 유지보수 |
| 약정 | 없음 (월 단위, 언제든 해지) |
| 고객이 받는 것 | 결과물만 — 자동 답장, 직원 알림, 리뷰 요청, 리마인더, 노쇼 재예약 메시지, 월간 요약 |
| 고객이 받지 않는 것 | n8n 접속 계정, 워크플로 편집 화면, 워크플로 JSON 사본, 워크플로 생성·수정 권한 |
| 사용 도구 | self-hosted n8n (Sustainable Use License / fair-code) + Email·SMS·Slack·Telegram 어댑터 |
| 예약 소프트웨어 | **Cal.com·Cal.diy 미사용** — 고객의 기존 예약 시스템을 HTTP 어댑터로만 연동 |

### 3가지 자동화 기능

| # | 트리거 | 동작 |
|---|---|---|
| 1 | **신규 문의 접수** (웹hook `POST /salon/inquiry`) | 1분 내 **자동 답장**(Email 어댑터 → SMS 어댑터) 발송 + **담당자 알림**(Slack → Telegram). 연락처가 없으면 직원에게 수동 대응 경고 |
| 2 | **방문 완료** (웹hook `POST /salon/visit-completed`) | 체크아웃 2시간 후 **리뷰 요청** 자동 발송(Email → SMS) + 발송 기록 Slack 로그. 연락처가 없으면 수동 발송 알림 |
| 3 | **예약 전날 24시간 전 리마인더 + 노쇼 후 재예약 유도** (15분/30분 스케줄) | 24시간 내 예약에 리마인더 발송 후 발송 표시 · 노쇼(`status=no_show`) 감지 시 1일 뒤 재예약 안내 발송 + 발송 표시 + Slack 알림 |

### 0 → 첫 결제 우선순위

1. **워크플로 구조 검증** — `python3 scripts/validate_n8n.py` (현재 14/14 PASS, 상세는 §5).
2. **n8n 테스트 인스턴스 import·실행 1회** — 실제 n8n UI import 테스트는 아직 미실시(아래 한계 참고). 어댑터 자리에 테스트 수신함(이메일·SMS)을 붙여 3개 흐름을 한 번씩 실행.
3. **60초 데모 영상 1개** — `DEMO_SCRIPT.md` 대본·6컷 순서 그대로 녹화.
4. **결제 링크 — 준비 완료** — Gumroad에 $490 일회성(https://howler27050.gumroad.com/l/salon-lead-automation-setup)과 $149/월 멤버십(https://howler27050.gumroad.com/l/salon-lead-automation-monthly) 발행 완료. 절차·기록은 `PAYMENT_SETUP.md` 참고.
5. **타깃 1곳에 데모 제안** — `SALES.md` 기본 틀 사용. 발송은 승인 후에만.
6. **첫 결제 → 온보딩** — `CHECKLIST.md` 순서대로 구축, 클라이언트에게는 결과물만 전달.
7. **후순위 상품은 첫 판매 후에만** — `LICENSE_NOTES.md`의 Chatwoot·Listmonk은 1번 판매 전에는 착수하지 않음.

---

## 2. 저장소 구성

| 경로 | 설명 |
|---|---|
| `workflow/salon-lead-automation.json` | n8n import용 워크플로 JSON — 노드 30개, 연결 24개(엣지 26), 트리거 4개 |
| `scripts/validate_n8n.py` | 구조·스키마 검증 스크립트 (JSON 파싱, 필수 필드, id/name 중복, 연결 정합성, 트리거 도달성, Cal.com 0건) |
| `scripts/validation-report.txt` | 검증 실행 결과 (14/14 PASS) |
| `SALES.md` | 발송 문구 기본 틀, 60초 데모 제안 스크립트, FAQ·거절 대응, n8n 라이선스 경계 안내 |
| `CHECKLIST.md` | 온보딩 체크리스트, 결제 링크 연결 자리, 클라이언트 전달 범위 |
| `DEMO_SCRIPT.md` | 60초 영상 대본 + 화면 캡처 순서(1→6컷) |
| `PAYMENT_SETUP.md` | $490 선불 + $149/월 결제 링크 준비 절차 및 실행 기록(Gumroad 기존 계정에 2종 발행 완료, Stripe/PayPal 대안 비교) |
| `LICENSE_NOTES.md` | n8n Fair-Code 허용/금지 요약, Cal.com 제외 이유, 후순위 상품 |

> 고객 타깃 리스트·맞춤 발송 문구 같은 영업 자료는 **이 PUBLIC 저장소에 넣지 않습니다**(로컬 보관).

---

## 3. 워크플로 구조 (노드 30 · 트리거 4)

```
[흐름 1] Inquiry Webhook ─▶ Normalize Inquiry ─▶ Has Contact Channel?
   ├─(true)─▶ Auto-Reply · Email Adapter ─▶ Auto-Reply · SMS Adapter ─▶ Staff Alert · Slack ─▶ Staff Alert · Telegram
   └─(false)▶ Staff Alert · Missing Contact (Slack)

[흐름 2] Visit Completed Webhook ─▶ Normalize Visit ─▶ Client Has Email or Phone?
   ├─(true)─▶ Review Delay · 2h ─▶ Review Request · Email Adapter ─▶ Review Request · SMS Adapter ─▶ Review Request Sent · Slack Log
   └─(false)▶ Staff Alert · No Contact for Review (Slack)

[흐름 3a] Every 15 Min · Reminder Check ─▶ Fetch Upcoming Appointments (Booking Adapter) ─▶ Split Appointments
          ─▶ Due Within 24h & Not Reminded? ─(true)─▶ Send 24h Reminder · Messaging Adapter ─▶ Mark Reminder Sent (Booking Adapter)

[흐름 3b] Every 30 Min · No-Show Check ─▶ Fetch Recent Appointments (Booking Adapter) ─▶ Split Recent Appointments
          ─▶ Is No-Show? ─(true)─▶ Rebooking Delay · 1 Day ─▶ No-Show Rebooking Offer · Messaging Adapter
          ─▶ Mark Rebooking Offer Sent (Booking Adapter) ─▶ Staff Alert · No-Show Follow-up (Slack)
```

| 노드 종류 | 개수 |
|---|---|
| `n8n-nodes-base.webhook` | 2 |
| `n8n-nodes-base.scheduleTrigger` | 2 |
| `n8n-nodes-base.set` | 2 |
| `n8n-nodes-base.if` | 4 |
| `n8n-nodes-base.wait` | 2 |
| `n8n-nodes-base.httpRequest` | 10 (Email/SMS/Messaging/Booking 어댑터) |
| `n8n-nodes-base.splitOut` | 2 |
| `n8n-nodes-base.slack` | 5 |
| `n8n-nodes-base.telegram` | 1 |

### 어댑터 계약 (교체 가능한 경계)

외부 서비스 키·업체 계정은 워크플로에 하드코딩하지 않고 **환경변수 + 어댑터 URL**로 분리했습니다.

| 환경변수 | 용도 | 기본값(플레이스홀더) |
|---|---|---|
| `SALON_EMAIL_ADAPTER_URL` | 자동 답장·리뷰 요청 이메일 발송 | `https://email-adapter.example.com/v1/...` |
| `SALON_SMS_ADAPTER_URL` | 자동 답장·리뷰 요청 문자 발송 | `https://sms-adapter.example.com/v1/...` |
| `SALON_MESSAGING_ADAPTER_URL` | 24h 리마인더·노쇼 재예약 메시지 | `https://messaging-adapter.example.com/v1/...` |
| `SALON_BOOKING_ADAPTER_URL` | 고객 예약 시스템 조회/표시 | `https://booking-adapter.example.com` |
| `SALON_ADAPTER_KEY` | 어댑터 공통 인증 헤더(`X-Adapter-Key`) | `REPLACE_WITH_ADAPTER_KEY` |
| `SALON_TELEGRAM_CHAT_ID` | 직원 알림 Telegram 채팅방 | `-1000000000000` |
| `SALON_REVIEW_LINK` | 기본 리뷰(Google 등) 링크 | (빈 값 → 방문 payload의 `review_link` 사용) |

- **Email/SMS 어댑터**: `POST { to, template, body, ... }` → `200 OK` 면 무엇이든 교체 가능(SendGrid·Postmark·Resend·Mailgun·Twilio·Vonage 또는 매장이 쓰는 기존 도구).
- **Booking 어댑터**: `GET /v1/appointments/upcoming?window_hours=24&reminder_sent=false` → `{ "appointments": [ { "appointment_id", "client_name", "client_email", "client_phone", "service", "starts_at", "hours_until", "status" } ] }`. `POST /v1/appointments/{id}/reminder-sent`, `POST /v1/appointments/{id}/rebooking-offer-sent`로 발송 표시. 매장 예약 도구 API나 Google Sheets 조회로 교체.
- **Slack·Telegram**: n8n 자격증명으로 연결(Slack 채널 기본값 `#salon-leads`).

---

## 4. n8n 라이선스 준수 구조 (fair-code / Sustainable Use License)

- n8n은 **self-hosted Community edition** 을 운영자(우리) 인스턴스에서만 실행합니다.
- 클라이언트는 **n8n UI·API·워크플로 편집기에 접근하지 않습니다.** 워크플로 생성·수정은 운영자만 하고, 클라이언트는 **결과물(자동 답장·알림·리마인더·리뷰 요청)** 만 받습니다.
- 클라이언트가 자기 계정(이메일 발송 도구, 예약 도구 등)을 어댑터에 연결하는 것은 허용 범위입니다 — 단 워크플로 로직은 만들거나 바꿀 수 없습니다.
- **n8n 접속 자체·호스팅을 판매하거나 화이트라벨하지 않습니다.** 고객에게 워크플로 JSON 사본을 넘기지 않습니다.
- 자세한 허용/금지 요약과 근거 링크는 `LICENSE_NOTES.md` 참고.

## 5. Cal.com 미사용

- **Cal.com과 Cal.diy는 이 상품 라인에서 사용하지 않습니다.** 예약 연동은 고객의 기존 예약 시스템을 HTTP 어댑터로 조회/표시하는 방식만 씁니다.
- 워크플로 JSON에 Cal.com·Cal.diy 노드·링크·임베드·문자열이 **0건**임을 `scripts/validate_n8n.py`가 검사합니다.

---

## 6. 검증 결과

```
$ python3 scripts/validate_n8n.py workflow/salon-lead-automation.json
RESULT: PASS — 14/14 checks passed, 0 JSON errors, 0 Cal.com references
```

- JSON 파싱 오류 **0** · 노드 **30** · 연결 소스 **24** · 엣지 **26** · 트리거 **4**
- 필수 필드(`name/nodes/connections/settings/meta`, 노드별 `id/name/type/typeVersion/position/parameters`) 전부 충족
- 노드 id **30개 고유** · 이름 **30개 고유** · 모든 연결 source/target이 실제 노드 이름과 일치 · 트리거에서 30/30 노드 도달 가능
- Cal.com / Cal.diy 참조 **0건**

> **검증 한계 (솔직히)**: **구조·스키마 검증 완료. 실제 n8n UI import 테스트는 미실시.**
> 이 저장소의 검증 스크립트는 JSON 구조만 확인하며, 실제 n8n 인스턴스에 import해서 실행해 보는 테스트는 하지 않았습니다. 첫 사용 전 테스트 인스턴스에서 import 1회를 권장합니다.

---

## 7. 가격·결제·문의

- 구축 **$490 선불** + 월 **$149** (약정 없음)
- 결제 링크 (Gumroad, 2026-12-31 발행 · HTTP 200 확인):
  - One-Time Setup **$490**: https://howler27050.gumroad.com/l/salon-lead-automation-setup
  - Monthly Care **$149/month**: https://howler27050.gumroad.com/l/salon-lead-automation-monthly
- 약정 없음 · **No guaranteed bookings or revenue** (예약·매출·리뷰 증가를 보장하지 않음)
- 절차·환불·실행 기록: `PAYMENT_SETUP.md`
