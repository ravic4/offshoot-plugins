---
name: challenge
description: Challenge the last answer (or a claim) with other models through Offshoot to catch made-up or unsupported claims. Use when the user asks to challenge, verify or cross-check an answer.
argument-hint: "[claim or question to check]"
---
Use the Offshoot tools (from the Offshoot plugin or the Offshoot connector, whichever is available). If no Offshoot tool is available, tell the user to run `/mcp` and sign in to Offshoot, or add it with `claude mcp add --transport http offshoot https://app.offshoot.me/mcp`.

1. Pick what to check: "$ARGUMENTS" if given, otherwise your last substantive answer in this conversation.
2. Call `challenge_models` with the project id (save this chat first if it isn't in a project), `mode` "verify" and the text to check as `claim`. If it returns a challenge id that isn't finished, call `get_challenge` until it is (a few tries).
3. Tell the user plainly where the models agree, where they disagree and anything flagged as unsupported. Disagreement is a signal to report, not to smooth over.
