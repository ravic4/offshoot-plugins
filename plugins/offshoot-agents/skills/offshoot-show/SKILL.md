---
name: offshoot-show
description: Show the Offshoot menu for this conversation (project, stage, chats, memo, tasks) with Save, Branch, Challenge, Note and Thread. Use when the user asks for Offshoot, its card or its buttons.
---
Use the Offshoot tools from the Offshoot connector (MCP server `offshoot`). If no Offshoot tool is available, tell the user to sign in to it: in Codex, `codex mcp login offshoot` (or first `codex mcp add offshoot --url https://app.offshoot.me/mcp`); in Antigravity, `/mcp`, or `agy mcp add --type http offshoot https://app.offshoot.me/mcp`.

Call `show_offshoot` (pass `project_id` if the user named a project: what they wrote with this request; a project name works too). Show the user the text it returns as a short menu, keeping the links. Then wait for them to pick an action.
