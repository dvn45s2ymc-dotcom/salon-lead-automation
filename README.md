# Salon Lead Automation

**Done-for-you lead response, review requests, and appointment reminders for salons, med spas, nail shops, and dental clinics.**

New inquiries get a friendly reply within 1 minute. Happy clients get asked for a review automatically. Tomorrow's clients get a reminder, and no-shows get a friendly rebooking message. You never touch the automation tool — we build it, connect it, and run it for you.

- **One-time Setup — $490** → https://howler27050.gumroad.com/l/salon-lead-automation-setup
- **Monthly Care — $149/month, no contract** → https://howler27050.gumroad.com/l/salon-lead-automation-monthly

> No guaranteed bookings or revenue. This service sends the messages described below and nothing more.

---

## The problem

Most new client inquiries arrive while you are with a client, mid-service, or after closing. If the reply waits a few hours, many people simply book somewhere else. The same happens after a visit: happy clients mean to leave a review but never get around to it, and a missed appointment usually becomes a lost client.

## What gets automated

| # | Trigger | What happens automatically |
|---|---|---|
| 1 | **New inquiry** (website form, chat, or missed-call inbox) | A friendly auto-reply goes out within 1 minute by email and/or SMS. Your team gets an instant alert on Slack or Telegram so someone can follow up personally. If no contact channel is available, staff get a manual follow-up alert. |
| 2 | **Visit completed** (checkout or booking tool update) | About 2 hours after the visit, the client receives a review request with your Google review link. Every send is logged. |
| 3 | **24 hours before an appointment** | The client receives a reminder, and the appointment is marked as reminded so it is never sent twice. |
| 4 | **No-show** | The next day, the client receives a friendly rebooking message, and your team gets a heads-up on Slack. |

## Pricing

| Plan | Price | What is included |
|---|---|---|
| **One-Time Setup** | **$490** (one-time, paid before the build starts) | Workflow build, connection to your email/SMS and booking tools, end-to-end testing on your chosen channels, staff alert setup, and one round of adjustments. |
| **Monthly Care** | **$149 / month** (no contract, cancel any time) | Ongoing monitoring of auto-replies, review requests, and reminders, copy and timing adjustments on request, and support for failed message recovery. |

**Get started on Gumroad:**

- Setup — $490: https://howler27050.gumroad.com/l/salon-lead-automation-setup
- Monthly Care — $149/month: https://howler27050.gumroad.com/l/salon-lead-automation-monthly

Checkout and billing are handled by Gumroad. The listing shows the exact price and terms at checkout.

## How it works

1. **Checkout** — book the $490 Setup on Gumroad. Monthly Care can be added at the same time or after go-live.
2. **Short intake** — we collect your business name, the channels where inquiries arrive, your booking tool, your review link, and the tone you want.
3. **We build and test** — we connect your existing email/SMS tools and booking system, then run test inquiries, visits, reminders, and no-shows through the whole flow.
4. **Go live** — your team starts receiving alerts, and your clients start receiving replies, review requests, and reminders. Changes are requested from us and we apply them.

This service sits in front of your existing booking system. It does not replace it, and you do not need to switch tools.

## What you receive — and what you do not

**You receive:**

- Auto-replies sent to new inquiries, and alerts to your team
- Review requests sent after visits, with delivery logs
- 24-hour appointment reminders and no-show rebooking messages
- A monthly summary (messages sent, response times, review requests — measured values only)
- A single point of contact for any change request

**You do not receive:**

- A login to the automation platform or its workflow editor
- Workflow source files or API access
- Access to any other client's data

The automation is built and maintained on our infrastructure. Clients receive the results only. This separation is required by the fair-code license of the automation tool we use.

## Frequently asked questions

**We already have online booking.**
Great — this does not replace your booking system. It sits in front of it: it replies to inquiries from forms, DMs, or missed calls, and handles review requests, reminders, and no-show follow-ups. Your booking tool stays as it is.

**How much is it?**
Setup is $490 one-time and $149/month, no contract. That includes building it, connecting your email/SMS, and maintaining it.

**Can I edit the workflow myself?**
No — we run and maintain the system for you. If you want a change to the wording or timing, tell us and we will adjust it.

**Who sees our client data?**
Only the minimum needed to send each message: name, contact, service, and appointment time. We do not sell or share it, and access is limited to running the service for you. Data provided by a client is used only to deliver the service and is deleted when the service ends.

**Is this compliant with SMS and privacy rules?**
We configure an opt-out (for example, "STOP") and quiet hours, and we respect the rules that apply where you operate (such as TCPA, GDPR, or PECR). We do not message your clients for any other purpose.

**Refunds and cancellation**
Setup fee: 100% refund if you cancel before the build starts; after the build starts, refunds are agreed based on the stage reached. Monthly Care: no contract, cancel any time — no further charge from the next billing date.

**Do you guarantee more bookings or reviews?**
No. We do not guarantee bookings, revenue, or review counts. We deliver the messages and alerts described on this page.

**Where are you based?**
We work remotely with salons in the US, UK, Canada, and Australia.

## For developers: repository contents

This public repository documents the workflow structure behind the service.

| Path | Description |
|---|---|
| `workflow/salon-lead-automation.json` | n8n workflow export — 30 nodes, 24 connection sources (26 edges), 4 triggers |
| `scripts/validate_n8n.py` | Structural validator (JSON parsing, required fields, unique ids/names, connection integrity, trigger reachability, no Cal.com references) |
| `scripts/validation-report.txt` | Latest validator output — 14/14 checks passed |

Run the validator:

```bash
python3 scripts/validate_n8n.py workflow/salon-lead-automation.json
```

**Validation scope:** the validator checks the structure and schema of the workflow JSON only. Importing and running it in a live n8n instance was not part of this validation. The workflow sends messages through replaceable HTTP adapters (email, SMS, messaging, booking) whose URLs and keys are supplied as environment variables — no credentials are stored in this repository.

## Questions

Open an issue in this repository: https://github.com/dvn45s2ymc-dotcom/salon-lead-automation/issues
