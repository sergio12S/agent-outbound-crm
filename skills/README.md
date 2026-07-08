# 🧠 Agent Skills Matrix

This directory contains execution guidelines ("skills") for autonomous agents. These markdown files act as soft-programming constraints and system instructions that the agent must read and adhere to when conducting research, drafting emails, and managing follow-ups.

## 📁 Available Skills

- **[Investor Research Protocol](file:///Users/serg/projects/pitch_marketing/skills/investor_research.md)**: Rules for gathering intelligence on VC firms and individual partners to ensure maximum alignment and personalized angles.
- **[Email Customization & Personalization](file:///Users/serg/projects/pitch_marketing/skills/email_customization.md)**: Instructions for compiling pitch drafts, blending templates with research, and establishing credibility instantly.
- **[Follow-Up Protocol](file:///Users/serg/projects/pitch_marketing/skills/follow_up_protocol.md)**: Rules governing the cadence, tone, and triggers for follow-up emails, avoiding spam while maintaining momentum.

---

## 🤖 How Agents Load Skills

Before initiating any task, the agent should read the respective skill file to inject context-aware constraints into its prompt.

Example instruction for the agent:
> *"Read [investor_research.md](file:///Users/serg/projects/pitch_marketing/skills/investor_research.md) and [email_customization.md](file:///Users/serg/projects/pitch_marketing/skills/email_customization.md) before drafting the pitch for Lux Capital. Ensure all constraints and tone guidelines are met."*
