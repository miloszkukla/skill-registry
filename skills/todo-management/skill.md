---
name: todo-management
trigger_keywords: [To-Do, Tasks, ToDo, List, Task List, organize, Planning]
tools_required: [search_memory, write_file]
category: productivity
priority: 5
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from: [initial-setup]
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
1. **Load the current list** — Use `search_memory` or `read_file` to look for
   existing task lists in episodic memory or workspace files.
2. **Ask about new tasks** — Ask the user for new tasks, deadlines, and priorities.
3. **Update the list** — Add new tasks, revise existing ones, and sort by priority.
4. **Summarize the tasks** — Group the to-do list into categories such as
   "Today", "This Week", and "Later".
5. **Save the list** — Use `write_file` to save the list as `todo-{date}.md`
   in the workspace.

## Common pitfalls
- Flag and prioritize overdue tasks.
- Clarify what different priority labels such as "high" and "urgent" mean.

## Quality criteria
- The list includes every task with its priority and deadline.
- The user can easily distinguish short-term and long-term tasks.
- The file is saved in the workspace.
