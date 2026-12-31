---
name: workflow-recorder
trigger_keywords: [Workflow, Automation, Automate, Record a workflow, Create a process, Whenever, Every time, Repeatable, Routine, Create a template, Create a skill, New skill]
tools_required: [write_file, create_skill, search_memory, save_to_memory, list_skills, read_file]
category: automation
priority: 7
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from: [initial-setup]
---
# Workflow Recorder — “Show me once and I’ll do it every time”

## When to use
Use this skill when the user describes a recurring process or wants to automate
a workflow. Record the steps and turn them into a new Cognithor skill.

Typical requests include “Automate this,” “Turn this into a workflow,”
“Every time X happens, do Y,” “Create a skill that does this,”
“Here’s how I always do it…” and “Can you remember this and repeat it?”

## Prerequisites
- A description of the workflow, spoken or written as a list
- Optional trigger phrases for starting the workflow

## Workflow

### 1. Understand the process
Ask the user about the process. Choose one of three approaches.

**A. Description** — Let the user explain the workflow in their own words.
Ask follow-up questions until every step is clear.

- “What’s the first step?”
- “Which tools do you need?”
- “How do you know the workflow is complete?”
- “Are there any conditions or branches?”

**B. Example** — Have the user run through the workflow once with Cognithor.
Use `search_memory` to retrieve the tools and parameters from recent episodes.

**C. Template** — If the user supplies a step-by-step list, convert it directly
to the skill format.

### 2. Define each step
- **Action** — Which tool runs, and with which parameters?
- **Input** — Does the step need user input, a previous result, or a file?
- **Output** — Does it produce a file, text, or a notification?
- **Condition** — Does it always run, or only when a specific condition is met?

### 3. Map each step to an MCP tool
| Action | Tool |
|--------|------|
| Read an email | `email_read` |
| Create a file | `write_file` |
| Search the web | `web_search` or `search_and_read` |
| Set a reminder | `set_reminder` |
| Save to the vault | `vault_save` |
| Run a shell command | `exec_command` |
| Run code | `run_python` |

If no tool fits a step, tell the user and suggest an alternative.

### 4. Define trigger phrases
Ask the user, “What would you say to start this workflow?”
Collect at least five English keywords or phrases.

### 5. Generate the skill file
Use `create_skill` or `write_file` to create a Markdown file from this template.

```markdown
---
name: {slug}
trigger_keywords: [{keyword1}, {keyword2}, ...]
tools_required: [{tool1}, {tool2}, ...]
category: automation
priority: 5
---
# {Skill title}

## When to use
{Describe when the skill should run}

## Workflow
1. **{Step 1}** — Use `{tool_name}`
   {Describe exactly what to do}

2. **{Step 2}** — Use `{tool_name}`
   {Describe exactly what to do}

## Quality criteria
- {Describe how to tell whether the skill succeeded}
```

### 6. Test the skill
Ask the user, “Should I run the workflow once now to check that everything works?”

If the user agrees, run the new skill once and check the result.
If anything fails, correct the skill file and test again.

### 7. Confirm the result
Tell the user the skill’s name, its trigger phrases, and how to start it.
Explain that they can say “Edit skill {name}” to change it at any time or
“Disable skill {name}” to turn it off.

## Common pitfalls
- Limit a workflow to seven steps. Split longer workflows into smaller skills.
- Ask for concrete examples. If the user says “Automate this,” ask “What exactly should happen automatically?”
- Explain when a step cannot be automated.
- Use `list_skills` to check for conflicts with existing trigger phrases.
- Require confirmation for destructive operations or actions such as `rm`, `delete`, and `send`.

## Quality criteria
- The new skill exists in the registry.
- It has at least five meaningful trigger keywords or phrases.
- Each step maps to a specific tool.
- The skill has completed a successful test run.
- The user knows how to edit or disable the skill.
