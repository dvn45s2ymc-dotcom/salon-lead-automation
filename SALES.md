# SALES.md — salon-lead-automation 영업 자료

> **발송 규칙**: 이 문서의 문구는 **승인 후에만** 실제 발송합니다. 업체 DM·이메일·SNS 게시·결제 실행은 별도 승인 없이 금지. 이 문서는 문구와 대응 스크립트만 담습니다.
> 원칙: 공개된 사실만 말한다. 응답 속도·리뷰 수·매출 같은 **확인되지 않은 숫자를 지어내지 않는다**. 확인 못 한 것은 `미확인`이라고 말하거나 아예 언급하지 않는다.

---

## 1. 발송 문구 기본 틀 (정확히 이 문장 유지)

```
Hi, I noticed [업체명] gets great reviews but new inquiries seem to wait a while for a reply. I built a system that replies within 1 minute and automatically asks happy clients for a review. Want me to send a 60-second demo made for your salon?
```

- 업종이 치과·메드스파·네일샵이면 마지막 단어만 자연스럽게 조정: 치과 `clinic` · 메드스파 `spa` · 네일샵 `salon` · 소형 숍 `shop`.
- `[업체명]`은 공개 상호 그대로. 이름을 모르면 이 틀을 보내지 않는다.
- 가격·링크·첨부는 **첫 메시지에 넣지 않는다.** 상대가 데모를 요청하면 그때 보낸다.
- 첫 메시지 뒤 3~4일 간격으로 최대 2회 팔로업, 그 뒤 중단.

### 팔로업 1 (3일 뒤, 응답 없을 때)

```
Hi again — just following up on the 60-second demo for [업체명]. No cost, no setup needed on your side: I record it with your salon name and send it over. Want me to send it?
```

### 팔로업 2 (4일 뒤, 마지막)

```
Last note from me — happy to send the 60-second demo for [업체명] whenever it's useful. If it's not a priority right now, just reply "no thanks" and I won't follow up again.
```

### 데모 요청에 답할 때 ("SEND" / "Yes" / "Sure")

```
Great — here's the 60-second demo made for [업체명]: [데모 영상 링크 또는 파일]
It shows: (1) a new inquiry gets a reply within 1 minute, (2) happy clients are asked for a review automatically, (3) next-day reminders and a friendly rebooking message after a missed appointment.
If you'd like this running for your salon, setup is $490 one-time and $149/month with no contract. Want me to walk you through it on a quick call?
```

> 데모 영상 링크 자리는 `[데모 영상 링크]` — 실제 링크가 생기기 전에는 보내지 않는다.

---

## 2. 60초 데모 제안 스크립트 (영상 없이 글로 먼저 보낼 때)

> 통화 또는 데모 요청 회신용. 영상 대본은 `DEMO_SCRIPT.md` 참고.

1. **문제 (10초)**  
   "Most new inquiries come in while you're with a client. If the reply waits a few hours, many people just book somewhere else."
2. **해결 (15초)**  
   "This system watches your website form, chat or missed-call inbox. Every new inquiry gets a friendly reply within one minute, and your team gets a Slack or Telegram alert so someone can follow up personally."
3. **리뷰·재방문 (15초)**  
   "After a visit, it asks happy clients for a Google review a couple of hours later. The day before an appointment it sends a reminder, and if someone misses the appointment it sends a friendly rebooking message the next day."
4. **요청 (10초)**  
   "I can send a 60-second demo recorded with your salon's name. Want me to send it?"
5. **가격은 물었을 때만 (10초)**  
   "Setup is $490 one-time, then $149 a month, no contract. I build and run it for you — you never touch the automation tool."

---

## 3. FAQ / 거절 대응

| 상대 반응 | 대응 (짧게) |
|---|---|
| "How much?" | "Setup is $490 one-time and $149/month, no contract. That includes building it, connecting your email/SMS, and maintaining it. Want the 60-second demo first?" |
| "Too expensive." | "I understand. What's the cost of one missed new client for you? If it's not a fit, no problem — the demo is free either way." (가격을 먼저 깎지 않는다. 필요하면 범위를 줄인다: 리뷰 요청만 → 별도 견적 없이 이 상품으로만 안내) |
| "We already have online booking." | "Great — this doesn't replace your booking system. It sits in front of it: replies to inquiries that come through forms, DMs or missed calls, and handles review requests and reminders. Your booking tool stays as is." |
| "We're too busy / no time." | "That's exactly why it's done for you. You don't log into any tool — your team just gets alerts and you receive the replies and reports. Setup takes one short call." |
| "Can I see the workflow / edit it myself?" | "The system runs on my infrastructure and I maintain it for you — you receive the outputs (auto-replies, alerts, reminders), not the tool itself. If you want changes, just tell me and I'll adjust it." (n8n 라이선스 경계 — 아래 §4) |
| "Is this spam / do I need consent?" | "Good question — I only message businesses about a service, and I'll stop if you say so. For your clients, the system sends replies to people who contacted you and reminders/review requests to your own clients; we configure it to include an opt-out and to respect your local rules (TCPA/GDPR/PECR)." |
| "Who sees our client data?" | "Only what's needed: name, contact, service, appointment time go through the adapter to send the message. I don't resell or share it, and access is limited to running the workflow for you." |
| "We already get replies fast." | "Good to hear! Then the review request and no-show rebooking parts may still help — want to see the 60-second demo and judge?" |
| "Not interested / no thanks." | "No problem — thanks for your time. I won't follow up again." (끝. 재연락하지 않는다) |
| "Where are you based?" | "I work remotely with salons in the US, UK, Canada and Australia." (사업장 소재·개인 신상은 확인된 범위 밖으로 말하지 않는다) |

---

## 4. n8n 라이선스 경계 안내 (영업·계약 시 반드시 지킬 것)

n8n Community edition은 **Sustainable Use License (fair-code)** 로, 아래가 허용/금지입니다. (근거: n8n Docs "License FAQ", 2026-12 기준 확인)

**허용**
- 내 인스턴스에서 고객을 위해 워크플로를 구축·운영하고 **구축·유지보수 용역비를 청구**하는 것.
- 고객이 워크플로를 **만들거나 수정할 수 없고 결과물만 받는** 한, 여러 고객을 한 인스턴스로 서비스하는 것.
- 고객이 자기 계정(이메일 발송 도구 등)을 내가 만든 자동화에 연결하는 것.

**금지**
- **n8n 자체를 서비스로 호스팅·판매**하거나 n8n 접속 권한을 파는 것.
- 고객이 워크플로를 직접 **생성·수정·구성**하게 하는 것 (커스텀 UI·API·MCP·AI 에이전트를 통해서도 안 됨).
- n8n을 화이트라벨하거나 포크해서 자체 자동화 제품을 내는 것.
- 라이선스 키가 필요한 엔터프라이즈 기능을 Enterprise 라이선스 없이 쓰는 것.

**계약·영업 문구에서 지킬 한 줄**
> "You get the results — auto-replies, alerts, reminders and review requests — not access to the automation tool. The workflow is built and maintained by me."

- 고객에게 **n8n 로그인·워크플로 JSON·편집 권한을 주지 않는다.**
- 고객 요청이 "직접 수정하고 싶다"로 오면 → 거절이 아니라 "변경 요청은 저에게 주시면 제가 바꿔드립니다"로 안내.
- 고객이 자기 서버에 n8n 설치를 원하면 → 이 상품 범위 밖(별도 협의, n8n Cloud 약관 별도).

---

## 5. 발송 전 자가 점검 (매번)

- [ ] 업체명 철자가 공개 상호와 일치하는가
- [ ] 기본 틀 문장을 그대로 썼는가 (마지막 단어만 업종에 맞게 조정)
- [ ] 첫 메시지에 가격·링크·첨부가 없는가
- [ ] 확인되지 않은 수치(응답 속도, 리뷰 수 등)를 단정하지 않았는가
- [ ] 옵트아웃 문구("no thanks" 등)를 넣었는가
- [ ] **발송 승인을 받았는가**
- [ ] 이미 연락한 곳·거절한 곳에 다시 보내는 것이 아닌가
