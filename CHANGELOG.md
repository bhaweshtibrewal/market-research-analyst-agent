# Changelog

All notable changes to Market research analyst are listed here. Versions follow semantic versioning.

## v0.5.1

Fixes to `quote_check.py`.

- Fixed: a quote was reported NOT FOUND when the page had a link or bold text right before a comma or full stop.
- Fixed: part of a word counted as a match, so "the" was found inside "there". Only whole words match now.
- Fixed: a quote that held only a tag was reported FOUND, and so was text inside an HTML comment.
- Fixed: a line that is a list crashed the run. It is now a BROKEN row.
- Fixed: an empty or missing file passed or crashed. Both are now exit 2 with one line.

## v0.5.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.4.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.3.0

- Added `references/open-source-scan.md`: scanning popular open source projects for ones worth using.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `market-research-analyst-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
