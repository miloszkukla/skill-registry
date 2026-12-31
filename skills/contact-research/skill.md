---
name: contact-research
trigger_keywords: [Contact, research, person, company, background, meeting participant, look up]
tools_required: [search_memory, web_search, add_entity, save_to_memory, write_file]
category: research
priority: 5
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from: [initial-setup]
---
# Contact Research

## When to use
Use this skill when the user wants to gather information about a person or company.

**Typical requests**
- "Research [person or company]."
- "What do we know about [name]?"
- "Give me some background on [contact]."

## Prerequisites
- The person's or company's name
- Optional context, such as how the user knows the contact or the reason for the inquiry

## Workflow

1. **Check existing information.** Use `search_memory` to look up the contact by name.
   If you know the company name, search for it as well.

2. **Research public sources.** Use `web_search` to search for the name together with the company or industry.
   Look for the industry, location, and publicly listed roles.

3. **Create a contact profile.** Use `add_entity` to save a structured profile in memory.
   - Name, company, and position
   - Contact method and date
   - Source, such as a referral, event, or website

4. **Write a brief summary.** Use `write_file` to save a note to `~/.jarvis/workspace/contact-{name}-{date}.md`.
   Include the following details.
   - A summary of the research
   - Relevant background information
   - Three questions to start a conversation
   - The next step

## Common pitfalls
- Protect privacy by researching only publicly available information.
- Avoid assumptions and clearly identify what the research revealed.
- Always document the source.

## Quality criteria
- The contact is saved in memory.
- The summary is concise.
- The note includes at least three specific conversation starters.
- The next step is clear.
