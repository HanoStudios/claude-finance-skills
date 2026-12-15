# Install prompts: copy, paste, done

Pick the box for the Claude you use. Copy ALL the text in the box and paste it into Claude.

- **Claude app** (claude.ai in the browser, the desktop app, the phone app), the easy way: Claude shares your
  3 skills as 3 skill cards in one reply, you tap **Save** on each. → [Prompt B](#prompt-b-claude-app-3-skill-cards-you-tap-save)
- **Claude Code** (the terminal / coding version of Claude): Claude installs everything for you. → [Prompt A](#prompt-a-claude-code-installs-everything-for-you)
- **Claude app, with clicks instead**: Prompt C makes Claude walk you through the clicks one step at a time
  (see also the [README](README.md#install-in-the-claude-app-web-or-desktop)).
  → [Prompt C](#prompt-c-claude-app-claude-guides-you-through-the-clicks)

The pack has exactly 3 skills (portfolio-report, portfolio-xray, valuation), because a chat shows about
3 skill cards at a time.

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
5. Show me the 3 new commands as a short list, one line each on what it does:
   /finance-skills:portfolio-report, /finance-skills:portfolio-xray, /finance-skills:valuation
   Tell me I don't need to type the full name: type / and the first letters (e.g. /portfolio) and pick it from the menu.

If a step fails, show me the error in one line and what I can do about it.
Do not change anything else on my computer.
```

---

## Prompt B: Claude app, 3 skill cards you tap Save on

Paste this into a **new chat** in the Claude app (claude.ai, the desktop app or the phone app).
Turn on **Settings > Capabilities > Code execution and file creation** first, skills need it.

```
Please set up the free "Finance Skills" for me. They are 3 skills from this GitHub repo:
https://github.com/HanoStudios/claude-finance-skills

Do exactly this:
1. Read these 3 skills from the repo (folder skills/ on the main branch) and copy them exactly, word for word.
   Include each skill's helper files if it has any (scripts/, templates/, reference/):
   - portfolio-report: ranks #1, my full portfolio report as a PDF
   - portfolio-xray: ranks #2, split by sector, country and currency, my 3 biggest risks
   - valuation: ranks #3, is a stock cheap or expensive
2. Share all 3 together as 3 skill cards in ONE reply, so I can tap Save on each. Do not send them one by one.
3. Tell me in one plain sentence: tap Save on each of the 3 cards, then start a new chat and type / to see them.
4. Make sure eToro is connected (Settings > Connectors). If it is not, tell me to connect it there.
Do not change the skills. If something fails, show me the problem in one line and what I can do about it.
```

---

## Prompt C: Claude app, Claude guides you through the clicks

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
At the end, list the 3 skills with one line each on what they do, and tell me the easiest one to try
first is portfolio-report.
```

---

### Not working? Plan B (upload a ZIP)

1. Download the file with all 3 skills:
   https://github.com/HanoStudios/claude-finance-skills/raw/main/dist/finance-skills-3.zip
2. In the Claude app: Customize > Plugins > **Add** > **Upload plugin** > pick the ZIP.
3. Still no luck? Upload single skills instead: Customize > Skills > **Add** > **Upload skill**, with the
   files from the [dist/skills](dist/skills) folder (one ZIP per skill, one upload each).

More help: see the [FAQ in the README](README.md#faq).
