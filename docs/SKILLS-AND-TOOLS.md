# Skills and tools

What each skill does, what's inside it, and which tools it works with. The tool lists come from the original system these skills are based on. You can swap any of them for your own.

## 1. Lead Radar

**Job:** find companies that need you now, check they fit, and score them.

**What it does**
- Collects signals such as new job posts, open roles and team growth
- Checks each company for size, revenue, location and segment
- Confirms the exact role, where it was posted and when
- Finds the decision maker and verifies the work email
- Removes duplicates and anyone who opted out
- Scores every lead out of 100 and sorts them into Hot, Warm or Watch

**What's inside**
- `SKILL.md`: modes, workflow, and the "Ready" checklist
- `scoring.md`: the 100-point score
- `compliance.md`: data and scraping rules
- `company-profile.md` and `setup-questions.md`: your business details

**Tools behind it**

| Tool | Used for | How Claude connects |
|---|---|---|
| Apollo | Company and contact search, job posts, email lookup | Connector |
| Clay | Second data source, enrichment | Connector |
| Upwork | Businesses posting work | Connector |
| JobSpy | Fresh posts from Indeed, LinkedIn, Glassdoor, ZipRecruiter and Google Jobs | Python script |
| Instantly | Second email check | Connector |
| Supabase | Master lead database | Connector |
| Google Sheets | Team view of the leads | Connector |

## 2. Copywriter

**Job:** write outreach that names the lead's real situation.

**What it does**
- Writes cold emails, follow-ups, SMS, voicemails and call scripts
- Builds a full pack for each lead, with a different angle in every touch
- Picks a framework and explains why
- Writes after-call emails from notes and transcripts
- Checks every claim against your approved facts
- Hands everything over for approval

**What's inside**
- `SKILL.md`: workflow, voice rules and the final check
- `frameworks.md`: seven outreach frameworks, a story map and follow-up rules
- `outreach-pack.md`: length and purpose of every email, SMS, voicemail and script
- `company-profile.md` and `setup-questions.md`: your business details

**Frameworks:** AIDA, PAS, BAB, Star-story-success, Value first, Problem-solution, Trigger event, plus a story map based on ideas from StoryBrand SB7.

**Tools behind it:** only Claude is needed. The original also reads a WordPress site through a connector, to check prices and claims against the live pages.

## 3. CRM Manager

**Job:** run each relationship after the copy is approved.

**What it does**
- Loads leads and copy into the CRM
- Starts the sequence and tracks replies, clicks and calls
- Updates scores and moves pipeline stages
- Creates call tasks with a brief and a script
- Reviews calls and sets the next step
- Stops everything when someone opts out

**What's inside**
- `SKILL.md`: modes, launch checks and approval rules
- `stages.md`: pipeline stages, what each event triggers, interest points
- `cadence.md`: an example 21-day plan and safe sending rules
- `company-profile.md` and `setup-questions.md`: your business details

**Tools behind it**

| Tool | Used for | How Claude connects |
|---|---|---|
| GoHighLevel | Contacts, pipeline, email, calls, tasks | Connector |
| Supabase | Lead records and status | Connector |
| Slack | Team alerts for replies and bookings | Connector |

The GoHighLevel workflows are built once in its own workflow builder. Claude then enrolls contacts and reads the results.

## 4. Outreach Analyst

**Job:** explain what worked, what didn't, and what to change.

**What it does**
- Builds the funnel from leads added to deals won
- Compares lists, emails, calls and callers
- Reviews call and voicemail transcripts against a scorecard
- Finds the biggest leak
- Gives each finding an action and an owner
- Publishes a dashboard

**What's inside**
- `SKILL.md`: workflow, ground rules and report format
- `metrics.md`: funnel definitions, formulas and where to look for leaks
- `call-review.md`: call outcomes, scorecard and flags
- `join_transcript.py`: turns transcript segments into a readable conversation
- `company-profile.md` and `setup-questions.md`: your business details

**Tools behind it:** GoHighLevel, Supabase and Slack for the data, Python for the numbers, and a Claude artifact for the dashboard.

## Free and paid tools

Checked in December 2026. Plans change, so confirm on each tool's website.

| Tool | Cost | Notes |
|---|---|---|
| JobSpy | Free | Open source. Job boards may limit heavy use, and some restrict scraping in their terms |
| Python | Free | Open source |
| Claude | Free plan available | Custom skills work on Free and paid plans. Paid plans allow more usage |
| Google Sheets | Free with a personal Google account | Paid through Google Workspace for business |
| Supabase | Free plan available | Free projects pause after a week of inactivity |
| Slack | Free plan available | Paid plans keep more history |
| WordPress | Free software | Hosting costs extra |
| Upwork | Free to join | Fees apply to work contracts |
| Apollo | Free plan available | Limited credits. Email and phone lookups use them up |
| Clay | Free plan available | Limited credits each month |
| Instantly | Paid | Free trial available |
| GoHighLevel | Paid | Free trial available. Calls, SMS and email can cost extra |

### Start for free

1. Use the Copywriter with Claude's free plan. It needs no other tool.
2. Find leads with JobSpy, or by hand from job boards.
3. Track them in Google Sheets.
4. Pay for data or a CRM once the messages are getting replies.

Connector availability depends on your Claude plan, your account with each tool, and your organization's settings.
