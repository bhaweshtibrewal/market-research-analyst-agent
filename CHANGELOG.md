# Changelog

All notable changes to Market research analyst are listed here. Versions follow semantic versioning.

## v0.5.6

- Fixed: a saved answer from `.crew/` won over an option that you typed in its short form. Typing the start of an option now counts the same as typing it in full.

## v0.5.5

Check your NOT FOUND and BROKEN rows again: a quote could stand on the page all the same.

- Fixed: `quote_check.py` reads at most 3 MB of a page. A quote behind that point was NOT FOUND. Such a row is now BLOCKED and says how much was read.
- Fixed: a page that names its letters only inside the page was read wrongly, so a quote with ü or a curly quote mark was NOT FOUND.
- Fixed: a page that is sent compressed without being asked was NOT FOUND. It is now unpacked. A kind the script does not know makes the row BLOCKED.
- Fixed: an address with a letter such as Ü or a space in it was BROKEN.
- Fixed: a hidden hyphen in a word, a special hyphen and the sign for three dots no longer make a quote NOT FOUND.
- Fixed: a profile saved by a Windows editor stopped the script with a crash.

## v0.5.4

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.3

- The page has a new title: "Market Research Analyst: know your market from sources, not guesses". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.2

Fixes to `quote_check.py`. If somebody else gave you the list of quotes, run it again.

- Fixed: a quote with a line break could print a row of its own that says FOUND. Each quote is one line now, without hidden characters and screen control codes.
- Fixed: a page that sends you on to another host was reported under the first address. The status now names the final host, for example `200 at other.example`. A redirect to an address inside your own network is not followed and is BROKEN.
- Fixed: a page with many comments or tags that never end could keep the check busy for an hour.
- Fixed: a page with an unknown charset or an address that cannot be read stopped the whole run, so later rows were not checked.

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
