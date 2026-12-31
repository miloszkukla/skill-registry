---
name: email-triage
description: Sort a local mailbox by priority and produce a report of important messages and next steps.
trigger_keywords:
- email triage
- e-mail triage
- sort my email
- sort emails
- triage my email
- mailbox
- inbox
- incoming mail
- prioritize email
- prioritize my email
- summarize my email
- categorize email
tools_required:
- read_file
- list_directory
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
# Email Triage

## When to use
Use this skill when the user wants to quickly sort or prioritize messages
in a local mailbox.

Typical requests include "Sort my emails", "Triage my email", and
"Clean up my inbox".

## Prerequisites
- A local file or directory containing email messages (e.g., mbox or EML)
- Categories such as Important, Normal, and Spam. Use the defaults if the
  user hasn't specified any.

## Workflow
1. **Get the path** — If the location is unknown, ask the user where their
   email is stored.
2. **Read the messages** — Use `read_file` to read the email. For directories,
   use `list_directory` to find message files, including those in subdirectories.
3. **Categorize each message** — Check the sender, subject, and keywords.
   For example, mark messages from known senders or those with urgent
   wording as "Important" and messages from unwanted senders as "Spam".
4. **Summarize the results** — Count the messages in each category and list
   the most important subject lines.
5. **Save the report** — Use `write_file` to save the report at
   `~/.cognithor/workspace/email-triage-{date}.md`.

## Common pitfalls
- Keep confidential content out of logs.
- Handle parsing errors caused by differences in email formats.
- Agree on the categories with the user in advance.

## Quality criteria
- All messages are accounted for and correctly categorized.
- The report includes the categories, the most important messages, and next steps.
- The file is saved in the workspace.
