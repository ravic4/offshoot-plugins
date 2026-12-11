#!/usr/bin/env python3
"""Writes the Offshoot plugin for each coding assistant from one list of commands.

  plugins/offshoot         Claude Code            /offshoot:save
  plugins/offshoot-agents  OpenAI Codex           $offshoot-save
                           Google Antigravity     /offshoot-save

Run it after changing a command here: python3 tools/build.py
"""
import json, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
VERSION = "1.0.0"
URL = "https://app.offshoot.me/mcp"
DESC = ("Offshoot in your coding assistant: save this chat to an Offshoot project, branch it to another model, "
        "challenge an answer with other models, add notes and open the project thread. Same Workspace as app.offshoot.me.")

# {A} = what the person typed after the command. {tools} = the line about finding the Offshoot tools.
SKILLS = [
    ("show", "[project name]",
     "Show the Offshoot menu for this conversation (project, stage, chats, memo, tasks) with Save, Branch, Challenge, Note and Thread. Use when the user asks for Offshoot, its card or its buttons.",
     "{tools}\n\nCall `show_offshoot` (pass `project_id` if the user named a project: {A}; a project name works too). Show the user the text it returns as a short menu, keeping the links. Then wait for them to pick an action."),
    ("save", "[project name]",
     "Save this conversation to an Offshoot project (or the Offshoot Inbox), word for word, so it shows on app.offshoot.me. Use when the user asks to save or keep this chat in Offshoot.",
     "{tools}\n\n1. Find the project: if the user named one ({A}), pass that name as `project_id`; if none was named, ask which project, offering the three most recent from `list_projects`, or the Inbox.\n"
     "2. Call `save_chat` with `project_id` (leave it out for the Inbox), `model` \"{model}\", a short `title`, and the conversation's messages **word for word** (user and assistant turns as text; leave out tool output and file dumps, but keep what you told the user). If this chat was saved before, pass its code as `chat` (in a project) or its `chat_id` (Inbox) so it updates instead of making a copy.\n"
     "3. Tell the user the chat code it got (such as C4) and the link, in one or two lines."),
    ("branch", "[model:] question",
     "Branch a point of this conversation to another model (Claude, GPT or Gemini) with the user's own key, saved in Offshoot and linked to where it grew from. Use when the user asks to branch, fork or get a second model's take through Offshoot.",
     "{tools}\n\nThe user's request: {A}.\n\n"
     "1. Branching works from a chat saved in a project. If this conversation isn't saved yet, save it first as in {save} (ask which project if it isn't clear).\n"
     "2. Call `branch_chat` with the project id, the question (from the request, or ask for one), `chat` set to this chat's code, an optional `quote` if the user pointed at a passage, and `model` if they named one (chatgpt, gemini or claude).\n"
     "3. Report what the other model said in a few lines and how it differs from your answer. Don't smooth over disagreements."),
    ("challenge", "[claim or question to check]",
     "Challenge the last answer (or a claim) with other models through Offshoot to catch made-up or unsupported claims. Use when the user asks to challenge, verify or cross-check an answer.",
     "{tools}\n\n1. Pick what to check: {A} if given, otherwise your last substantive answer in this conversation.\n"
     "2. Call `challenge_models` with the project id (save this chat first if it isn't in a project), `mode` \"verify\" and the text to check as `claim`. If it returns a challenge id that isn't finished, call `get_challenge` until it is (a few tries).\n"
     "3. Tell the user plainly where the models agree, where they disagree and anything flagged as unsupported. Disagreement is a signal to report, not to smooth over."),
    ("note", "note text",
     "Add a margin note (a finding, decision or doubt) to this conversation's chat in an Offshoot project. Use when the user asks to note something in Offshoot.",
     "{tools}\n\nCall `add_note` with the project id, `chat` set to this chat's code if it was saved, and the text {A} (if empty, write a one-line note of the latest finding or decision and show it to the user first). Confirm in one line."),
    ("new", "[project name]",
     "Start a new Offshoot project from this conversation, with this chat as its first source. Use when the user asks to make, start or create an Offshoot project from this chat.",
     "{tools}\n\nPick a short project name ({A} if the user gave one) and a one-line goal from what this conversation is about. Call `create_project` with `name`, `goal`, `model` \"{model}\", a short `title`, and this whole conversation as `messages`, word for word (user and assistant turns as text; leave out tool output and file dumps). Tell the user the name, that this chat is C1 in it, and the link."),
    ("thread", "[project name]",
     "Give the link to the Offshoot project's thread (Ask Offshoot) on app.offshoot.me for the project this conversation belongs to.",
     "{tools}\n\nCall `show_offshoot` (with the project the user named, {A}, if any) and give the user the Thread link from its result, on its own line. Don't open anything else."),
]


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def dump(path, obj):
    write(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def claude():
    out = ROOT / "plugins" / "offshoot"
    shutil.rmtree(out, ignore_errors=True)
    tools = ("Use the Offshoot tools (from the Offshoot plugin or the Offshoot connector, whichever is available). If no Offshoot tool is available, "
             f"tell the user to run `/mcp` and sign in to Offshoot, or add it with `claude mcp add --transport http offshoot {URL}`.")
    for name, hint, desc, body in SKILLS:
        text = body.format(tools=tools, A='"$ARGUMENTS"', save="`/offshoot:save`", model="claude")
        write(out / "skills" / name / "SKILL.md", f'---\nname: {name}\ndescription: {desc}\nargument-hint: "{hint}"\n---\n{text}\n')
    dump(out / ".claude-plugin" / "plugin.json", {"name": "offshoot", "version": VERSION, "description": DESC,
         "author": {"name": "Offshoot", "url": "https://www.offshoot.me"}, "homepage": "https://app.offshoot.me",
         "keywords": ["research", "cross-model", "notes", "challenge", "branch"]})
    dump(out / ".mcp.json", {"mcpServers": {"offshoot": {"type": "http", "url": URL}}})


def agents():
    """One folder that both Codex and Antigravity read: plugin.json, skills/, and each one's connector file."""
    out = ROOT / "plugins" / "offshoot-agents"
    shutil.rmtree(out, ignore_errors=True)
    tools = ("Use the Offshoot tools from the Offshoot connector (MCP server `offshoot`). If no Offshoot tool is available, tell the user to sign in to it: "
             f"in Codex, `codex mcp login offshoot` (or first `codex mcp add offshoot --url {URL}`); in Antigravity, `/mcp`, or `agy mcp add --type http offshoot {URL}`.")
    for name, hint, desc, body in SKILLS:
        text = body.format(tools=tools, A="what they wrote with this request", save="the offshoot-save skill",
                           model="the assistant you are (claude, chatgpt or gemini)")
        write(out / "skills" / f"offshoot-{name}" / "SKILL.md", f"---\nname: offshoot-{name}\ndescription: {desc}\n---\n{text}\n")
    manifest = {"name": "offshoot", "version": VERSION, "description": DESC, "displayName": "Offshoot",
                "author": {"name": "Offshoot", "url": "https://www.offshoot.me"}, "homepage": "https://app.offshoot.me",
                "repository": "https://github.com/ravic4/offshoot-plugins", "license": "MIT",
                "keywords": ["research", "cross-model", "notes", "challenge", "branch"],
                "suggestedPrompts": ["Show Offshoot", "Save this chat to Offshoot", "Challenge that answer with other models"]}
    dump(out / "plugin.json", manifest)
    dump(out / ".mcp.json", {"mcpServers": {"offshoot": {"type": "http", "url": URL}}})          # Codex
    dump(out / "mcp_config.json", {"mcpServers": {"offshoot": {"serverUrl": URL}}})               # Antigravity


def catalogs():
    entry = "Save, branch, challenge and take notes on your chats in Offshoot."
    dump(ROOT / ".claude-plugin" / "marketplace.json", {"name": "offshoot", "owner": {"name": "Offshoot", "url": "https://www.offshoot.me"},
         "metadata": {"description": "Offshoot for Claude Code: save, branch, challenge and note your chats in your Offshoot Workspace."},
         "plugins": [{"name": "offshoot", "source": "./plugins/offshoot", "description": entry}]})
    dump(ROOT / ".agents" / "plugins" / "marketplace.json", {"name": "offshoot", "interface": {"displayName": "Offshoot"},
         "plugins": [{"name": "offshoot", "source": {"source": "local", "path": "./plugins/offshoot-agents"},
                      "policy": {"installation": "AVAILABLE", "authentication": "ON_USE"}, "category": "Productivity"}]})


if __name__ == "__main__":
    claude(); agents(); catalogs()
    print("Wrote plugins/offshoot, plugins/offshoot-agents and both catalogs.")
