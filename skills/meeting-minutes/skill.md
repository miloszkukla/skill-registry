---
name: meeting-minutes
description: Turn recordings or notes into meeting minutes, decisions, action items, and optional follow-up drafts.
trigger_keywords:
- meeting minutes
- the minutes
- meeting notes
- meeting recap
- transcript
- transcribe
- action items
- meeting follow-up
- what was discussed
- what did we discuss
- summarize the meeting
- summarize my meeting
- follow up on a meeting
- draft follow-ups
- meeting summary
- draft the follow-up emails
- take notes
- transcribe the meeting
- meeting transcript
- extract decisions
tools_required:
- media_transcribe_audio
- media_extract_text
- write_file
- search_memory
- vault_save
category: productivity
priority: 6
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from:
- initial-setup
---
# Meeting Minutes and Follow-Up

## When to use
Use this skill when the user wants to follow up on a meeting, write minutes,
extract action items, or transcribe a recording.

Typical requests include "Write up the minutes", "What did we discuss?",
"Transcribe the meeting", "Give me a meeting summary", "What are the action items?",
and "Draft the follow-up emails".

## Prerequisites
- An audio file (MP3, WAV, or M4A), written notes, or a spoken summary
- Optional details include the attendee list, meeting title, and date

## Workflow

### 1. Process the input
- **Audio** — Transcribe the recording with `media_transcribe_audio`.
  Check the transcript and tell the user if the quality is poor.
- **Document** — Extract the text with `media_extract_text`.
- **Spoken summary** — Use the user's own words as the source.

### 2. Add context
Use `search_memory` to look up past meetings, projects, or people mentioned in
the transcript. Include relevant context in the summary.

### 3. Write the minutes
Present the minutes in chat using the format below. If the user asks for a
local copy, use `write_file` to create `~/.cognithor/workspace/minutes-{title}-{date}.md`.

```
# Meeting Minutes — {Title}
Date: {Date} | Attendees: {List}

## Summary (3–5 sentences)
[Key points from the meeting]

## Decisions
- [D1] {Decision} — Owner: {Name}
- [D2] ...

## Action Items
| # | Task | Owner | Deadline | Priority |
|---|------|-------|----------|----------|
| 1 | ...  | ...   | ...      | High     |

## Open Questions
- [Q1] {Question} — To be answered by {Name}

## Next Meeting
Proposed timing: {Date or time frame} | Topics: {List}
```

### 4. Save the minutes in the vault (optional)
Only if the user requests archiving, use `vault_save` in the `meetings` folder.
Tag them with the attendees' names, project name, and date.

### 5. Draft follow-up emails (optional)
If requested, draft a short follow-up email in chat for each action item owner.
Use "Action item from the {Title} meeting" as the subject and include the task,
deadline, and context. Leave the drafts for the user to review. Never send them.

## Common pitfalls
- Poor audio can lead to transcription errors. Always give the user a chance
  to correct the transcript.
- Protect confidentiality by processing meeting content locally only.
- Limit the list to 7–10 action items per meeting. Prioritize if there are more.
- If no deadlines were specified, suggest realistic ones (e.g., "next week").

## Quality criteria
- Every decision has an owner.
- Each action item has a deadline and a priority.
- The summary is no more than five sentences long.
- Open questions are explicit.
- The minutes include a proposal for the next meeting.
