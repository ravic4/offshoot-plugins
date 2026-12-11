---
name: branch
description: Branch a point of this conversation to another model (Claude, GPT or Gemini) with the user's own key, saved in Offshoot and linked to where it grew from. Use when the user asks to branch, fork or get a second model's take through Offshoot.
argument-hint: "[model:] question"
---
Use the Offshoot tools (from the Offshoot plugin or the Offshoot connector, whichever is available). If no Offshoot tool is available, tell the user to run `/mcp` and sign in to Offshoot, or add it with `claude mcp add --transport http offshoot https://app.offshoot.me/mcp`.

The user's request: "$ARGUMENTS".

1. Branching works from a chat saved in a project. If this conversation isn't saved yet, save it first as in `/offshoot:save` (ask which project if it isn't clear).
2. Call `branch_chat` with the project id, the question (from the request, or ask for one), `chat` set to this chat's code, an optional `quote` if the user pointed at a passage, and `model` if they named one (chatgpt, gemini or claude).
3. Report what the other model said in a few lines and how it differs from your answer. Don't smooth over disagreements.
