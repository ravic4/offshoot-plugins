---
name: thread
description: Give the link to the Offshoot project's thread (Ask Offshoot) on app.offshoot.me for the project this conversation belongs to.
argument-hint: "[project name]"
---
Use the Offshoot tools (from the Offshoot plugin or the Offshoot connector, whichever is available). If no Offshoot tool is available, tell the user to run `/mcp` and sign in to Offshoot, or add it with `claude mcp add --transport http offshoot https://app.offshoot.me/mcp`.

Call `show_offshoot` (with the project the user named, "$ARGUMENTS", if any) and give the user the Thread link from its result, on its own line. Don't open anything else.
