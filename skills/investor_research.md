# 🔍 Investor Research Protocol

This skill guides the agent on how to conduct research on target investors before drafting any pitch. A personalized, high-context email has a 10x higher response rate than a generic template blast.

---

## 📋 Research Process

When given a target investor (firm and contact name), the agent must execute the following research steps:

### 1. Sector & Stage Validation
- **Check**: Does the VC firm actively invest at the current funding stage (e.g., Pre-Seed, Seed, Series A)?
- **Check**: Does the specific partner focus on our sector? (Do not send hardware pitches to SaaS partners).

### 2. Digital Footprint Analysis
Search the web for the partner's recent activity:
- **Portfolios**: What active investments did they lead? (Look for companies in adjacent but non-competing sectors).
- **Writings & Podcasts**: Read their recent blog posts, Substack articles, or podcast interviews. Search for specific quotes or themes (e.g., "GPU-free AI," "physical substrates," "explainable models").
- **Social Media**: Review their last 10 tweets or LinkedIn posts to see what ideas, papers, or trends they are currently discussing.

### 3. Competitor Analysis (Conflict Check)
- Ensure the investor has not backed a **direct competitor**. If they have, flag this immediately to the founder and halt outreach to this target. If they have backed an *indirect* or *complementary* company, use it as context (e.g., *"We saw your investment in [Company] and believe our control substrate solves the underlying bottleneck..."*).

---

## 📝 Information Gathering Schema

The agent must summarize the research into the following structure before customizing the email draft:

```markdown
- **Target**: [Partner Name] @ [VC Firm]
- **Key Thesis Fit**: [Why they care about this area]
- **Recent Hook/Reference**: [A specific tweet, blog post, or portfolio company to reference]
- **Avoid Topics**: [Any conflicts or incompatible opinions they have expressed]
```
