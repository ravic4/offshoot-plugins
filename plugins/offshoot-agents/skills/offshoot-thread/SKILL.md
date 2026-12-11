---
name: offshoot-thread
description: Give the link to the Offshoot project's thread (Ask Offshoot) on app.offshoot.me for the project this conversation belongs to.
---
Use the Offshoot tools from the Offshoot connector (MCP server `offshoot`). If no Offshoot tool is available, tell the user to sign in to it: in Codex, `codex mcp login offshoot` (or first `codex mcp add offshoot --url https://app.offshoot.me/mcp`); in Antigravity, `/mcp`, or `agy mcp add --type http offshoot https://app.offshoot.me/mcp`.

Call `show_offshoot` (with the project the user named, what they wrote with this request, if any) and give the user the Thread link from its result, on its own line. Don't open anything else.
