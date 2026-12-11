# Offshoot for coding assistants

[Offshoot](https://www.offshoot.me) keeps your AI chats from Claude, ChatGPT and Gemini in projects, each with a living memo, tasks, margin notes and cross-model challenges. These plugins bring it into **Claude Code**, **OpenAI Codex** and **Google Antigravity**.

All three use the same account and the same projects as [app.offshoot.me](https://app.offshoot.me) and the Offshoot connector in Claude's chat. Anything you save shows up on the site within seconds.

## Claude Code

```
/plugin marketplace add ravic4/offshoot-plugins
/plugin install offshoot@offshoot
```

Commands: `/offshoot:show`, `/offshoot:save`, `/offshoot:branch`, `/offshoot:challenge`, `/offshoot:note`, `/offshoot:thread`, `/offshoot:new`.

## OpenAI Codex

```
codex plugin marketplace add ravic4/offshoot-plugins
codex plugin add offshoot@offshoot
codex mcp login offshoot
```

Skills: `$offshoot-show`, `$offshoot-save`, `$offshoot-branch`, `$offshoot-challenge`, `$offshoot-note`, `$offshoot-thread`, `$offshoot-new` (type `$` or run `/skills`).

## Google Antigravity

```
git clone https://github.com/ravic4/offshoot-plugins
agy plugin install ./offshoot-plugins/plugins/offshoot-agents
```

Then run `/mcp` in Antigravity to sign in to Offshoot. Skills: `/offshoot-show`, `/offshoot-save`, `/offshoot-branch`, `/offshoot-challenge`, `/offshoot-note`, `/offshoot-thread`, `/offshoot-new`.

## What each command does

| Command | What it does |
| --- | --- |
| show | Shows the project: stage, chats, memo, tasks, and what you can do next |
| save | Saves this conversation to a project, or to your Offshoot Inbox |
| branch | Takes a point of this chat to another model and saves the answer, linked to where it grew from |
| challenge | Has other models check the last answer for made-up or unsupported claims |
| note | Adds a margin note to this chat in its project |
| thread | Gives you the link to the project's thread on app.offshoot.me |
| new | Starts a new Offshoot project from this conversation, with this chat as its first source |

You can also just ask, for example "save this chat to Offshoot".

## How it works

Each plugin is only these command texts plus the address of the Offshoot connector, `https://app.offshoot.me/mcp`. The first time, your assistant asks you to sign in to Offshoot (Google, GitHub or email). Challenges and branches use the API keys you saved in Offshoot Settings. Offshoot has no access to your files. It only gets what your assistant sends when you use a command or ask it to, such as the conversation you save.

## Without a plugin

Any of them can use the connector on its own:

```
claude mcp add --transport http offshoot https://app.offshoot.me/mcp
codex mcp add offshoot --url https://app.offshoot.me/mcp
agy mcp add --type http offshoot https://app.offshoot.me/mcp
```

## For maintainers

The plugins are generated from one list of commands: edit `tools/build.py`, then run `python3 tools/build.py`.
