---
name: note
description: Add a margin note (a finding, decision or doubt) to this conversation's chat in an Offshoot project. Use when the user asks to note something in Offshoot.
argument-hint: "note text"
---
Use the Offshoot tools (from the Offshoot plugin or the Offshoot connector, whichever is available). If no Offshoot tool is available, tell the user to run `/mcp` and sign in to Offshoot, or add it with `claude mcp add --transport http offshoot https://app.offshoot.me/mcp`.

Call `add_note` with the project id, `chat` set to this chat's code if it was saved, and the text "$ARGUMENTS" (if empty, write a one-line note of the latest finding or decision and show it to the user first). Confirm in one line.
