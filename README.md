# claude-practice

Learning agentic AI development with Claude.

## Setup
```
uv sync
```
Create a `.env` with `ANTHROPIC_API_KEY` (and `EURI_API_KEY` for script 1).

## Scripts (`1_API_Calls/`)
1. `1_anthropic_api.py` – streaming chat via OpenAI-compatible endpoint
2. `2_claudeAgentSDK.py` – stateful `ClaudeSDKClient` session
3. `3_claudeQuery.py` – one-shot `query()` with the Agent SDK

Run: `uv run python 1_API_Calls/3_claudeQuery.py`
