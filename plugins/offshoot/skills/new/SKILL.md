---
name: new
description: Start a new Offshoot project from this conversation, with this chat as its first source. Use when the user asks to make, start or create an Offshoot project from this chat.
argument-hint: "[project name]"
---
Use the Offshoot tools (from the Offshoot plugin or the Offshoot connector, whichever is available). If no Offshoot tool is available, tell the user to run `/mcp` and sign in to Offshoot, or add it with `claude mcp add --transport http offshoot https://app.offshoot.me/mcp`.

Pick a short project name ("$ARGUMENTS" if the user gave one) and a one-line goal from what this conversation is about. Call `create_project` with `name`, `goal`, `model` "claude", a short `title`, and this whole conversation as `messages`, word for word (user and assistant turns as text; leave out tool output and file dumps). Tell the user the name, that this chat is C1 in it, and the link.
