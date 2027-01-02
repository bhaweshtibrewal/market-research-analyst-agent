<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Market Research Analyst Agent: The market researcher that opens the source before you repeat the number. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Market Research Analyst: know your market from sources, not guesses

AI market research agent: an AI agent skill for any AI assistant or agent.

<h3>The market researcher that opens the source before you repeat the number.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.6" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/market-research-analyst-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: a tempting line about buyers switching tools, then who paid for it and why it is not used." width="100%"></picture></p>

</div>

**Market Research Analyst Agent** is a free, open-source AI agent skill. It answers research briefs with quoted, dated and strength-labelled facts, fact-checks claims and audits AI deep-research output before use. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The sentence behind the number</h3>

<img align="right" src="assets/row-1.svg" alt="The sentence behind the number: quoted from the worked example" width="470">

Each figure comes with the exact words it was read from and who published them.

<br clear="all">

<h3>Two markets, side by side</h3>

<img align="right" src="assets/row-2.svg" alt="Two markets, side by side: quoted from the worked example" width="470">

The same questions for each segment, so the choice rests on facts and not on who argued best.

<br clear="all">

<h3>A check on other AI research</h3>

<img align="right" src="assets/row-3.svg" alt="A check on other AI research: quoted from the worked example" width="470">

It treats a deep research report as leads and opens each link before you use any of it.

<br clear="all">

<h3>Competitors, from public pages only</h3>

<img align="right" src="assets/row-4.svg" alt="Competitors, from public pages only: quoted from the worked example" width="470">

It reads what any visitor can see and says which findings are a guess.

<br clear="all">

**What it won't do:** checking a whole article before it is published (use the [Fact Checker Agent](https://github.com/bhaweshtibrewal/fact-checker-agent)) or planning the market launch (use the [Go-to-Market Strategist Agent](https://github.com/bhaweshtibrewal/go-to-market-strategist-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The agent works like a market research analyst who treats every fact as unproven until its source is open. It:

1. Writes the brief first and splits the question into checkable sub-questions.
2. Opens every source, quotes the exact sentence and records the link and fetch date.
3. Labels each finding by strength and says what it can and cannot support.
4. Settles conflicts on the primary page and writes a report with a five-line answer.
5. Fact-checks single claims with a verdict and safe wording.
6. Audits AI deep-research reports before use and keeps a dated competitor register.
7. Sizes markets bottom-up and compares demand across candidate segments in one table.
8. Checks many quotes against their pages with a standard-library script.
9. **Public-page teardown.** Reads what any visitor sees: delivery headers, build hints, search and AI readiness, pricing unit, positioning and proof. Follows the robots rules, never logs in or unpacks code and labels every finding seen, from headers or inferred.

It never estimates a missing number, contacts people or buys data.

Evidence standards, a deep-research audit, research templates, a market sizing guide, a demand check and a worked
example are in `skills/market-research-analyst-agent/references/`. The quote check script is in `scripts/`.

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/market-research-analyst-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only market-research-analyst-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/market-research-analyst-agent.md`, or detects what it can from your project and asks at most 5 short questions with suggested
defaults. It looks for a source register and prior reports, then asks which markets are in scope and where the register should live. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/market-research-analyst-agent/SKILL.md` plus 7 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown plus one standard-library Python script. No background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Short, plain sentences.
- Open every source yourself. A search snippet or a summary is not a source.
- Quote the exact sentence behind every number. Record the URL and the date you fetched it.
- Prefer the primary source: the maker's own page, the regulator, the paper or the publisher's method note.
- Never estimate, infer or substitute a number you could not find. Write `[DATA NEEDED]` and say where it might be.
- When sources disagree, the original source wins. Counting how many agree proves nothing.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Research how teams in our category buy software today."
- "Is this stat in our landing page true?"
- "Build a competitor table with pricing units and entry prices."
- "Here is a deep-research report from another AI tool. Can we use it?"
- "Check the posting rules for these three communities before we launch there."
- "Which questions would a buyer ask an AI assistant about our category?"

## Example prompts

```text
Fact-check every number on our pricing page draft in site/pricing.md. Give a verdict and safe wording for each.

Here is a deep-research export in research/export.md. Audit its sources and tell me what we can actually use.

Build a competitor register for the five tools in competitors.txt with pricing unit and entry price, all from their own pages today.
We are choosing between three customer segments. Size each bottom-up and run the demand check.
Check every quote in research/quotes.jsonl against its page.

Tear down this competitor from its public pages: pricing unit, positioning, build hints and search readiness.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Market Research Analyst Agent is one folder in the open Agent Skills format (`skills/market-research-analyst-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/market-research-analyst-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install market-research-analyst-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/market-research-analyst-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only market-research-analyst-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/market-research-analyst-agent
mkdir -p ~/.agents/skills && cp -R market-research-analyst-agent/skills/market-research-analyst-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Market Research Analyst Agent?

Market Research Analyst Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It answers research briefs with quoted, dated and strength-labelled facts, fact-checks claims and audits AI deep-research output before use.

### Does Market Research Analyst Agent work with my AI assistant?

Yes. Market Research Analyst Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Market Research Analyst Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Market Research Analyst Agent installed?

Run `npx skills add bhaweshtibrewal/market-research-analyst-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Market Research Analyst Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install market-research-analyst-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/market-research-analyst-agent
/plugin install market-research-analyst-agent@market-research-analyst-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/market-research-analyst-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/market-research-analyst-agent
cp -R market-research-analyst-agent/skills/market-research-analyst-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/market-research-analyst-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/market-research-analyst-agent/SKILL.md          the workflow (Agent Skills format)
skills/market-research-analyst-agent/references/       playbooks, templates and checklists
skills/market-research-analyst-agent/scripts/          quote_check.py
tests/                            standard-library tests: python3 -I tests/run_all.py
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, tests, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/market-research-analyst-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/market-research-analyst-agent/issues/new?template=agent-got-it-wrong.yml&agent=Market%20Research%20Analyst%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/market-research-analyst-agent/edit/main/skills/market-research-analyst-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Market Research Analyst Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
