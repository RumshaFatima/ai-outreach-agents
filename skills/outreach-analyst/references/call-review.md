# Call review

Judge only from the transcript and call details.

**Outcome, pick one:** interested, not now, not interested, gatekeeper, voicemail left, voicemail without a message, mailbox full, wrong number, not in service, no answer, no transcript.

**Score 1 to 5 when someone spoke or a message was left:**

| Skill | A strong call |
|---|---|
| Opener | Gives a name, asks permission, mentions the signal |
| Relevance | Links the offer to their need |
| Ask | Offers a clear next step |
| Objections | Answers briefly and honestly |
| Voicemail | Under 30 seconds, one reason to call back |

**Flag for a manager:** promises that are not approved, no ask, talking over the prospect, misleading statements.

```json
{"call_id": "example-001", "outcome": "not_now",
 "scores": {"opener": 4, "relevance": 3, "ask": 4, "objections": 3, "voicemail": null},
 "objection": "timing", "flags": [], "next_step": "Call back in March",
 "summary": "Open to it after a product launch."}
```
