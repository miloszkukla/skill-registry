---
name: knowledge-synthesis
description: Compare stored knowledge with current sources, identify contradictions, and trace changes over time.
trigger_keywords:
- knowledge synthesis
- synthesize
- big picture
- what do we know
- current knowledge
- contradictions
- timeline
- knowledge gaps
- fact check
- fact-check
- still accurate
- everything we know
- still missing about
- give me an overview
- has the topic evolved
- what's missing
- knowledge overview
tools_required:
- knowledge_synthesize
- knowledge_contradictions
- knowledge_timeline
- knowledge_gaps
- vault_save
category: analysis
priority: 6
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from:
- initial-setup
---
# Knowledge Synthesis and Analysis

## When to use
Use this skill when the user wants a comprehensive understanding of a topic. What do we know? What has changed? What information is missing? Which findings contradict each other?

**Typical requests**
- "What do we know about X?"
- "Give me an overview of Y."
- "Is the information we saved about Z still accurate?"
- "Create a timeline for …"
- "What are we still missing about …?"
- "Bring together everything we know about X."

## Prerequisites
- A clear topic or question
- Optional depth of analysis (quick, standard, or deep)
- Optional output language (English or German)

## Workflow

### 1. Identify the type of analysis
Choose the tool that matches the user's request.

| Request | Tool | Mode |
|---------|------|------|
| Overview, "What do we know?" | `knowledge_synthesize` | quick, standard, or deep |
| Fact check, "Is this still accurate?" | `knowledge_contradictions` | — |
| Timeline, "How has the topic evolved?" | `knowledge_timeline` | — |
| Knowledge gaps, "What's missing?" | `knowledge_gaps` | — |

### 2. Run the analysis
Use `language="en"` for English unless the user requests German.

**Overview**
```
knowledge_synthesize(topic="...", depth="standard", language="en", save_to_vault=false)
```
- `depth="quick"` — Consult only memory and the vault. Skip web research for a faster result.
- `depth="standard"` — Combine memory and the vault with three web results. This is the default.
- `depth="deep"` — Combine memory and the vault with five web results for a detailed analysis.

**Contradictions**
```
knowledge_contradictions(topic="...", language="en")
```
Compare stored knowledge with current information on the web.

**Timelines**
```
knowledge_timeline(topic="...", language="en")
```
Extract dates and trace chains of cause and effect.

**Knowledge gaps**
```
knowledge_gaps(topic="...", language="en")
```
Examine only stored knowledge to identify missing information.

### 3. Evaluate the results
Review the following parts of the synthesis.
- **Key findings** with star ratings for confidence (★★★ means high confidence)
- **Source comparison** showing where sources agree and disagree
- **Contradictions** between stored and current information
- **Changes over time**, including causal relationships and trends
- **Knowledge gaps** with research suggestions in priority order
- **Conclusion** with a specific next step

### 4. Fill gaps (optional)
If the user requests further research, use the terms suggested by the gap analysis
as the topic for each follow-up. Run `knowledge_synthesize` with `include_web=true`
and standard or deep analysis for each gap. Incorporate the findings into the
overview and flag any remaining gaps.

### 5. Save the results (optional)
Only if the user asks to keep the results, use `vault_save` to save the final
analysis in the `knowledge` folder.

## Common pitfalls
- **Outdated memory** — Flag outdated information and identify which entries need updating.
- **Overly broad topics** — Narrow the scope of general topics such as politics or economics.
- **No stored information** — For a new topic, use `knowledge_gaps` to identify the best starting points.
- **Rate limits** — With `depth="deep"`, the tool retrieves up to five web pages, which may trigger DuckDuckGo's rate limits.

## Quality criteria
- The analysis covers the sources available at the requested depth.
- Confidence levels are clear.
- The analysis explicitly identifies contradictions.
- Recommendations are specific and actionable.
- The synthesis is archived only when requested.
