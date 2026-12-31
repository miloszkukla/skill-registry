---
name: contact-research
description: Research a person or company using public sources and prepare a contact profile.
trigger_keywords:
- contact research
- contact profile
- research a person
- company research
- research a company
- look up a contact
- background on
- meeting participant
- company profile
- person's background
- research a contact
- research this contact
- research the company
- research the person
- contact details
- contact's background
- contact at
- look up a company
- look up a person
- company background
- this contact
- my contact
tools_required:
- search_memory
- web_search
- add_entity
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
# Contact Research

## When to use
Use this skill when the user wants to gather information about a person or company.

**Typical requests**
- "Research the company [company name]."
- "Look up a contact named [name]."
- "Give me some background on [contact]."

## Prerequisites
- The person's or company's name
- Optional context, such as how the user knows the contact or the reason for the inquiry

## Workflow

1. **Check existing information.** Use `search_memory` to look up the contact by name.
   If you know the company name, look it up as well.

2. **Research public sources.** Use `web_search` with the name and the company or industry.
   Look for the industry, location, and publicly listed roles.

3. **Prepare a contact profile.** Include these details and use `add_entity` to save the profile in memory only if requested.
   - Name, company, and position
   - Contact method and date
   - Source, such as a referral, event, or website

4. **Write a brief summary.** Present the note in chat. If the user asks for a copy, use `write_file` to save it to `~/.cognithor/workspace/contact-{name}-{date}.md`.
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
- The contact profile is saved in memory only when requested.
- The summary is concise.
- The note includes at least three specific conversation starters.
- The next step is clear.
