# 🧭 Investor Directory & Navigation System

This folder houses lists of target investors categorized by type and investment stage. Autonomous agents use these files to match startup ideas/pitch campaigns with the appropriate targets.

## 🗂️ Target Categories

- **[Tier-1 Venture Capital Funds](file:///Users/serg/projects/pitch_marketing/investors/tier1_vc.md)**: Mainstream VC firms leading Seed, Series A, and Series B rounds.
- **[Angel Investors & Syndicates](file:///Users/serg/projects/pitch_marketing/investors/angel_investors.md)**: High-net-worth individuals, active founders, and early-stage syndicates.

---

## 🔍 How to Select Targets

Before launching an outreach campaign, the agent must align the target's investment thesis with the startup's core technology and market:

| Startup Sector | Primary Target File | Key Thesis Tags to Look For |
| :--- | :--- | :--- |
| **Deep Tech / Robotics** | `tier1_vc.md` | Autonomy, Robotics, Hardware, Physical AI |
| **AI / Machine Learning** | `tier1_vc.md`, `angel_investors.md` | Machine Learning, LLMs, Developer Tools, B2B SaaS |
| **Consumer / Web App** | `angel_investors.md` | B2C, Mobile, FinTech, Marketplaces |

---

## 📝 Directory Format Rule

Each entry in the target markdown files must adhere to the following schema to ensure agents can parse them programmatically:

```markdown
### **[Organization / Fund Name]**
- **Focus Sector**: [e.g., Deep Tech, SaaS, AI]
- **Target Partners**: 
  - [Partner Name 1] (`email1@firm.com`) - [Brief background/focus]
  - [Partner Name 2] (`email2@firm.com`) - [Brief background/focus]
- **Investment Thesis & Notes**: [Detailed thesis parameters]
- **Preferred Strategy**: [e.g., Warm Intro, Demo-first, Cold Outreach]
```
