# Install prompts: copy, paste, done

Pick the box for the Claude you use. Copy ALL the text in the box and paste it into Claude.

- **Claude Code** (the terminal / coding version of Claude): Claude installs everything for you. → [Prompt A](#prompt-a-claude-code-installs-everything-for-you)
- **Claude app** (claude.ai in the browser, the desktop app, the phone app): the app can't install skills from
  a chat message. You do a few clicks yourself (see the [README](README.md#install-in-the-claude-app-web-or-desktop)).
  Prompt B makes Claude walk you through those clicks and then checks that everything works.
  → [Prompt B](#prompt-b-claude-app-claude-guides-you-through-the-clicks)

---

## Prompt A: Claude Code installs everything for you

```
Please install the free "Finance Skills" plugin for me from this GitHub repo:
https://github.com/HanoStudios/claude-finance-skills

Do exactly this, one step after the other:
1. Run in the terminal: claude plugin marketplace add HanoStudios/claude-finance-skills
2. Run: claude plugin install finance-skills@hano-finance
3. Run: claude plugin list
   Check that "finance-skills@hano-finance" is listed as enabled.
4. Tell me in one plain sentence that it worked. Tell me to type /reload-plugins once
   (or close and reopen Claude Code) so the new skills load.
5. Show me the 10 new commands as a short list, one line each on what it does:
   /finance-skills:portfolio-report, /finance-skills:portfolio-xray, /finance-skills:valuation,
   /finance-skills:diversify, /finance-skills:stress-test, /finance-skills:stock-deep-dive,
   /finance-skills:catch-me-up, /finance-skills:bull-vs-bear, /finance-skills:money-calendar,
   /finance-skills:dashboard
   Tell me I don't need to type the full name: type / and the first letters (e.g. /portfolio) and pick it from the menu.

If a step fails, show me the error in one line and what I can do about it.
Do not change anything else on my computer.
```

---

## Prompt B: Claude app, Claude guides you through the clicks

Paste this into a **new chat** in the Claude app (best on a computer: claude.ai or the desktop app).

```
Please help me add the free "Finance Skills" to my Claude account.
The skills are here: https://github.com/HanoStudios/claude-finance-skills

I know you can't install them for me from this chat, so guide me through the clicks.
Give me ONE step at a time, in very simple words, and wait until I say "done" before the next step:
1. Turn on "Code execution and file creation": Settings > Capabilities
   (it may be called "Create and edit files"). Skills need it.
2. In the left sidebar, open Customize, then Plugins. (If the sidebar shows Plugins directly, open that.)
3. Select "Add", then "Add marketplace", paste HanoStudios/claude-finance-skills and confirm.
4. Open the entry called "Finance Skills" (finance-skills) in the list and select "Add".
5. Make sure eToro is connected: Settings > Connectors (or Customize > Connectors). If it is not,
   tell me to connect it there.
Then check together with me: ask me to type / in a new chat and tell you if I see "portfolio-report".
If something looks different on my screen, ask me what I see and help me find the right button.
At the end, list the 10 skills with one line each on what they do, and tell me the easiest one to try
first is portfolio-report.
```

---

### Not working? Plan B (upload a ZIP)

1. Download the all-in-one file:
   https://github.com/HanoStudios/claude-finance-skills/raw/main/dist/finance-skills-all-in-one.zip
2. In the Claude app: Customize > Plugins > **Add** > **Upload plugin** > pick the ZIP.
3. Still no luck? Upload single skills instead: Customize > Skills > **Add** > **Upload skill**, with the
   files from the [dist/skills](dist/skills) folder (one ZIP per skill, one upload each).

More help: see the [FAQ in the README](README.md#faq).
