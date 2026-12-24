# AI Outreach Agents

Four Claude skills that work as a relay. One finds leads, one writes the outreach, one runs the CRM, one reports on results. A person approves the steps that matter.

Created by **Rumsha Fatima**, Director Marketing at RepStack. This is an educational edition: generic, with no company data, credentials or customer records.

> **Customize this before you use it.** These skills know nothing about your business. Run the setup prompt below first, or the copy will be generic and wrong for you.

## Watch the demo

https://github.com/user-attachments/assets/19c32fc8-88cf-45e1-be3e-800a4f3bce59

A 2-minute walkthrough. It uses sample data and shows the original system. The dashboard is not part of this repo. The CRM workflows are [drawn out here](docs/GHL-WORKFLOWS.md).

## The relay

```mermaid
flowchart LR
  A[Lead Radar<br/>finds and scores] --> B[Copywriter<br/>writes the pack]
  B --> C{Human approval}
  C -->|approved| D[CRM Manager<br/>loads and follows up]
  C -->|edit| B
  D --> E[Outreach Analyst<br/>measures and explains]
  E -->|what to change| A
  E -->|what to rewrite| B
```

| Skill | Job | Never does |
|---|---|---|
| [lead-radar](skills/lead-radar/SKILL.md) | Finds companies with a live hiring or buying signal, checks fit, scores them | Contact anyone |
| [copywriter](skills/copywriter/SKILL.md) | Writes emails, SMS, voicemail and call scripts for each lead | Send anything |
| [crm-manager](skills/crm-manager/SKILL.md) | Loads leads, tracks engagement, moves stages, creates call tasks | Write copy |
| [outreach-analyst](skills/outreach-analyst/SKILL.md) | Builds the funnel report and names what to fix | Change the CRM |

**[See what every skill includes, the connectors behind it, and which tools are free or paid](docs/SKILLS-AND-TOOLS.md)**

## The GoHighLevel workflows

**Watch the CRM setup (6 minutes)**

https://github.com/user-attachments/assets/492df408-40f9-4992-8d9a-90a946476e38

The pipeline, the contact record, the call scripts, call outcomes and Slack alerts. Contact details are covered.

14 workflows run the follow-up. [See every diagram](docs/GHL-WORKFLOWS.md). Two of the most useful:

**Reply handler**

![Reply handler workflow](workflows/w03-reply.png)

**Call outcome router**

![Call outcome router workflow](workflows/w04-call-outcome.png)

## Ideas worth borrowing

1. **One job per agent.** Narrow agents are easier to check and fix.
2. **A ledger.** Every agent ends with a handoff row: task, output, status, next owner.
3. **Approval gates.** Spending, sending and deleting wait for a person.
4. **Real signals only.** No confirmed signal, no outreach.
5. **Facts from one file.** Copy uses only claims listed in the company profile.

## Set it up for your business

1. Download this repo and zip one folder from `skills/`, starting with `copywriter`.
2. Upload the zip to Claude as a skill.
3. Paste this prompt:

```
Set up the copywriter skill for my business.

Interview me using references/setup-questions.md, up to three questions
at a time. Don't write any copy yet, and don't guess. Mark anything I
don't know as unknown.

When you're done, show me my completed company-profile.md so I can
correct it and save it into the skill. Then write one sample email to a
made-up lead, so I can check that it sounds like us.
```

4. Save the completed profile into the skill folder and upload it again.
5. Use the same profile in the other three skills.
6. Connect your own CRM and data tools, then test with made-up leads.

Keep your completed profile, lead data and keys out of public repositories.

## Good to know

- Scores, timings and targets are starting points. Tune them on your own results.
- The compliance notes are a checklist, not legal advice.
- StoryBrand and the SB7 Framework belong to StoryBrand and Donald Miller. This project is not affiliated with or endorsed by them, or by any CRM or data vendor.

## Use it, and give credit

You're free to use, change and share these skills under the [MIT License](LICENSE). Keep the license notice with any copy.

If you share or build on them, please credit:

> Based on [AI Outreach Agents](https://github.com/RumshaFatima/ai-outreach-agents) by Rumsha Fatima, Director Marketing at RepStack

The demo video and the RepStack name are not covered by the license.
