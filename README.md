# Offshoot for Claude Code

[Offshoot](https://www.offshoot.me) keeps your AI chats from Claude, ChatGPT and Gemini in projects, each with a living memo, tasks, margin notes and cross-model challenges. This plugin brings it into Claude Code.

## Install

```
/plugin marketplace add ravic4/offshoot-claude
/plugin install offshoot@offshoot
```

The first time you use it, Claude Code asks you to sign in to Offshoot (Google, GitHub or email). Run `/mcp` if it doesn't.

## Commands

| Command | What it does |
| --- | --- |
| `/offshoot:show [project]` | Shows the project: stage, chats, memo, tasks, and what you can do next |
| `/offshoot:save [project]` | Saves this conversation to a project, or to your Offshoot Inbox |
| `/offshoot:branch [model:] question` | Takes a point of this chat to another model and saves the answer, linked to where it grew from |
| `/offshoot:challenge [claim]` | Has other models check the last answer for made-up or unsupported claims |
| `/offshoot:note text` | Adds a margin note to this chat in its project |
| `/offshoot:thread [project]` | Gives you the link to the project's thread on app.offshoot.me |

You can also just ask, for example "save this chat to Offshoot".

## How it works

The plugin is only these commands plus the address of the Offshoot connector, `https://app.offshoot.me/mcp`. Everything you save goes to your own Offshoot account and shows up on [app.offshoot.me](https://app.offshoot.me) within seconds. Challenges and branches use the API keys you saved in Offshoot Settings. Offshoot has no access to your files. It only gets what Claude sends when you use a command or ask it to, such as the conversation you save.

Already use Offshoot in Claude's chat? It's the same account and the same projects.

## Without the plugin

```
claude mcp add --transport http offshoot https://app.offshoot.me/mcp
```

That gives Claude Code the Offshoot tools without the commands.
