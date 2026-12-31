---
name: reddit-lead-hunter
description: Find potential customers on Reddit, score buying intent, and draft replies for review.
trigger_keywords:
- Reddit leads
- Reddit lead hunter
- scan Reddit
- Reddit scan
- monitor Reddit
- Reddit monitoring
- Reddit for leads
- subreddits
- social listening
- Reddit posts
- Reddit discussions
- scan r/
- reddit lead
- social leads
tools_required:
- social_scan
- social_leads
category: marketing
priority: 7
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from:
- initial-setup
agent: researcher
---

# Reddit Lead Hunter

## When to use
Use this skill to find Reddit discussions where people are looking for a product or service. Show the user the relevant posts and draft replies for review.

## In Cognithor

1. Ask which product and subreddits to monitor. Strip a single leading `r/` from each name if present.
2. With social listening enabled, run a single scan. For example, to find potential Cognithor customers, call
   `social_scan(platform="reddit", product="Cognithor", subreddits="LocalLLaMA,SaaS,Python", min_score=65)`.
3. Report the scan counts. If the service returns an error, explain it and stop.
4. Use `social_leads(platform="reddit", min_score=65)` to list matching leads. The results can include earlier scans. Include the score and link, and distinguish saved leads from newly reported ones.
5. Check relevance and exclude duplicates, spam, and irrelevant promotions. Draft a short, helpful reply in the user's preferred tone based on the information available. Leave the draft in chat for review. Never post it automatically.

## Standalone Python runner

The community installer downloads only `skill.md` and `manifest.json`. The two Cognithor tools above work independently of the Python runner. For continuous scans, exports, or Slack notifications, get the full `skills/reddit-lead-hunter/` folder from the same revision of the [registry repository](https://github.com/miloszkukla/skill-registry) or its ZIP archive.

Open a terminal in that folder with Python 3.10 or later and an active virtual environment. Install the dependencies, copy `config.example.json` to `config.json`, and update the settings for your product and model before scanning.

```bash
python -m pip install -r requirements.txt
python reddit_lead_hunter_runner.py --help
```

The runner reads Reddit's public JSON feed without a Reddit API key. It sends post text to the configured model for scoring and drafting. Use a local model for local processing. Keep credentials and webhook URLs private.

### Single scan
```bash
python reddit_lead_hunter_runner.py --config config.json --once --export leads.json
```

Each completed scan replaces the export with a JSON array, including `[]` when no leads qualify. Choose a dedicated output file.

If the model fails to score a post or draft a reply, the runner counts it as deferred. A later scan can retry it if it is still in the feed.

### Continuous monitoring
```bash
python reddit_lead_hunter_runner.py --config config.json --export leads.jsonl
```

Without `--once`, the runner appends one JSON object per lead to a JSON Lines file. Stop with Ctrl+C. Keep the two export formats in separate files. The runner stores seen post IDs in `.cognithor_reddit_seen.json`. Use a separate `--seen-db` path for each product.

### Optional Slack notifications
Only if the user requests delivery to a specific Slack channel, configure its webhook and pass it with `--slack-webhook "$SLACK_WEBHOOK_URL"`. The notification includes the post title, author, URL, score, reasoning, and suggested reply.

### Configuration
- `product_name` and `product_description` identify the product and explain its use in one sentence.
- `reply_tone` sets the style of draft replies.
- `subreddits` lists the communities to monitor.
- `posts_per_subreddit` sets the maximum posts per scan for each community (10–500, default 100).
- `min_intent_score` sets the minimum score for a lead (0–100, default 60, example 65).
- `scan_interval_seconds` controls the delay between scans (default 1,800 seconds).
- `llm_provider`, `llm_model`, `llm_base_url`, and `llm_api_key` configure Ollama, an OpenAI-compatible provider, or Anthropic. The sample uses a local Ollama model.

Run `python -m unittest discover` in this directory to test the runner and skill with mocked external services.
