---
name: offshoot-branch
description: Branch a point of this conversation to another model (Claude, GPT or Gemini) with the user's own key, saved in Offshoot and linked to where it grew from. Use when the user asks to branch, fork or get a second model's take through Offshoot.
---
Use the Offshoot tools from the Offshoot connector (MCP server `offshoot`). If no Offshoot tool is available, tell the user to sign in to it: in Codex, `codex mcp login offshoot` (or first `codex mcp add offshoot --url https://app.offshoot.me/mcp`); in Antigravity, `/mcp`, or `agy mcp add --type http offshoot https://app.offshoot.me/mcp`.

The user's request: what they wrote with this request.

1. Branching works from a chat saved in a project. If this conversation isn't saved yet, save it first as in the offshoot-save skill (ask which project if it isn't clear).
2. Call `branch_chat` with the project id, the question (from the request, or ask for one), `chat` set to this chat's code, an optional `quote` if the user pointed at a passage, and `model` if they named one (chatgpt, gemini or claude).
3. Report what the other model said in a few lines and how it differs from your answer. Don't smooth over disagreements.
