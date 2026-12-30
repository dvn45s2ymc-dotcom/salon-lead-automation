# DEMO_SCRIPT.md — 60초 데모 영상 대본 + 화면 캡처 순서 (1→6컷)

- 길이: **60초** (세로 1080×1920 우선, 가로 1920×1080도 동일 대본으로 가능)
- 목적: 타깃 업체에 "이 매장 이름으로 만든 60초 데모"라고 보낼 수 있는 영상 1개
- 소재: **가상의 데모 매장**("Demo Salon")과 테스트 번호·테스트 이메일만 사용. 실제 고객 개인정보·실제 타 업체 화면은 넣지 않는다.
- 내레이션: 영어(타깃이 영어권). 자막은 내레이션과 같은 문장으로 크게.
- 녹화 전: 화면의 전화번호·이메일은 테스트 값인지 확인, 브라우저 탭·알림·계정 이메일 등 개인정보가 보이지 않게 정리.

---

## 60초 대본 (컷별)

| 컷 | 시간 | 화면 (무엇을 보여줄까) | 내레이션 (영어) | 화면 자막 |
|---|---|---|---|---|
| **1** | 0:00–0:08 | 데모 매장 웹사이트의 문의 폼(휴대폰 화면). 이름·서비스·연락처를 입력하고 **Send** 누르는 순간까지 | "This is what happens when a new client sends an inquiry to your salon." | New inquiry → 0:00 |
| **2** | 0:08–0:18 | 받은편지함(또는 문자함)에 자동 답장이 도착한 화면. **수신 시각**과 문의 시각을 나란히 보여 주기 (1분 이내) | "Within one minute, they get a friendly reply — while you're still with a client." | Reply in < 1 minute |
| **3** | 0:18–0:28 | Slack(또는 Telegram) 직원 알림 화면: 고객 이름, 서비스, 연락처, "Reply personally within the hour" | "At the same time, your team gets an alert on Slack or Telegram so someone can follow up personally." | Staff alerted instantly |
| **4** | 0:28–0:40 | 방문 완료 처리 → 2시간 뒤(영상에서는 시간 경과 표시) 고객 휴대폰에 리뷰 요청 문자가 도착한 화면. Google 리뷰 링크 포함 | "After a visit, the system waits a couple of hours and then asks happy clients for a Google review — automatically." | Reviews on autopilot |
| **5** | 0:40–0:50 | 두 화면 분할: ① 예약 전날 리마인더 문자가 간 화면 ② 노쇼 처리 후 다음 날 "we missed you — want a new time?" 재예약 문자가 간 화면 | "The day before an appointment, it sends a reminder. If someone doesn't show up, it sends a friendly rebooking message the next day." | Reminders + no-show rebooking |
| **6** | 0:50–1:00 | 엔드카드: 로고 자리 + "salon-lead-automation" / "Setup $490 · $149/month · no contract" / "Reply to get this set up for your salon" | "This is built and run for you — you never touch the tool. Setup is four-ninety, then a hundred forty-nine a month. Want it running for your salon?" | $490 setup · $149/mo · no contract |

---

## 화면 캡처 순서 (1→6컷)

녹화는 **아래 순서대로 6개 장면을 먼저 캡처**한 뒤 편집에서 자르고 붙이는 방식이 가장 빠릅니다. (각 장면 10~20초씩 넉넉히 찍어 두고, 편집에서 8~12초로 자릅니다.)

1. **컷 1 — 문의 접수**
   - 데모 매장 문의 페이지(휴대폰 크기)에서 폼 작성 → 전송 성공 화면까지.
   - 준비: 테스트 문의 payload(name: "Jamie Test", service: "Gel Manicure", email/phone: 테스트 값)를 미리 정해 둔다.
   - 타임스탬프가 화면에 보이면 2컷과 비교가 쉬움(시계 앱 또는 타임스탬프가 찍힌 화면).
2. **컷 2 — 1분 내 자동 답장**
   - 테스트 이메일함(또는 테스트 문자 수신 화면)에서 자동 답장 도착 → 메일을 열어 본문과 수신 시각을 보여 줌.
   - 문의 시각과 수신 시각의 차이가 1분 이내임을 자막으로 강조.
3. **컷 3 — 직원 알림**
   - Slack `#salon-leads`(또는 Telegram) 알림 메시지 화면. 고객 이름·서비스·연락처·"Auto-reply already sent" 문구가 보이게.
   - 알림이 도착하는 순간의 소리/배지가 보이면 좋음.
4. **컷 4 — 방문 완료 → 리뷰 요청**
   - 방문 완료 웹hook을 테스트로 보내는 화면(또는 "Visit completed" 관리 화면) → 리뷰 요청 문자가 도착한 휴대폰 화면.
   - 실제 대기 2시간은 영상에서 "2 hours later" 자막으로 대체(테스트 시 지연은 1분으로 줄여 촬영).
5. **컷 5 — 24h 리마인더 + 노쇼 재예약**
   - 좌/우 또는 상/하 분할: ① 리마인더 문자 ② 노쇼 후 재예약 문자.
   - 각 문자가 어떤 예약 상태에서 나온 것인지 한 줄 자막(Reminder / No-show → rebooking).
6. **컷 6 — 엔드카드**
   - 정적 카드 3~5초: `salon-lead-automation`, `Setup $490 · $149/month · no contract`, `Built and run for you`.
   - 가격·문의 답장 유도 문구만. 개인 전화번호·계좌·주소는 넣지 않는다.

---

## 제작 메모

- **컷 1→2 사이에 실제 1분 이상 기다리는 장면은 넣지 않는다.** 편집으로 타임스탬프만 보여 준다.
- 모든 장면은 **테스트 데이터**로만 촬영한다. 데모 매장 이름은 "Demo Salon" 같은 가상 이름.
- 데모에서 보여 주는 내용은 실제로 그 워크플로가 하는 일과 일치해야 한다(과장 금지: "고객이 자동으로 예약된다" 같은 말은 하지 않는다 — 이 시스템은 **답장·알림·리뷰 요청·리마인더·재예약 안내**를 한다).
- 영상 파일명 예: `salon-lead-automation-demo-60s.mp4`
- 영상 링크는 승인 후 `SALES.md` §1 "데모 요청에 답할 때"의 `[데모 영상 링크]` 자리에 넣는다.
