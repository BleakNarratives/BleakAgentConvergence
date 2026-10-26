#!/bin/bash
# Install Convergence Skill & Aliases

SKILL_DIR="$HOME/.gemini/skills/agent-convergence"
REPO_DIR="$HOME/BleakAgentConvergence/skill_agent_convergence"

mkdir -p "$HOME/.gemini/skills"
ln -sf "$REPO_DIR" "$SKILL_DIR"

# Add aliases if not present
if ! grep -q "alias conv-snap" ~/.bashrc; then
    echo 'alias conv-snap="python3 ~/.gemini/skills/agent-convergence/scripts/manifest.py"' >> ~/.bashrc
    echo 'alias conv-diff="python3 ~/.gemini/skills/agent-convergence/scripts/diff.py"' >> ~/.bashrc
    echo "Aliases added. Run 'source ~/.bashrc'"
fi
