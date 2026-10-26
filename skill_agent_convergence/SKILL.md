---
name: agent-convergence
description: Generates workspace manifest snapshots and compares diffs between devices sharing the same Google Drive sync path.
---

# Agent Convergence Skill

This skill allows Gemini CLI agents across registered devices to identify file discrepancies and speed up ingestence/convergence.

## Instructions
1. Run `python3 ~/.gemini/skills/agent-convergence/scripts/manifest.py <target_dir> <sync_path>/manifest_<device_id>.json` to publish local state.
2. Run `python3 ~/.gemini/skills/agent-convergence/scripts/diff.py local_manifest.json remote_manifest.json` to inspect what needs to be ingested.
