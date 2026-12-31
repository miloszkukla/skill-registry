"""
Cognithor Skill: Reddit Lead Hunter
====================================
Scans Reddit around the clock for posts that show interest in a product or service.
Scores buying intent from 0 to 100, filters out duplicates using SeenPostStore,
drafts replies with an LLM, and sends leads to any Cognithor channel.

Dependencies:
    pip install "pydantic>=2.0" "httpx>=0.27"

Uses Reddit's public JSON feed. No Reddit API key is required.

Author: Cognithor / Alexander Söllner
License: Apache 2.0
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import time
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Any, Callable

import httpx
from pydantic import BaseModel, Field, field_validator

logger = logging.getLogger("cognithor.skills.reddit_lead_hunter")


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

class LeadHunterConfig(BaseModel):
    """All settings for a Reddit Lead Hunter run."""

    # Product and target audience
    product_name: str = Field(..., description="Your product name, e.g. 'Cognithor'")
    product_description: str = Field(
        ...,
        description="One-sentence product description for the scoring prompts",
    )
    reply_tone: str = Field(
        default="helpful, direct, no sales pitch",
        description="Tone to use for draft replies",
    )

    # Reddit targeting
    subreddits: list[str] = Field(
        default_factory=lambda: ["LocalLLaMA", "SaaS", "MachineLearning"],
        description="List of subreddits, with or without the 'r/' prefix",
    )
    posts_per_subreddit: int = Field(default=100, ge=10, le=500)
    min_intent_score: int = Field(
        default=60,
        ge=0,
        le=100,
        description="Discard posts that score below this threshold",
    )
    scan_interval_seconds: int = Field(
        default=1800,
        ge=60,
        description="Time between scans in seconds (default: 30 minutes)",
    )

    # LLM connection (through Cognithor or directly over HTTP)
    llm_provider: str = Field(default="ollama", description="LLM provider, e.g. 'ollama', 'openai', 'anthropic'")
    llm_model: str = Field(default="qwen2.5:27b", description="Model name")
    llm_base_url: str = Field(default="http://localhost:11434", description="API endpoint")
    llm_api_key: str = Field(default="", description="API key (leave blank for local models)")
    llm_timeout_seconds: int = Field(default=60)

    # User agent for Reddit's public JSON feed (no API key required)
    reddit_user_agent: str = Field(
        default="cognithor:reddit_lead_hunter:v1.0 (by u/cognithor-bot)"
    )

    @field_validator("subreddits")
    @classmethod
    def strip_r_prefix(cls, v: list[str]) -> list[str]:
        return [s.strip().removeprefix("r/").strip() for s in v]

    @classmethod
    def from_env(cls, **overrides: Any) -> "LeadHunterConfig":
        """Build a configuration with optional overrides."""
        return cls(**overrides)

    @classmethod
    def from_json(cls, path: str) -> "LeadHunterConfig":
        with open(path, encoding="utf-8") as f:
            return cls(**json.load(f))


# ---------------------------------------------------------------------------
# Data models
# ---------------------------------------------------------------------------

@dataclass
class RedditLead:
    """A Reddit post scored as a potential lead."""

    post_id: str
    subreddit: str
    title: str
    body: str
    url: str
    author: str
    created_utc: float
    upvotes: int
    num_comments: int
    intent_score: int                    # 0–100
    score_reasoning: str                 # The LLM's explanation of the score
    reply_draft: str                     # Suggested reply
    detected_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )

    # Cognithor audit fields
    content_hash: str = field(default="")

    def __post_init__(self) -> None:
        if not self.content_hash:
            raw = f"{self.post_id}:{self.title}:{self.body}"
            self.content_hash = hashlib.sha256(raw.encode()).hexdigest()[:16]

    def to_dict(self) -> dict:
        return asdict(self)

    def to_notification_text(self) -> str:
        """Format the lead for Slack, email, or Telegram."""
        stars = "★" * (self.intent_score // 20) + "☆" * (5 - self.intent_score // 20)
        return (
            f"🎯 **Reddit lead found** [{stars} {self.intent_score}/100]\n"
            f"📌 **r/{self.subreddit}** — {self.title}\n"
            f"🔗 {self.url}\n"
            f"👤 u/{self.author} · ⬆️ {self.upvotes} · 💬 {self.num_comments}\n\n"
            f"**Reasoning:** {self.score_reasoning}\n\n"
            f"**Suggested reply:**\n{self.reply_draft}\n"
            f"{'─' * 60}"
        )


@dataclass
class ScanResult:
    """Results of a single scan."""

    started_at: str
    finished_at: str
    subreddits_scanned: list[str]
    posts_checked: int
    posts_skipped_duplicate: int
    posts_skipped_low_score: int
    leads_found: list[RedditLead]
    posts_deferred: int = 0

    @property
    def lead_count(self) -> int:
        return len(self.leads_found)

    def summary(self) -> str:
        return (
            f"Scan complete: {self.posts_checked} posts checked, "
            f"{self.posts_skipped_duplicate} duplicates, "
            f"{self.posts_skipped_low_score} below the score threshold, "
            f"{self.posts_deferred} deferred, "
            f"{self.lead_count} leads found."
        )


# ---------------------------------------------------------------------------
# Seen post store (fallback when KnowledgeVault is unavailable)
# ---------------------------------------------------------------------------

class SeenPostStore:
    """
    Track previously seen post IDs in memory and on disk.
    In Cognithor, use KnowledgeVault.mark_seen() and .already_seen() instead.
    """

    def __init__(self, persistence_path: str = ".cognithor_reddit_seen.json"):
        self._path = persistence_path
        self._seen: set[str] = set()
        self._load()

    def _load(self) -> None:
        if os.path.exists(self._path):
            try:
                with open(self._path, encoding="utf-8") as f:
                    self._seen = set(json.load(f))
            except (json.JSONDecodeError, OSError):
                self._seen = set()

    def _save(self) -> None:
        try:
            with open(self._path, "w", encoding="utf-8") as f:
                json.dump(list(self._seen), f)
        except OSError as e:
            logger.warning("SeenPostStore: Failed to save post IDs: %s", e)

    def already_seen(self, post_id: str) -> bool:
        return post_id in self._seen

    def mark_seen(self, post_id: str) -> None:
        self._seen.add(post_id)
        self._save()

    def count(self) -> int:
        return len(self._seen)

    def clear(self) -> None:
        """Clear the store for testing."""
        self._seen.clear()
        if os.path.exists(self._path):
            os.remove(self._path)


# ---------------------------------------------------------------------------
# Provider-independent LLM client
# ---------------------------------------------------------------------------

class LLMClient:
    """
    Lightweight HTTP client for LLM requests.
    Supports Ollama, OpenAI-compatible APIs, and Anthropic.

    In Cognithor, use the internal ProviderRouter instead.
    """

    def __init__(self, config: LeadHunterConfig) -> None:
        self.config = config
        self._client = httpx.Client(timeout=config.llm_timeout_seconds)

    def _call_ollama(self, prompt: str) -> str:
        resp = self._client.post(
            f"{self.config.llm_base_url}/api/generate",
            json={
                "model": self.config.llm_model,
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0.2},
            },
        )
        resp.raise_for_status()
        return resp.json()["response"].strip()

    def _call_openai_compat(self, prompt: str) -> str:
        headers = {"Content-Type": "application/json"}
        if self.config.llm_api_key:
            headers["Authorization"] = f"Bearer {self.config.llm_api_key}"
        resp = self._client.post(
            f"{self.config.llm_base_url}/v1/chat/completions",
            headers=headers,
            json={
                "model": self.config.llm_model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.2,
            },
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"].strip()

    def _call_anthropic(self, prompt: str) -> str:
        resp = self._client.post(
            "https://api.anthropic.com/v1/messages",
            headers={
                "x-api-key": self.config.llm_api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json",
            },
            json={
                "model": self.config.llm_model,
                "max_tokens": 512,
                "messages": [{"role": "user", "content": prompt}],
            },
        )
        resp.raise_for_status()
        return resp.json()["content"][0]["text"].strip()

    def complete(self, prompt: str) -> str:
        """Send a prompt to the configured LLM provider."""
        provider = self.config.llm_provider.lower()
        try:
            if provider == "ollama":
                return self._call_ollama(prompt)
            elif provider == "anthropic":
                return self._call_anthropic(prompt)
            else:
                # OpenAI, Groq, Together, LM Studio, etc.
                return self._call_openai_compat(prompt)
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            raise ValueError(f"Invalid response from {provider}") from e

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> "LLMClient":
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()


# ---------------------------------------------------------------------------
# Scoring and drafting replies
# ---------------------------------------------------------------------------

SCORE_PROMPT_TEMPLATE = """
You are an expert in B2B lead qualification. Evaluate the following Reddit post.

PRODUCT: {product_name}
DESCRIPTION: {product_description}

REDDIT POST:
Subreddit: r/{subreddit}
Title: {title}
Text: {body}

Rate the buying intent expressed in this post on a scale of 0 to 100:
- 0–20: No connection to the product
- 21–40: Weak connection, no specific problem
- 41–60: Relevant topic, but no clear buying signal
- 61–80: Clear problem that our product solves
- 81–100: Actively looking for this exact solution

Return ONLY JSON in the following format, with no additional explanation:
{{"score": <integer 0-100>, "reasoning": "<explain your score in one sentence or less>"}}
""".strip()

REPLY_PROMPT_TEMPLATE = """
You are a helpful expert replying to a post on Reddit.

PRODUCT: {product_name}
DESCRIPTION: {product_description}
YOUR TONE: {reply_tone}

REDDIT POST:
Subreddit: r/{subreddit}
Title: {title}
Text: {body}

Write a short, helpful Reddit reply of up to 150 words:
- Acknowledge the user's problem.
- Briefly explain how {product_name} can help.
- Avoid a hard sell.
- Match the subreddit's informal, direct tone.
- Base product claims on the description and do not invent links.

Return ONLY the reply, with no commentary.
""".strip()


class IntentScorer:
    """Use an LLM to score buying intent in a Reddit post."""

    FAILED = (0, "Scoring failed")

    def __init__(self, llm: LLMClient, config: LeadHunterConfig) -> None:
        self.llm = llm
        self.config = config

    def score(self, post: dict[str, Any]) -> tuple[int, str]:
        """
        Return (score: int, reasoning: str).
        If the LLM response cannot be parsed, return (0, "Scoring failed").
        """
        body = (post.get("selftext") or "")[:1000]
        prompt = SCORE_PROMPT_TEMPLATE.format(
            product_name=self.config.product_name,
            product_description=self.config.product_description,
            subreddit=post.get("subreddit", ""),
            title=post.get("title", ""),
            body=body,
        )
        try:
            raw = self.llm.complete(prompt)
            # Extract the JSON object even if the response contains extra text.
            start = raw.find("{")
            end = raw.rfind("}") + 1
            if start == -1 or end == 0:
                raise ValueError("No JSON in LLM response")
            data = json.loads(raw[start:end])
            if isinstance(data["score"], bool):
                raise ValueError("Expected a numeric score")
            score = max(0, min(100, int(data["score"])))
            reasoning = str(data.get("reasoning", ""))
            return score, reasoning
        except (httpx.HTTPError, ValueError, TypeError, KeyError, OverflowError) as e:
            logger.warning("Error scoring post %s: %s", post.get("id", "?"), e)
            return self.FAILED


class ReplyDrafter:
    """Use an LLM to draft a reply tailored to a Reddit post."""

    FAILED = "[Could not generate a draft reply]"

    def __init__(self, llm: LLMClient, config: LeadHunterConfig) -> None:
        self.llm = llm
        self.config = config

    def draft(self, post: dict[str, Any]) -> str:
        body = (post.get("selftext") or "")[:1000]
        prompt = REPLY_PROMPT_TEMPLATE.format(
            product_name=self.config.product_name,
            product_description=self.config.product_description,
            reply_tone=self.config.reply_tone,
            subreddit=post.get("subreddit", ""),
            title=post.get("title", ""),
            body=body,
        )
        try:
            reply = self.llm.complete(prompt)
            if not reply:
                raise ValueError("Empty draft")
            return reply
        except (httpx.HTTPError, ValueError) as e:
            logger.warning("Failed to draft reply: %s", e)
            return self.FAILED


# ---------------------------------------------------------------------------
# Main skill class
# ---------------------------------------------------------------------------

class RedditLeadHunterSkill:
    """
    Cognithor Skill: Reddit Lead Hunter

    Scan the configured subreddits, score posts, and return qualified leads
    with draft replies.

    Example:
        config = LeadHunterConfig(
            product_name="Cognithor",
            product_description="Open-source Agent Operating System",
            subreddits=["LocalLLaMA", "SaaS", "agentframework"],
            min_intent_score=65,
        )
        skill = RedditLeadHunterSkill(config)
        result = skill.scan_once()
        for lead in result.leads_found:
            print(lead.to_notification_text())
    """

    def __init__(
        self,
        config: LeadHunterConfig,
        seen_store: SeenPostStore | None = None,
        notification_callback: Callable[[RedditLead], None] | None = None,
    ) -> None:
        self.config = config
        self.seen_store = seen_store or SeenPostStore()
        self.notification_callback = notification_callback
        self._llm = LLMClient(config)
        self._scorer = IntentScorer(self._llm, config)
        self._drafter = ReplyDrafter(self._llm, config)
        self._http = httpx.Client(
            timeout=30,
            headers={"User-Agent": config.reddit_user_agent},
            follow_redirects=True,
        )

    def _fetch_subreddit_posts(self, subreddit: str, limit: int = 100) -> list[dict[str, Any]]:
        """Page through Reddit's public feed and keep completed pages on error."""
        url = f"https://www.reddit.com/r/{subreddit}/new.json"
        posts: list[dict[str, Any]] = []
        cursors: set[str] = set()
        after = None
        while len(posts) < limit:
            page_size = min(limit - len(posts), 100)
            params: dict[str, int | str] = {"limit": page_size, "raw_json": 1}
            if after:
                params["after"] = after
                time.sleep(1.0)
            try:
                resp = self._http.get(url, params=params)
                resp.raise_for_status()
                data = resp.json()["data"]
                children = data["children"]
                if not isinstance(children, list):
                    raise ValueError("Invalid Reddit listing")
            except (httpx.HTTPError, ValueError, KeyError, TypeError) as e:
                logger.error("Error fetching posts from r/%s: %s", subreddit, e)
                break

            previous_count = len(posts)
            for child in children[:page_size]:
                post = child.get("data") if isinstance(child, dict) else None
                if not isinstance(post, dict):
                    continue
                if not isinstance(post.get("id"), str) or not post["id"]:
                    continue
                if not isinstance(post.get("title"), str):
                    continue
                posts.append({
                    "id": post["id"],
                    "title": post["title"],
                    "selftext": post["selftext"] if isinstance(post.get("selftext"), str) else "",
                    "subreddit": post.get("subreddit", subreddit),
                    "permalink": post.get("permalink", ""),
                    "author": post.get("author") or "[deleted]",
                    "created_utc": post.get("created_utc", 0),
                    "score": post.get("score", 0),
                    "num_comments": post.get("num_comments", 0),
                })
            if len(posts) == previous_count:
                break
            after = data.get("after")
            if not isinstance(after, str) or not after or after in cursors:
                break
            cursors.add(after)
        return posts

    def scan_once(self) -> ScanResult:
        """Run a single scan and return the results."""
        started_at = datetime.now(timezone.utc).isoformat()
        leads: list[RedditLead] = []
        posts_checked = 0
        skipped_duplicate = 0
        skipped_low_score = 0
        deferred = 0

        logger.info(
            "Starting scan: %d subreddits, min_score=%d",
            len(self.config.subreddits),
            self.config.min_intent_score,
        )

        for index, sub_name in enumerate(self.config.subreddits):
            if index:
                time.sleep(1.0)
            posts = self._fetch_subreddit_posts(sub_name, self.config.posts_per_subreddit)

            for post in posts:
                posts_checked += 1
                post_id = post.get("id", "")

                # 1. Check for duplicates.
                if self.seen_store.already_seen(post_id):
                    skipped_duplicate += 1
                    continue

                # 2. Skip posts with missing or very short titles.
                if len(post.get("title", "")) < 15:
                    self.seen_store.mark_seen(post_id)
                    skipped_low_score += 1
                    continue

                # 3. Leave unsuccessful LLM requests eligible for the next scan.
                assessment = self._scorer.score(post)
                if assessment == IntentScorer.FAILED:
                    deferred += 1
                    continue
                score, reasoning = assessment

                if score < self.config.min_intent_score:
                    self.seen_store.mark_seen(post_id)
                    skipped_low_score += 1
                    logger.debug("Skipping post %s: score %d is below the threshold", post_id, score)
                    continue

                # 4. Draft a reply.
                reply_draft = self._drafter.draft(post)
                if reply_draft == ReplyDrafter.FAILED:
                    deferred += 1
                    continue

                # 5. Create the lead.
                lead = RedditLead(
                    post_id=post_id,
                    subreddit=sub_name,
                    title=post.get("title", ""),
                    body=(post.get("selftext") or "")[:500],
                    url=f"https://reddit.com{post.get('permalink', '')}",
                    author=post.get("author") or "[deleted]",
                    created_utc=post.get("created_utc", 0),
                    upvotes=post.get("score", 0),
                    num_comments=post.get("num_comments", 0),
                    intent_score=score,
                    score_reasoning=reasoning,
                    reply_draft=reply_draft,
                )
                leads.append(lead)
                self.seen_store.mark_seen(post_id)

                logger.info(
                    "Lead found: r/%s | Score=%d | %s",
                    sub_name, score, post.get("title", "")[:60],
                )

                # 6. Notify the Cognithor channel via the callback.
                if self.notification_callback:
                    try:
                        self.notification_callback(lead)
                    except Exception as e:
                        logger.warning("Notification callback failed: %s", e)

        finished_at = datetime.now(timezone.utc).isoformat()
        result = ScanResult(
            started_at=started_at,
            finished_at=finished_at,
            subreddits_scanned=self.config.subreddits,
            posts_checked=posts_checked,
            posts_skipped_duplicate=skipped_duplicate,
            posts_skipped_low_score=skipped_low_score,
            leads_found=leads,
            posts_deferred=deferred,
        )
        logger.info(result.summary())
        return result

    def run_continuous(self, max_cycles: int = 0) -> None:
        """
        Run scans in a loop.
        Set max_cycles=0 to continue until a KeyboardInterrupt.
        """
        cycle = 0
        logger.info(
            "Reddit Lead Hunter started. Interval: %ds | Press Ctrl+C to stop",
            self.config.scan_interval_seconds,
        )
        try:
            while True:
                self.scan_once()
                cycle += 1
                if max_cycles and cycle >= max_cycles:
                    break
                logger.info(
                    "Next scan in %ds...", self.config.scan_interval_seconds
                )
                time.sleep(self.config.scan_interval_seconds)
        except KeyboardInterrupt:
            logger.info("Reddit Lead Hunter stopped.")

    def export_leads_json(self, leads: list[RedditLead], path: str) -> None:
        """Export the list of leads to a JSON file."""
        with open(path, "w", encoding="utf-8") as f:
            json.dump([lead.to_dict() for lead in leads], f, indent=2, ensure_ascii=False)
        logger.info("Exported %d leads to %s", len(leads), path)

    def close(self) -> None:
        self._llm.close()
        self._http.close()

    def __enter__(self) -> "RedditLeadHunterSkill":
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()
