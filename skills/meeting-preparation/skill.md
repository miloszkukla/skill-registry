---
name: meeting-preparation
description: Prepare an agenda, research the participants, and suggest questions for an upcoming meeting.
trigger_keywords:
- prepare for my meeting
- prepare for a meeting
- prepare for the meeting
- meeting preparation
- prepare the meeting
- prepare a meeting
- meeting brief
- meeting prep
- agenda
- prepare for my conversation
- before my appointment
- upcoming meeting
- help me prepare for a meeting
tools_required:
- search_memory
- web_search
- write_file
category: productivity
priority: 5
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from:
- initial-setup
---
# Meeting Preparation

## When to use
Use this skill when the user wants to prepare for a meeting or conversation.

Typical requests include "Prepare for my meeting with X", "Create an agenda
for tomorrow", "Help me prepare for my conversation with X", and "What do I
need to know before my appointment?"

## Prerequisites
- The person the user will meet or the topic of discussion
- Optional details include the date, location, and purpose of the meeting

## Workflow

1. **Retrieve context from memory** — Search for the person's name or the
   topic with `search_memory` to find out what is already known.

2. **Research the background** — If needed, use `web_search` to gather
   publicly available information about the person or topic.

3. **Create an agenda** — Organize the discussion into these sections.
   - Welcome and context
   - Main topics in priority order
   - Open questions
   - Next steps

4. **Write a meeting brief** — Use `write_file` to save a concise document
   at `~/.cognithor/workspace/meeting-{name}-{date}.md`.
   - Research summary
   - Agenda with time allocations
   - Three key questions for the discussion
   - Desired outcome

## Common pitfalls
- Protect privacy by researching only publicly available information.
- Keep the agenda to 3–5 main points at most.
- Always define a clear objective for the meeting.

## Quality criteria
- The meeting brief is concise.
- The agenda lists topics in priority order.
- There are at least three specific questions for the discussion.
- The objective and next steps are clear.
