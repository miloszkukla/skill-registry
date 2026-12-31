---
name: code-review
description: Review code changes for bugs, security issues, performance, maintainability, and test coverage.
trigger_keywords:
- code review
- review this code
- review my code
- review the code
- pull request
- git diff
- review the diff
- check code
- find bugs
- code quality
- suggest refactoring
- PR review
- 'PR #'
- review a diff
- review this diff
tools_required:
- git_diff
- git_log
- read_file
- analyze_code
- edit_file
- find_in_files
category: development
priority: 6
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from:
- initial-setup
agent: coder
---
# Code Review

## When to use
Use this skill when the user asks for a review of a diff, a file, a pull request,
or an entire directory. Typical requests include “Review this code,” “Check the pull request,”
“Find bugs in X,” “Is this safe?” and “Assess the code quality of X.”

## Prerequisites
- One or more file paths, a Git branch, or a range of commits
- An optional focus area such as bugs, security, performance, or style

## Workflow

### 1. Gather the code
- **Single file** — Read the full source with `read_file`.
- **Git diff** — Use `git_diff` to see changes since the last commit or between branches.
- **Directory** — Identify relevant files with `find_in_files`, then use `read_file` on each one.

### 2. Understand the context
- Use `git_log` to review the last 5–10 commits. What changed and why?
- Identify the project structure, language, framework, and testing patterns.

### 3. Run static analysis
Use `analyze_code` to check for syntax errors, unused imports or variables,
and type errors where the language supports type checking.

### 4. Review the code manually
Rate each of the following five areas as OK, Warning, or Critical.

#### Correctness
- Logic errors, off-by-one errors, and missing null checks
- Unhandled edge cases
- Race conditions in asynchronous code

#### Security
- SQL injection, cross-site scripting (XSS), and command injection
- Hardcoded credentials or secrets
- Unsafe deserialization
- Path traversal

#### Performance
- N+1 queries and missing indexes
- Unnecessary copies of large data structures
- Blocking I/O in asynchronous code

#### Maintainability
- Suggest splitting functions longer than 50 lines.
- Suggest early returns for `if/else` blocks nested more than three levels deep.
- Suggest replacing magic numbers with named constants.
- Flag missing docstrings in public APIs.

#### Test coverage
- Do the tests cover the changed code?
- Are edge cases covered?
- Do the mocks help test real behavior, or do they just test themselves?

### 5. Format the review
Reply directly in the chat using this format.

```
## Code Review — {file or PR}

### Summary
{Overall assessment in 1–2 sentences}

### Critical (fix immediately)
- **[Line X]** {Problem} → {Suggested fix}

### Important (should fix)
- **[Line Y]** {Problem} → {Suggested fix}

### Suggestions (optional)
- **[Line Z]** {Improvement}

### Strengths
- {What the author did well}

### Verdict — {OK / Changes needed / Blocked}
```

### 6. Implement fixes if requested
If the user requests changes, use `edit_file` to apply targeted fixes.
Recheck the diff and run `analyze_code` on the changed files. Identify the
regression tests that cover each fix and report whether they were run.

## Common pitfalls
- Limit the review to the 10–15 most relevant findings.
- Comment on style only when it significantly affects readability.
- Check automated findings for false positives and report only relevant issues.
- Gather project context first to avoid drawing the wrong conclusions.

## Quality criteria
- Every finding includes a line number and a specific suggested fix.
- Findings appear in order of importance, with critical issues first.
- The review identifies at least one thing the author did well.
- The verdict gives a clear recommendation.
