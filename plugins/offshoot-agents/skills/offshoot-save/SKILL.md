---
name: offshoot-save
description: Save this conversation to an Offshoot project (or the Offshoot Inbox), word for word, so it shows on app.offshoot.me. Use when the user asks to save or keep this chat in Offshoot.
---
Use the Offshoot tools from the Offshoot connector (MCP server `offshoot`). If no Offshoot tool is available, tell the user to sign in to it: in Codex, `codex mcp login offshoot` (or first `codex mcp add offshoot --url https://app.offshoot.me/mcp`); in Antigravity, `/mcp`, or `agy mcp add --type http offshoot https://app.offshoot.me/mcp`.

1. Find the project: if the user named one (what they wrote with this request), pass that name as `project_id`; if none was named, ask which project, offering the three most recent from `list_projects`, or the Inbox.
2. Call `save_chat` with `project_id` (leave it out for the Inbox), `model` "the assistant you are (claude, chatgpt or gemini)", a short `title`, and the conversation's messages **word for word** (user and assistant turns as text; leave out tool output and file dumps, but keep what you told the user). If this chat was saved before, pass its code as `chat` (in a project) or its `chat_id` (Inbox) so it updates instead of making a copy.
3. Tell the user the chat code it got (such as C4) and the link, in one or two lines.
