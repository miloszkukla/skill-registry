---
name: daily-report
trigger_keywords: [End-of-Day Report, Daily Summary, today's summary, what did I do, Daily Recap, Daily Report, EOD, End of Day, Evening Briefing, what got done]
tools_required: [search_memory, get_recent_episodes, get_core_memory, calendar_upcoming, list_directory, create_chart, write_file]
category: productivity
priority: 6
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from: [initial-setup]
---
# Daily Report and Recap

## When to use
Use this skill when the user wants to review what they finished today,
what's still open, and what's coming up tomorrow.

Typical requests include "What did I do today?", "Daily report",
"Summarize my day", "EOD report", and "What's on my schedule tomorrow?"

## Prerequisites
None. This skill draws on memory, recent episodes, and the calendar.

## Workflow

### 1. Gather today's activities
Use `get_recent_episodes` to review the last 24 hours.
- Which tools were used?
- Which tasks did the user work on?
- Which files were created or changed?

### 2. Retrieve context from memory
Use `search_memory` to find relevant entries for today.
- New insights or decisions
- Saved notes
- People the user interacted with

### 3. Check outstanding tasks
Use `search_memory` to find open tasks and pending items.
Review today's episodes for work that was started but left unfinished.

### 4. Preview tomorrow
Use `calendar_upcoming` to retrieve tomorrow's appointments.
Identify any preparation needed.

### 5. Write the report
Reply directly in the chat using this format. Skip file export by default.

```
## Daily Report — {Date}

### Completed
- [Task 1] {Short description}
- [Task 2] ...

### Open or in Progress
- [Task] {Status} — Next step: {Action}

### Highlights
- {Most important insight or decision of the day}

### Tomorrow
- {Appointment 1} at {Time} — {Preparation needed?}
- {Top-priority task}
```

### 6. Save a copy (optional)
Only if the user explicitly requests a file, use `write_file` to save
`~/.jarvis/workspace/report-{date}.md`.

## Common pitfalls
- If there are no episodes, say "No activities recorded today." Never invent activities.
- If `calendar_upcoming` returns no results (e.g., the calendar is not set up),
  skip the preview of tomorrow.
- Limit the completed section to 7–10 items. Group related tasks if there are more.

## Quality criteria
- Completed work, open tasks, and tomorrow's plans appear in separate sections.
- Each open task has a specific next step.
- The preview of tomorrow includes preparation tips.
- The report takes no more than 30 seconds to read.
