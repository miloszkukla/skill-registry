---
name: web-research
description: Research a topic on the web and save a concise summary with sources and links.
trigger_keywords:
- research a topic
- research topic
- web research
- find information about
- look up information
- search the web
- web search
- internet research
- research online
- write a summary of
- online sources
- research on
- find sources
- research about
- information online
tools_required:
- web_search
- write_file
category: research
priority: 5
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from:
- initial-setup
---
# Web Research and Summary

## When to use
Use this skill when the user wants a quick investigation of a topic and a structured summary.

**Typical requests**
- "Research topic X."
- "Write a summary of [topic]."
- "Find information about …"
- "Search the web for …"

## Prerequisites
- A clear question or topic
- Optionally, the number of sources the user wants

## Workflow
1. **Clarify the question.** If the topic is unclear, ask the user for details. Interpret trigger words in context.
2. **Search the web.** Use `web_search` with the user's question and select the top three to five relevant results.
3. **Read the sources.** Extract the key findings from each page. Skip ads and irrelevant content.
4. **Write the summary.** Organize the main points, include quotations, and add links where appropriate.
5. **Save the file.** Use `write_file` to save the summary as a Markdown file in the workspace, for example `research-{topic}-{date}.md`.

## Common pitfalls
- **Outdated information** — Check each source's publication date.
- **Confirmation bias** — Evaluate the results critically and never invent facts.
- **Access rights** — Use only publicly accessible sources.

## Quality criteria
- The summary has an introduction, main points, and a conclusion.
- It draws on at least two distinct sources.
- The file is saved in the workspace.
