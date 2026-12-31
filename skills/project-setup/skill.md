---
name: project-setup
description: Set up a project workspace with a README, folders, and a prioritized task list.
trigger_keywords:
- new project
- project setup
- project structure
- project folder
- set up a project
- set up my project
- create a project
- initialize project
- initialize a project
- folder structure
- start a project
- set up project
- project workspace
tools_required:
- write_file
- list_directory
- save_to_memory
category: development
priority: 5
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from:
- initial-setup
---
# Set Up a New Project

## When to use
Use this skill when the user wants to start a project and organize its files.
Typical requests include “Set up a new project,” “Create a folder structure for X,”
and “Initialize project X.”

## Prerequisites
- Project name
- A short description, deadline, and list of participants, if available

## Workflow

1. **Confirm the project name and goal.** Ask the user for any missing details.

2. **Create the project structure** in the workspace. Check for an existing project with
   `list_directory` before using `write_file` for each file. If the project already exists,
   ask how to proceed before changing any files.
   ```
   ~/.cognithor/workspace/projects/{project-name}/
   ├── README.md          (project goal, participants, status)
   ├── notes/README.md    (meeting notes, ideas)
   ├── research/README.md (background material)
   └── tasks.md           (prioritized to-do list)
   ```

3. **Fill in `README.md`** with the project name, goal, participants, and start date.

4. **Save the project to memory.** Use `save_to_memory` to create a project entity
   with the project name, status “active,” and start date.

5. **Add the first tasks.** Record any tasks the user has already mentioned in `tasks.md`.

## Common pitfalls
- Check whether a project with the same name already exists to avoid duplicates.
- Keep the README short so it stays easy to update.
- Always record the deadline if the user provides one.

## Quality criteria
- The directory structure is in place.
- `README.md` contains the basic project details.
- The project is saved in memory.
- The next step is clear.
