---
name: show
description: Show the Offshoot menu for this conversation (project, stage, chats, memo, tasks) with Save, Branch, Challenge, Note and Thread. Use when the user asks for Offshoot, its card or its buttons.
argument-hint: "[project name]"
---
Use the Offshoot tools (from the Offshoot plugin or the Offshoot connector, whichever is available). If no Offshoot tool is available, tell the user to run `/mcp` and sign in to Offshoot, or add it with `claude mcp add --transport http offshoot https://app.offshoot.me/mcp`.

Call `show_offshoot` (pass `project_id` if the user named a project: "$ARGUMENTS"; a project name works too). Show the user the text it returns as a short menu, keeping the links. Then wait for them to pick an action.
