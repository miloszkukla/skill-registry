---
name: reddit-lead-hunter
trigger_keywords: [Reddit, Lead Hunter, Reddit Scan, Social Listening, Lead Generation, Reddit Monitoring, Intent Score, Purchase Intent, Reddit Leads, Community Monitoring]
tools_required: [web_search, search_and_read, write_file, run_python, send_message]
category: marketing
priority: 7
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from: [initial-setup]
agent: researcher
---

# Reddit Lead Hunter

## When to use
Use this skill when the user wants to find potential customers or relevant discussions on Reddit. It supports social listening, lead generation, and community monitoring.

## Workflow
1. Scan the configured subreddits for new posts.
2. Filter out spam, competitors, and low-quality posts.
3. Score each post for buying intent on a scale of 0 to 100.
4. Draft replies tailored to each post in the configured tone.
5. Prevent duplicates with the built-in `SeenPostStore`.
6. Run continuously in daemon mode if needed.

## Prerequisites
- Install the Python dependencies with `pip install -r requirements.txt`.
- The skill reads Reddit's public JSON feed, so no Reddit API key is required.

## Usage

### Run a single scan
```
Scan r/LocalLLaMA, r/SaaS, and r/Python for potential Cognithor customers.
```

### Run as a daemon with a configuration file
```bash
python reddit_lead_hunter_runner.py --config config.example.json
```

### Send Slack notifications
```bash
python reddit_lead_hunter_runner.py --once --slack-webhook "https://hooks.slack.com/..."
```

## Configuration (`config.example.json`)
- `product_name` — Your product's name
- `product_description` — One-sentence product description for the scoring prompts
- `reply_tone` — Desired tone for replies, such as "helpful, technically credible"
- `subreddits` — List of subreddits to monitor
- `min_intent_score` — Minimum score for a post to qualify as a lead (0–100, recommended value 65)
- `scan_interval_seconds` — Time between scans in seconds (default 1,800 seconds or 30 minutes)
- `llm_provider` — `ollama`, `openai`, or `anthropic`
- `llm_model` — Model name, such as `qwen2.5:27b`

## Included files
- `reddit_lead_hunter.py` — Core skill for scanning, scoring, drafting, and exporting
- `reddit_lead_hunter_runner.py` — Command-line runner with daemon mode and Slack webhook support
- `config.example.json` — Sample configuration
- `requirements.txt` — Python dependencies
- `test_reddit_lead_hunter.py` — 54 tests with mocked external services and no API key requirement

## Advantages of Cognithor over Huntopic
- Support for 16 LLM providers compared with Huntopic's one
- Five-tier memory that prevents duplicates across scans
- 17 notification channels, including Slack, Telegram, and Discord
- GDPR-compliant local operation using Ollama
- An audit trail through Hashline Guard
