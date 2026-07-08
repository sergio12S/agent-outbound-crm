# 📊 Investor & Partner Relations CRM Ledger

This ledger tracks all outbound communication, campaigns, and status updates for outbound investor relations and business development.

## 🚀 Active Campaigns

### Campaign 1: Frontier AI & Deep Tech VCs (July 2026)

**Sender:** [SENDER_NAME] (<[SENDER_EMAIL]>)  
**Method:** Custom SMTP Outbox CLI Script (`scripts/send_pitch.py`)  
**Focus:** [Company Tagline/Short Description]

| # | Date Sent | Organization | Contact Person | Contact Email | Strategy / Template | Status | Follow-Up Date | Notes / Responses |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | YYYY-MM-DD | Example Capital | Jane Doe | `jane@examplecapital.com` | `cold_outreach` | **SENT** | YYYY-MM-DD | Insert personalized notes here. |
| 2 | YYYY-MM-DD | Venture Partners | John Smith | `john@venturepartners.com` | `demo_first` | **MEETING** | YYYY-MM-DD | Initial meeting scheduled for Zoom. |

---

## 📈 Status Definitions

Autonomous agents and founders must update the status of each outreach according to the following stages:

* **SENT:** Email has been successfully transmitted via SMTP and logged in IMAP.
* **BOUNCED:** The email address was invalid, or the mail server rejected the message.
* **REPLIED:** The investor responded to the pitch (requires manual review or agent analysis).
* **MEETING:** A meeting/call has been successfully scheduled.
* **DUE_DILIGENCE:** The investor is reviewing the pitch deck, financials, or technical specs.
* **TERM_SHEET:** Active negotiation of investment terms and valuation.
* **CLOSED:** Investment round closed or partnership finalized.
* **PASS:** The investor has passed on this round/opportunity.

---

*Note: Keep this ledger updated after every email transmission. Agents must parse this file to find active follow-up deadlines.*
