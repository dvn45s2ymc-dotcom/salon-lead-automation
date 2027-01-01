# PAYMENT_SETUP.md — $490 선불 + 월 $149 구독 결제 링크 준비 절차

> **상태: 2026-12-31 실행 완료 (Gumroad 기존 계정 · 선택지 C)**
> 기존 Gumroad 계정(`howler27050.gumroad.com`)에 상품 2종을 **생성·발행(Publish)**했습니다(신규 결제 계정 없음, 기존 상품 수정 없음). DM 발송·홍보·정산 설정 변경 없음.
> - $490 일회성: https://howler27050.gumroad.com/l/salon-lead-automation-setup (상품 ID `ewyrk` · 편집 https://gumroad.com/products/ewyrk/edit)
> - $149/월 멤버십: https://howler27050.gumroad.com/l/salon-lead-automation-monthly (상품 ID `ebblbc` · 편집 https://gumroad.com/products/ebblbc/edit)
> 아래는 실행 당시 절차 기록입니다.
> 수수료·가입 가능 국가는 시점과 계정 유형에 따라 달라집니다. 링크를 만드는 화면에 표시되는 실제 수수료를 확인하고 진행하세요(아래 수치는 참고용이며 단정하지 않습니다).

목표 상품 구조:

| 항목 | 금액 | 결제 방식 |
|---|---|---|
| 구축비 (setup) | **$490** | 1회 선불 — 구축 시작 전 결제 |
| 월 이용료 (monthly) | **$149 / 월** | 월 구독(자동 갱신, 약정 없음) |

---

## 1. 세 가지 선택지 비교

| | **A. Stripe Payment Link** | **B. PayPal Subscriptions / 인보이스** | **C. Gumroad (기존 계정)** |
|---|---|---|---|
| 준비 난이도 | 링크 1개로 끝. 구독은 Payment Link에서 "Subscription" 상품으로 생성 | PayPal 비즈니스 계정에서 구독 플랜·상품 생성 또는 매번 인보이스 | 기존 Gumroad 계정에 상품 2개(일회성 + 멤버십) 등록 |
| $490 일회성 | ✅ Payment Link | ✅ 인보이스/상품 링크 | ✅ 디지털 상품(가격 $490) |
| $149/월 구독 | ✅ Subscription Payment Link | ✅ Subscriptions(자동 청구) | ✅ Membership(월 구독) |
| 신규 계정 필요 | **Stripe 계정 새로 만들어야 함 → 현재 금지** | 기존 PayPal 사용 가능(구독 기능 활성 여부 확인 필요) | **기존 계정 사용(신규 아님)** |
| 한국(개인·사업자) 가입 가능성 | 한국은 Stripe 지원 국가 목록에 없는 것으로 알려짐 — 가입 화면에서 국가 선택 가능 여부 **미확인** | PayPal은 이미 사용 중(USD 인보이스 확인) | 이미 상품 47종 판매 중 |
| 수수료 | 카드 결제 수수료(국가·카드별). 링크 생성 화면에서 확인 | 국제 상품·서비스 수수료(국가·통화별). PayPal 화면에서 확인 | Gumroad 판매 수수료(비율제) + 결제 처리분. 상품 생성 화면에서 확인 |
| 고객이 쓰는 결제 수단 | 카드 | PayPal 잔액·카드·일부 국가 계좌 | 카드·PayPal 등 Gumroad 지원 수단 |
| 장점 | 결제 경험 가장 매끄러움 | 이미 보유·달러 인보이스 가능 | **가장 빨리 공개 링크 확보 가능**(기존 계정) |
| 단점 | **신규 계정 생성 금지(현재)** + 한국 지원 불확실 | 고객이 PayPal 계정 없으면 이탈 가능 | 수수료율이 Stripe/PayPal보다 높음 |

### 현재 상황에서의 추천 순서

1. **C. Gumroad 기존 계정** — 새 계정 생성 없이 $490 상품 + $149/월 멤버십 링크를 가장 빨리 만들 수 있음.
2. **B. PayPal 구독/인보이스** — 기존 PayPal로 구독 플랜이 생성 가능하면 보조 결제 수단(고객이 Gumroad를 꺼릴 때).
3. **A. Stripe** — 신규 계정 생성이 금지되어 있고 한국 지원 여부도 불확실하므로 **이번 단계에서는 보류**. 승인으로 계정 생성이 허용되고 가입 가능 국가가 확인될 때만 검토.

> 세 선택지 모두 **승인 후에만** 실행합니다. 이 문서는 절차만 준비한 상태입니다.

---

## 2. 실행 절차 (승인 후)

### A. Stripe Payment Link (보류 — 승인 + 가입 가능 확인 시에만)

1. Stripe 계정 가입 가능 국가(한국) 여부를 가입 화면에서 확인.
2. Products → `salon-lead-automation — Setup` ($490, one-time) 생성 → **Payment Link** 생성.
3. Products → `salon-lead-automation — Monthly` ($149, recurring monthly) 생성 → **Subscription Payment Link** 생성.
4. Payment Link 설정: 고객 이메일 수집(필수), 프로모션 코드 불필요, 약관·환불 문구 링크 연결.
5. 생성된 링크 2개를 `CHECKLIST.md` §0의 `[STRIPE_OR_PAYPAL_SETUP_LINK_490]`·`[STRIPE_OR_PAYPAL_SUBSCRIPTION_LINK_149]` 자리에 기록(로컬에서 관리).

### B. PayPal Subscriptions / 인보이스 (기존 계정)

1. PayPal 비즈니스 계정에서 Subscriptions(정기 결제) 플랜 기능이 보이는지 확인.
2. 플랜 `salon-lead-automation monthly` — **$149 / 1개월 / 자동 갱신 / 해지 자유**로 생성.
3. 구독 링크와 함께 $490 일회성은 **인보이스**로 발송(기존에 써 온 USD 인보이스 방식).
4. 고객에게는 "Setup invoice $490 + subscription link $149/month" 두 줄로 안내.

### C. Gumroad (기존 계정, 가장 빠름)

1. Gumroad 대시보드 → New product.
2. 상품 1: `salon-lead-automation — Setup` · 가격 **$490** · 일회성 · 설명에 "One-time setup fee for done-for-you salon lead automation".
3. 상품 2: `salon-lead-automation — Monthly` · 가격 **$149** · **Membership / 월 구독** 옵션으로 생성 · 설명에 "Monthly managed service. No contract. Cancel anytime."
4. 상품 설명에 포함할 것: 3가지 기능(문의 1분 내 자동 답장·방문 후 리뷰 요청·24시간 전 리마인더 + 노쇼 재예약), 클라이언트는 결과물만 받고 n8n 접근 권한은 없다는 점, 환불 정책(§5), 문의 방법.
5. 상품 공개 범위 확인(일반 판매 가능 상태) — **발송·홍보는 하지 않음. 링크만 확보.**
6. 링크 2개를 `CHECKLIST.md` §0 자리에 기록.

---

## 3. 승인 요청 체크리스트 (사용자가 눌러야 할 것)

- [ ] **결제 링크 생성 승인** — "기존 Gumroad 계정에 $490 상품 + $149/월 멤버십 생성" (또는 PayPal 구독 링크). 승인 전에는 생성하지 않음.
- [ ] (선택) PayPal 구독 기능 사용 가능 여부 확인
- [ ] (선택) Stripe 신규 계정 생성 허용 여부 — 허용하지 않으면 보류 유지

---

## 4. 링크 확보 후 연결 자리

| 자리표시자 | 들어갈 값 | 어디에 쓰나 |
|---|---|---|
| `[STRIPE_OR_PAYPAL_SETUP_LINK_490]` | $490 일회성 결제 링크 | `CHECKLIST.md` §0, 첫 응답 후 가격 안내 |
| `[STRIPE_OR_PAYPAL_SUBSCRIPTION_LINK_149]` | $149/월 구독 링크 | `CHECKLIST.md` §0, 온보딩 안내 |
| `[GUMROAD_OR_INVOICE_LINK]` | Gumroad 상품 또는 PayPal 인보이스 | 대안 결제 |

- `SALES.md` 첫 메시지에는 **가격·링크를 넣지 않는다.** 상대가 데모를 요청하고 가격을 물었을 때만 위 링크를 쓴다.

---

## 5. 환불·약정 문구 초안

- **구축비 $490**: 구축 착수 전 취소 시 100% 환불. 착수 후에는 진행 단계에 따라 협의.
- **월 $149**: 약정 없음. 언제든 해지 가능, 해지 시 다음 결제일부터 청구 없음.
- **보장하지 않는 것**: 매출·예약 증가·리뷰 증가 수치를 보장하지 않음. 시스템이 실제로 하는 일(자동 답장·알림·리뷰 요청·리마인더·재예약 안내)만 명시.
- **데이터**: 클라이언트가 제공한 연락처·예약 정보는 서비스 제공 목적으로만 사용, 제3자 판매 없음. 해지 시 삭제.

---

## 6. 하지 말아야 할 것

- 승인 없이 결제 계정 생성(Stripe·Lemon Squeezy 등) 금지.
- 승인 없이 상품 공개·홍보·발송 금지.
- 이 PUBLIC 저장소에 계좌번호·개인 이메일·전화번호·API 키를 적지 않는다.
