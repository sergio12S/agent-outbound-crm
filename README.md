# 🚀 Agent-Driven Investor Pitching Repository Template

This repository is a structured workspace designed for autonomous agents and founders to orchestrate, execute, and track outbound investor outreach and business development campaigns. It provides a standardized framework of agent skills, target navigation matrices, email templates, and execution scripts.

## 📂 Repository Structure

```
├── README.md               # Main repository documentation & agent workflow guide
├── CRM.md                  # Unified ledger tracking all outbound outreach and statuses
├── investors/
│   ├── README.md           # Navigation hub for target investors
│   ├── tier1_vc.md         # Top-tier Venture Capital firms categorized by thesis
│   └── angel_investors.md  # Active angel investors and syndicates
├── skills/
│   ├── README.md           # Instructions on how agents should apply these skills
│   ├── investor_research.md# Protocol for researching targets prior to outreach
│   ├── email_customization.md # Guidelines for personalizing pitch templates
│   └── follow_up_protocol.md  # Execution timeline and rules for follow-ups
├── templates/
│   ├── warm_intro.txt      # Pitch template for warm introductions
│   ├── cold_outreach.txt   # Pitch template for cold email campaigns
│   ├── demo_first.txt      # Product-first/video demo outreach template
│   └── followup.txt        # Standard follow-up template
└── scripts/
    ├── send_pitch.py       # Robust CLI tool to send emails via SMTP and sync with IMAP Sent folder
    └── requirements.txt    # Python dependencies for execution
```

---

## 🤖 Agent Execution Workflow

When an autonomous agent is tasked with launching or managing a campaign, it MUST follow this structured protocol:

```mermaid
graph TD
    A[Read CRM.md & investors/] --> B[Identify Target & Thesis]
    B --> C[Execute skills/investor_research.md]
    C --> D[Customize template in templates/]
    D --> E[Run Dry-Run check with scripts/send_pitch.py]
    E --> F{Approved?}
    F -- Yes --> G[Send Email with --send flag]
    F -- No --> D
    G --> H[Update CRM.md & Schedule Follow-Up]
```

### Step 1: Target Selection
- Read the active campaigns in [CRM.md](file:///Users/serg/projects/pitch_marketing/CRM.md) and identify pending/new targets in the [investors/](file:///Users/serg/projects/pitch_marketing/investors/README.md) directory.

### Step 2: Research & Personalization
- Before drafting any email, execute the research steps defined in [skills/investor_research.md](file:///Users/serg/projects/pitch_marketing/skills/investor_research.md).
- Gather relevant data: recent portfolio investments, published articles, Twitter posts, and thesis alignment.

### Step 3: Drafting & Customization
- Choose the correct template from the `templates/` folder (e.g., `templates/cold_outreach.txt`).
- Apply the customization constraints in [skills/email_customization.md](file:///Users/serg/projects/pitch_marketing/skills/email_customization.md) to generate a personalized introduction.

### Step 4: Dry-Run Verification
- Run the python script in dry-run mode to inspect the compiled subject and body:
  ```bash
  python scripts/send_pitch.py --to investor@firm.com --name "Jane Doe" --template cold_outreach --intro "I noticed your recent investment in..."
  ```

### Step 5: Send & Record
- Once verified, execute with the `--send` flag:
  ```bash
  python scripts/send_pitch.py --to investor@firm.com --name "Jane Doe" --template cold_outreach --intro "I noticed your recent investment in..." --send
  ```
- Immediately log the entry in [CRM.md](file:///Users/serg/projects/pitch_marketing/CRM.md) with status **SENT**, the date, and the configured follow-up date (default: 7 days later).

---

## 🛠️ Configuration & Setup

### Environment Variables
To authenticate the sending script, create a `.env` file in the root or export the following environment variables:

```bash
export SMTP_SERVER="your.smtp.server"       # e.g., mail.privateemail.com, smtp.gmail.com
export SMTP_PORT=465                        # 465 (SSL) or 587 (STARTTLS)
export SMTP_PASSWORD="your_smtp_password"
export IMAP_SERVER="your.imap.server"       # e.g., mail.privateemail.com (optional)
export IMAP_PORT=993                        # 993 (SSL) (optional)
export SENDER_NAME="Your Name"
export SENDER_EMAIL="your.email@yourdomain.com"
```

### Installation
Install the necessary python dependencies:
```bash
pip install -r scripts/requirements.txt
```

---

*Disclaimer: All outbound marketing communications must comply with local spam legislation (e.g., CAN-SPAM Act, GDPR, and Swiss federal regulations).*
