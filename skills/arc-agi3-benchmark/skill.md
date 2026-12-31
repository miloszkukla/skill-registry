---
name: arc-agi3-benchmark
description: Play ARC-AGI-3 games, check session status, and replay benchmark runs.
trigger_keywords:
- ARC-AGI-3
- ARC AGI
- ARC benchmark
- ARC puzzle
- reasoning benchmark
- benchmark games
tools_required:
- arc_play
- arc_status
- arc_replay
category: research
priority: 5
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from:
- arc-agi3-integration
---
# ARC-AGI-3 Benchmark Mode

## When to use
Use this skill when the user wants to play or analyze games from the ARC-AGI-3 Interactive Reasoning Benchmark.

## Actions
1. **Play one game** with `arc_play`. Set `game_id` to a game ID such as `ls20`, `ft09`, or `vc33`.
2. **Benchmark all games** from the command line with `python -m cognithor.arc --mode benchmark`.
3. **Check the status** of active sessions with `arc_status`.
4. **Watch a replay** of a completed session with `arc_replay`.

## Game IDs
The 25 available games are ls20, ft09, vc33, bp35, sc25, cn04, ar25, wa30, lp85, s5i5, ka59, re86, sp80, r11l, m0r0, tr87, lf52, tu93, cd82, sk48, dc22, g50t, sb26, tn36, and su15.

## Notes
- ARC-AGI-3 is an interactive benchmark that provides no instructions.
- The agent must discover the rules of each game on its own.
- The CNN Action Predictor learns as the agent plays.
- To play from the command line, run `python -m cognithor.arc --game ls20`.
