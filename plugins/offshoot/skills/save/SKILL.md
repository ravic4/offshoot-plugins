---
name: save
description: Save this conversation to an Offshoot project (or the Offshoot Inbox), word for word, so it shows on app.offshoot.me. Use when the user asks to save or keep this chat in Offshoot.
argument-hint: "[project name]"
---
Use the Offshoot tools (from the Offshoot plugin or the Offshoot connector, whichever is available). If no Offshoot tool is available, tell the user to run `/mcp` and sign in to Offshoot, or add it with `claude mcp add --transport http offshoot https://app.offshoot.me/mcp`.

1. Find the project: if the user named one ("$ARGUMENTS"), pass that name as `project_id`; if none was named, ask which project, offering the three most recent from `list_projects`, or the Inbox.
2. Call `save_chat` with `project_id` (leave it out for the Inbox), `model` "claude", a short `title`, and the conversation's messages **word for word** (user and assistant turns as text; leave out tool output and file dumps, but keep what you told the user). If this chat was saved before, pass its code as `chat` (in a project) or its `chat_id` (Inbox) so it updates instead of making a copy.
3. Tell the user the chat code it got (such as C4) and the link, in one or two lines.
