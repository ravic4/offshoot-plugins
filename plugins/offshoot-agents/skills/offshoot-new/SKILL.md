---
name: offshoot-new
description: Start a new Offshoot project from this conversation, with this chat as its first source. Use when the user asks to make, start or create an Offshoot project from this chat.
---
Use the Offshoot tools from the Offshoot connector (MCP server `offshoot`). If no Offshoot tool is available, tell the user to sign in to it: in Codex, `codex mcp login offshoot` (or first `codex mcp add offshoot --url https://app.offshoot.me/mcp`); in Antigravity, `/mcp`, or `agy mcp add --type http offshoot https://app.offshoot.me/mcp`.

Pick a short project name (what they wrote with this request if the user gave one) and a one-line goal from what this conversation is about. Call `create_project` with `name`, `goal`, `model` "the assistant you are (claude, chatgpt or gemini)", a short `title`, and this whole conversation as `messages`, word for word (user and assistant turns as text; leave out tool output and file dumps). Tell the user the name, that this chat is C1 in it, and the link.
