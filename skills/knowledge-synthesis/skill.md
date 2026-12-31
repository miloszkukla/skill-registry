---
name: knowledge-synthesis
trigger_keywords: [Synthesis, combine, overview, big picture, what do we know, current knowledge, contradictions, timeline, knowledge gaps, fact check]
tools_required: [knowledge_synthesize, knowledge_contradictions, knowledge_timeline, knowledge_gaps, vault_save]
category: analysis
priority: 6
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from: [initial-setup]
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
| Overview, "What do we know?" | `knowledge_synthesize` | standard or deep |
| Fact check, "Is this still accurate?" | `knowledge_contradictions` | — |
| Timeline, "How has X evolved?" | `knowledge_timeline` | — |
| Knowledge gaps, "What's missing?" | `knowledge_gaps` | — |

### 2. Run the analysis

**Overview**
```
knowledge_synthesize(topic="...", depth="standard", save_to_vault=true)
```
- `depth="quick"` — Search only memory and the vault. Skip web research for a faster result.
- `depth="standard"` — Combine memory and the vault with three web results. This is the default.
- `depth="deep"` — Combine memory and the vault with five web results for a detailed analysis.

**Contradictions**
```
knowledge_contradictions(topic="...")
```
Compare stored knowledge with current information on the web.

**Timelines**
```
knowledge_timeline(topic="...")
```
Extract dates and trace chains of cause and effect.

**Knowledge gaps**
```
knowledge_gaps(topic="...")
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
If the synthesis reveals gaps and the user agrees, take these steps.
1. Use the search terms suggested by the gap analysis.
2. Run `search_and_read` or `web_search` for each gap.
3. Save the findings with `vault_save`.
4. Run the synthesis again to see the updated overview.

### 5. Save the results
Unless `save_to_vault=true` was already set, save the synthesis manually with `vault_save` in the `knowledge` folder.

## Common pitfalls
- **Outdated memory** — The synthesis flags outdated information in semantic memory. Clean up memory if necessary.
- **Overly broad topics** — Narrow the scope of general topics such as politics or economics.
- **No stored information** — For a new topic, use `knowledge_gaps` to identify the best starting points.
- **Rate limits** — With `depth="deep"`, the tool retrieves up to five web pages, which may trigger DuckDuckGo's rate limits.

## Quality criteria
- The analysis covers all available sources from memory, the vault, and the web.
- Confidence levels are clear.
- The analysis explicitly identifies contradictions.
- Recommendations are specific and actionable.
- The synthesis is saved in the vault for future reference.
