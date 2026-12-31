---
name: morning-briefing
trigger_keywords: [Briefing, Morning, Daily Plan, Overview, Summary, what's coming up]
tools_required: [get_recent_episodes, search_memory, list_directory, search_procedures]
category: productivity
priority: 4
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from: [initial-setup]
---
# Morning Briefing

## When to use
Use this skill when the user wants an overview at the start of the day.

Typical requests include "What's on my schedule today?", "Morning briefing", "Summary",
"What happened yesterday?", and "Give me an overview".

## Prerequisites
None. All the information is available from memory.

## Workflow

1. **Review yesterday's activity** — Use `get_recent_episodes` with `count=2`
   to see what happened yesterday and get context from the day before.

2. **Find outstanding tasks** — Identify unfinished work in the episodes.
   Search for "open TODO pending next step" with `search_memory`.

3. **Check the workspace** — Use `list_directory` on `~/.jarvis/workspace/`
   to find current work files.

4. **Write the briefing** — Organize the summary around four points.
   - Work completed yesterday
   - Outstanding tasks
   - Suggestions for today
   - Reminders about appointments, due dates, and deadlines

## Output format

```
Good morning.

**Completed yesterday**
- [Summary of yesterday's activities]

**Outstanding tasks**
- [Tasks still pending]

**Today**
- [Suggestions in priority order]
```

## Common pitfalls
- On Mondays, use Friday as the reference day for the recap.
- If there are no recorded episodes, say so. Never invent activities.
- Keep the briefing short and easy to scan.

## Quality criteria
- The briefing is no more than 200 words long.
- Outstanding tasks are in priority order.
- The suggested actions are specific.
