---
name: offshoot-note
description: Add a margin note (a finding, decision or doubt) to this conversation's chat in an Offshoot project. Use when the user asks to note something in Offshoot.
---
Use the Offshoot tools from the Offshoot connector (MCP server `offshoot`). If no Offshoot tool is available, tell the user to sign in to it: in Codex, `codex mcp login offshoot` (or first `codex mcp add offshoot --url https://app.offshoot.me/mcp`); in Antigravity, `/mcp`, or `agy mcp add --type http offshoot https://app.offshoot.me/mcp`.

Call `add_note` with the project id, `chat` set to this chat's code if it was saved, and the text what they wrote with this request (if empty, write a one-line note of the latest finding or decision and show it to the user first). Confirm in one line.
