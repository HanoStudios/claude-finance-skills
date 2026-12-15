# Finance Skills for Claude

**10 ready-made skills that turn Claude into your personal portfolio analyst.**
Type `/portfolio-report` and Claude reads your eToro portfolio (read-only), searches the latest news,
and hands you a finished, sourced PDF report. No long prompts, no coding.
(Needs "Code execution and file creation" switched on, see [Before you start](#before-you-start).)

*A free project by Hannah Investiert x Hano Studios.*

> **Not financial advice.** These skills give you information and explanations. They never tell you
> to buy, sell or hold anything. Every decision is yours. AI can make mistakes: always check important
> numbers in your eToro app.

---

## Contents

1. [What is this?](#what-is-this)
2. [The 10 skills](#the-10-skills)
3. [Before you start](#before-you-start)
4. [Install in the Claude app (web or desktop)](#install-in-the-claude-app-web-or-desktop)
5. [Use it on your phone](#use-it-on-your-phone)
6. [Install in Claude Code](#install-in-claude-code)
7. [Plan B: upload a ZIP file](#plan-b-upload-a-zip-file)
8. [How to use the skills](#how-to-use-the-skills)
9. [FAQ](#faq)
10. [Safety and privacy](#safety-and-privacy)
11. [For the curious: what's inside](#for-the-curious-whats-inside)
12. [License](#license)

---

## What is this?

A **skill** is a saved set of instructions for Claude. Instead of pasting a long prompt every time,
you type a short command like `/portfolio-report` and Claude follows the full instructions on its own:
which data to read, where to look for news, how to structure the answer, and what to double-check.

This repo contains **10 skills for portfolio analysis**, written for beginners:

- **Plain words.** Every finance word is explained.
- **Fresh and sourced.** Claude searches the web for current news and writes the source and date next to it.
- **Read-only.** Claude only *looks* at your eToro portfolio. It can never trade.
- **Checked.** Every skill ends with a check step: numbers against sources, missing data said openly.
- **No advice.** Every answer ends with: *"This is information, not financial advice. I decide myself."*

They are made for the **Claude app with the eToro connector** (see Hannah's guide "Your AI Finance Assistant
in One Day"). Without eToro they still work: Claude then asks you for your positions, or you upload an export
or a screenshot.

---

## The 10 skills

Ranked by how useful they are. Start with #1.

| # | Type this | What you get |
|---|---|---|
| 1 | `/portfolio-report` | **Your full portfolio report (PDF).** 3-5 pages. Summary page first, then every position |
| 2 | `/portfolio-xray` | **Portfolio X-ray.** Split by sector, country and currency, your 3 biggest risks, what-if Nasdaq -20% |
| 3 | `/valuation` | **Valuation check: is it cheap or expensive?** 5 key numbers vs sector and 5-year average |
| 4 | `/diversify` | **Diversification check.** Where you are lopsided, what is missing, what kinds of funds people research |
| 5 | `/stress-test` | **Stress test.** Recession, rates up, dollar falls, tech crash: rough impact per position |
| 6 | `/stock-deep-dive` | **Single-stock deep dive (PDF).** 2-3 pages on one company |
| 7 | `/catch-me-up` | **Catch me up.** Your week or month in 2 minutes |
| 8 | `/bull-vs-bear` | **Optimist vs. sceptic.** A fair debate on one position, then a neutral summary |
| 9 | `/money-calendar` | **Your money calendar.** 3 months of earnings, dividends, central bank meetings, data |
| 10 | `/dashboard` | **Your live dashboard.** Charts of your portfolio, readable on your phone |

### What each skill gives you (example output)

**1. `/portfolio-report`: your full portfolio report (PDF)**
A 3-5 page PDF file. **Page 1 is a summary:** total value, profit/loss, biggest position, a table with
every position (weight, performance, the most important news with date), the 3 things that matter most
right now, and the next key dates. **Then one section per position** with the same headings every time:
what it is, latest news (dated, with source), what happened in the past 12 months, key risks, chances,
outlook for next year. Ends with sources and "words explained".
*Example:* "Nvidia (NVDA), 21% of your portfolio. Latest news: ... (Reuters, 12 Dec 2026). Key risks: ..."

**2. `/portfolio-xray`: portfolio X-ray**
Small tables showing how your money is split by sector, country and currency. It also looks *inside* your
ETFs: if you own Apple and an S&P 500 ETF, it shows your real Apple share. Then concentration (top 1, top 3),
your 3 biggest risks in plain words (e.g. "62% of your money depends on US tech"), and a rough estimate of
what a 20% Nasdaq fall would do to each position and in total.

**3. `/valuation`: is it cheap or expensive?**
For one stock (`/valuation Nvidia`) or all your stocks: P/E, forward P/E, PEG, P/S and dividend yield,
each explained in one line, compared with the sector and the stock's own 5-year average. One table plus a
plain verdict like *"Looks expensive compared with its sector and its own history. Investors expect fast
profit growth."* Plus what these numbers can't tell you.

**4. `/diversify`: diversification check**
Compares your portfolio with the whole world stock market (MSCI ACWI) by sector, region and asset type.
Shows where you are lopsided and what is missing (e.g. "no healthcare, no Europe, no bonds"), and which
*kinds* of instruments people usually research to fill such gaps, e.g. "a broad world ETF" or "a
healthcare sector ETF", with what to check when researching (costs, size, overlap). It never says "buy X".

**5. `/stress-test`: stress test**
Four bad scenarios explained in plain words: recession, interest rates up, US dollar falls 10%, tech crash.
One table with a rough % move per position per scenario, the total in % and money, what would hold up
best, what would hurt most. Clearly labeled as rough estimates from past behaviour, not a forecast.

**6. `/stock-deep-dive`: single-stock deep dive (PDF)**
`/stock-deep-dive ASML` gives a 2-3 page PDF: "in 30 seconds" summary, the business, key numbers for 3
years, valuation vs sector, latest news, risks, the bull and bear case side by side, and what to watch next
(next earnings date and more).

**7. `/catch-me-up`: catch me up**
Didn't look for a week? Your portfolio's change in %, best and weakest position, the 3 news that mattered
most for *your* stocks and why, the market in one line, and what's coming in the next 1-2 weeks. Fits on one
phone screen. Say `/catch-me-up month` for the last month.

**8. `/bull-vs-bear`: optimist vs. sceptic**
Takes your biggest position (or the one you name) and runs a fair debate: the optimist's 3 strongest
arguments, the sceptic's 3 strongest arguments, each with numbers and sources, a short second round, then a
neutral summary: what the market is betting on and the one question that decides who is right.

**9. `/money-calendar`: your money calendar**
One table for the next 3 months, sorted by date: earnings dates of your stocks, dividends (ex-date, pay date,
amount), US and European central bank meetings, big data like inflation and jobs reports. Every row says
"confirmed" or "expected", with a source.

**10. `/dashboard`: your live dashboard**
A clean, phone-friendly dashboard (a fresh snapshot each time you run it): total value and profit/loss, a 3-line summary, a ring chart by sector,
a bar chart of how each position is doing, and a table. In the Claude app it opens right in the chat. Type
`/dashboard` again anytime to refresh it.

---

## Before you start

You need:

1. **A Claude account.** Hannah's guide uses the **Pro** plan. Skills are listed for Free, Pro, Max, Team
   and Enterprise plans ([Claude docs](https://claude.com/docs/skills/overview)).
2. **"Code execution and file creation" turned on.** Skills need it. On your computer: **Settings >
   Capabilities**, turn on **Code execution and file creation** (may be called "Create and edit files").
   Team/Enterprise: your admin must allow it.
3. **The eToro connector** (recommended): **Settings > Connectors**, search "eToro", **Connect**, log in on
   eToro's own page. Claude can only look, not trade. Without it, the skills ask you for your positions instead.
4. **A computer for the one-time install.** Installing works in claude.ai in the browser or in the Claude
   desktop app. After that, you can use the skills on your phone too.

---

## Install in the Claude app (web or desktop)

**Short version:** Customize > Plugins > Add > Add marketplace > paste `HanoStudios/claude-finance-skills`
> open "Finance Skills" > Add.

Step by step:

1. Open **[claude.ai](https://claude.ai)** in your browser (or the Claude desktop app) and log in.
2. Turn on skills (once): click your name or initials (bottom left) > **Settings** > **Capabilities** >
   switch on **Code execution and file creation**.
3. In the left sidebar, click **Customize**, then **Plugins**.
   (Desktop app: if the sidebar shows **Plugins** directly, click that.)
4. Click **Add**, then **Add marketplace**.
5. Paste this and confirm:
   ```
   HanoStudios/claude-finance-skills
   ```
6. **Finance Skills** (finance-skills) now appears in the list. Click it to see what it contains, then click **Add**.
7. Done! Open a **new chat**, type **/** and you'll see the skills, e.g. **portfolio-report**, marked with
   the plugin name "finance-skills".

Prefer having Claude walk you through it? Paste **Prompt B** from [INSTALL-PROMPT.md](INSTALL-PROMPT.md)
into a new chat. Claude can't click for you, but it guides you one step at a time and checks the result.

> Why can't Claude install it from a chat? The Claude app documents adding plugins and skills through the
> Customize page, not from a chat message. So this part is a few clicks, done once.
> Source: [Claude docs: Plugins](https://claude.com/docs/plugins/overview).

---

## Use it on your phone

1. Install once on a computer (above). Plugins are saved to your **Claude account**, so the skills are
   available in your chats on the web, the desktop app **and the phone app** ([Claude docs](https://claude.com/docs/plugins/overview)).
2. On your phone, open a chat (for example in your **My Finance Assistant** project) and type
   **/portfolio-report**. If your app doesn't show a menu when you type "/", just write it as a sentence:
   *"Run my portfolio-report skill."* Claude also picks the right skill by itself when you ask for it in
   your own words, e.g. *"Make me a PDF report of my whole portfolio."*
3. Files like the PDF report appear in the chat. Tap to open, share or save them.

---

## Install in Claude Code

Claude Code is Claude for the terminal. Here Claude **can** install everything for you.

**Easiest:** paste **Prompt A** from [INSTALL-PROMPT.md](INSTALL-PROMPT.md) into Claude Code. It runs the
commands below and tells you when it's done.

**Or type it yourself** inside Claude Code:

```
/plugin marketplace add HanoStudios/claude-finance-skills
/plugin install finance-skills@hano-finance
/reload-plugins
```

or in a normal terminal:

```
claude plugin marketplace add HanoStudios/claude-finance-skills
claude plugin install finance-skills@hano-finance
```

In Claude Code, plugin skills carry the plugin name in front: **`/finance-skills:portfolio-report`**.
You don't need to type all of it: type `/portfolio` and pick the skill from the menu. (In our test with
Claude Code 2.1.312, the short `/portfolio-report` worked too.)
([Claude Code docs: skills](https://code.claude.com/docs/en/skills),
[plugins](https://code.claude.com/docs/en/plugins/install))

Update later: `claude plugin update finance-skills@hano-finance`. Remove: `claude plugin uninstall finance-skills@hano-finance`.

Want the exact short names (`/portfolio-report`) without the prefix? Copy the folders from `skills/` into
`~/.claude/skills/` instead of installing the plugin. Personal skills don't get a prefix.

---

## Plan B: upload a ZIP file

Use this if "Add marketplace" is missing (for example, your company account has it switched off) or doesn't work.

**All 10 at once (recommended):**
1. Download [`finance-skills-all-in-one.zip`](https://github.com/HanoStudios/claude-finance-skills/raw/main/dist/finance-skills-all-in-one.zip).
   Don't unzip it.
2. Claude app: **Customize > Plugins > Add > Upload plugin**, choose the ZIP.

**Single skills:**
1. Download the skill you want from [`dist/skills/`](dist/skills), e.g. `portfolio-report.zip`.
2. Claude app: **Customize > Skills > Add > Upload skill** (if you don't see "Upload skill", use
   "Upload plugin"). Choose the ZIP. If you see an **Upload** button, click it. Make sure the skill is
   switched on.
3. Repeat for each skill you want.

Single skills uploaded this way have no plugin name in front: they show up in the "/" menu as just
`portfolio-report`.

---

## How to use the skills

Type **/** and the skill name, optionally followed by details. Claude does the rest.

| You type | What happens |
|---|---|
| `/portfolio-report` | Full PDF report of your whole portfolio |
| `/portfolio-xray` | X-ray of your portfolio |
| `/valuation` | Valuation table for all your stocks |
| `/valuation Microsoft` | Valuation of one stock (you don't need to own it) |
| `/diversify` | Diversification check |
| `/stress-test` | 4 scenarios for your portfolio |
| `/stock-deep-dive Siemens` | 2-3 page PDF on Siemens |
| `/catch-me-up` | Your last 7 days. `/catch-me-up month` for the last month |
| `/bull-vs-bear` | Debate on your biggest position. `/bull-vs-bear Tesla` for any other |
| `/money-calendar` | Your next 3 months |
| `/dashboard` | Your dashboard. Run it again to refresh |

Tips:
- **Use it in your "My Finance Assistant" project** from Hannah's guide, so Claude also knows your name,
  language and stock list.
- **German?** Just write in German, e.g. `/portfolio-report auf Deutsch`. The skills answer in your language.
- **If Claude asks to use eToro**, allow it (choose "always allow" if you can).
- **A report takes a few minutes.** Claude searches news for every position. Let it work.
- **Ask follow-up questions** in the same chat: "Explain the risk for Nvidia in simpler words."

---

## FAQ

**Is this free?**
Yes. The skills are free and open source (MIT license). You need your own Claude plan; skills run inside your
own Claude account.

**Can Claude buy or sell for me?**
No. The eToro connector is read-only, and every skill tells Claude to never place, change or close trades.

**Is this financial advice?**
No. The skills explain and summarise. They never say buy, sell or hold, and they give no price targets. You
decide.

**Do I need eToro?**
No, but it's easiest. Without the connector, Claude asks for your positions, or you upload a CSV/Excel
export or a screenshot of your portfolio.

**I typed "/" and see nothing.**
1. Check **Settings > Capabilities > Code execution and file creation** is on.
2. Check **Customize > Plugins**: "Finance Skills" is there and switched on.
3. Start a **new chat** (skills load at the start of a chat).
4. On the phone: write it as a sentence, e.g. "Run my portfolio-report skill."

**"Add marketplace" is missing.**
Your app may be older, or your company account may not allow it. Update the app, or use
[Plan B: upload a ZIP](#plan-b-upload-a-zip-file). On Team/Enterprise accounts, an owner decides whether
members can add their own plugins.

**I got the report as text, not as a PDF.**
Turn on **Code execution and file creation** in **Settings > Capabilities** and ask again: "Please make it a PDF."

**The numbers look different from my eToro app.**
Prices move and data can be delayed. Your eToro app is always the reference. Claude says when data is missing
or unclear. Tell Claude what looks off and it will re-check.

**Claude says it can't read my portfolio.**
Check **Settings > Connectors**: eToro should be "Connected". Reconnect it if needed. eToro says connectors
are not available for clients in the US, Australia or Singapore.

**Which skill should I try first?**
`/portfolio-report`. It gives the biggest "wow" and shows what the others can do.

**Can I change a skill?**
Yes. Each skill is a plain text file (`skills/<name>/SKILL.md`). Download, edit, and upload it as your own
skill (see Plan B).

**How do I update or remove it?**
Claude app: **Customize > Plugins > Finance Skills**: switch it off or remove it. Claude Code:
`claude plugin update finance-skills@hano-finance` or `claude plugin uninstall finance-skills@hano-finance`.

**Does it work in other languages?**
Yes. Write in your language and the answer follows. The PDF uses your language too.

---

## Safety and privacy

- **Read-only.** The skills only read your portfolio. eToro's connector can't trade, and the skills forbid it
  anyway.
- **No data goes to us.** The skills are just text instructions. They run inside *your* Claude account. Hano
  Studios and Hannah Investiert never see your portfolio, your chats or your files. There is no server, no
  tracking, no sign-up.
- **Web search** is done by Claude to find news. Only search terms (like company names) are sent to search,
  as with any Claude web search.
- **Never type passwords** into the chat. You only log in to eToro on eToro's own page.
- **Check before you act.** AI can make mistakes. Prices can be delayed. Check important numbers in your eToro
  app.
- **Read it yourself.** Skills from outside Claude's official directory are not reviewed by Anthropic. Ours
  are plain text: open any `SKILL.md` in the `skills/` folder to see exactly what Claude is told to do.
- **Not financial advice.** Information and education only. Investing carries risk; you can lose money.

---

## For the curious: what's inside

```
claude-finance-skills/
├── .claude-plugin/
│   ├── plugin.json            the plugin ("finance-skills")
│   └── marketplace.json       the marketplace ("hano-finance"), so "Add marketplace" works
├── skills/
│   ├── portfolio-report/      SKILL.md + templates/report-template.md + scripts/make_pdf.py
│   ├── portfolio-xray/        SKILL.md + reference/scenario-assumptions.md
│   ├── valuation/             SKILL.md
│   ├── diversify/             SKILL.md
│   ├── stress-test/           SKILL.md + reference/scenario-assumptions.md
│   ├── stock-deep-dive/       SKILL.md + scripts/make_pdf.py
│   ├── catch-me-up/           SKILL.md
│   ├── bull-vs-bear/          SKILL.md
│   ├── money-calendar/        SKILL.md
│   └── dashboard/             SKILL.md + templates/dashboard.html
├── dist/
│   ├── finance-skills-all-in-one.zip    all 10 as one plugin (Upload plugin)
│   └── skills/<name>.zip                one skill per ZIP (Upload skill)
├── tools/build_zips.py        rebuilds everything in dist/
├── tests/                     validator + a fake sample portfolio for testing
├── INSTALL-PROMPT.md          the copy-paste install prompts
└── README.md
```

For developers:
- Rebuild the ZIPs: `python3 tools/build_zips.py`
- Check everything: `python3 tests/validate.py` (add `--pdf` to also test the PDF helper, needs `reportlab`)
- Claude Code check: `claude plugin validate .`
- `tests/sample-portfolio.csv` is **made-up test data**, not a real portfolio.

---

## License

[MIT](LICENSE). Free to use, change and share.

*Hannah Investiert x Hano Studios*

This is information, not financial advice. You decide yourself. Investing involves risk, including the loss of
the money you invest.
