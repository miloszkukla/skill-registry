---
name: todo-management
description: Read and update a task list, organize priorities, and track deadlines.
trigger_keywords:
- to-do
- todo list
- to do list
- tasks
- task list
- new task
- organize my tasks
- what's left to do
- prioritize my tasks
tools_required:
- search_memory
- read_file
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
# Task and To-Do Management

## When to use
Use this skill when the user wants to organize or prioritize tasks or
create a new to-do list.

Typical requests include "Organize my task list", "Add a new task", and
"What's left to do?"

## Prerequisites
- An existing task list, if available (e.g., a Markdown file in the workspace)
- Criteria for prioritizing tasks, such as importance or deadline

## Workflow
1. **Load the current list** — Use `search_memory` to find relevant tasks.
   Read the user's task file with `read_file` before making changes.
   For a new list, check the intended workspace path, `todo-{date}.md`, with
   `read_file` first. Start fresh only if the file is absent. If the file exists
   but cannot be read in full, report the problem and leave it untouched.
2. **Ask about new tasks** — Ask the user for new tasks, deadlines, and priorities.
3. **Update the list** — Add new tasks, revise existing ones, and sort by priority.
4. **Group the tasks** — Organize the to-do list into categories such as
   "Today", "This Week", and "Later".
5. **Save the list if requested** — Use `write_file` to write the merged list
   to the checked path. Preserve existing tasks and notes unless the user
   requests changes to them. For a preview, show the list in chat only.

## Common pitfalls
- Flag and prioritize overdue tasks.
- Clarify what different priority labels such as "high" and "urgent" mean.

## Quality criteria
- The list includes every task with its priority and deadline.
- The user can easily distinguish short-term and long-term tasks.
- Any requested file update includes all retained tasks and notes.
