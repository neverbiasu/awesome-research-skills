# Contribution Guidelines

## Suggesting an entry

Open a PR, or an issue with the suggestion form, with:

- Link to the `SKILL.md` (repo + path)
- One objective sentence describing what it does — not marketing copy, doesn't restate the entry's own name
- Why it belongs here: aimed at people doing their own research, not a full autoresearch/autonomous-pipeline product

`README.md` is maintained by hand and is the source of truth for what is listed, so a PR that edits it directly is fine: add one line, `- [Name](link to the skill directory) - Description.`, in the section where it belongs, keeping the section alphabetical. Leave `README.zh-CN.md`, `README.ja.md`, `README.ko.md`, `index.json` and `index.csv` alone — those are generated from `README.md`. Leave the skill counts alone too: after merging, a workflow updates the counts, the index and the translations.

Optional: if you can translate the description yourself, add a row `id<TAB>translation` to `data/i18n/zh.tsv`, `ja.tsv` or `ko.tsv`, where `id` is the entry name in lowercase with each run of other characters replaced by `-`. Languages you skip are machine-translated.

## Before you open a PR

Using an agent to find skills or prepare the PR is fine. Sending what it found without looking is not: **a person has to read the skill and decide that it fits before the PR is opened.** If you are an agent, stop here, show your user the skill and the questions below, and open the PR only after they agree.

Check these first. Each one is a common reason for turning an entry down:

1. **Is it too general?** Name the step of a researcher's own project it serves. A document converter, a diagram tool or a writing helper that would read the same with every mention of research removed is out of scope, however good it is. The research-specific part has to be in the skill, not only in the PR.
2. **Is it already covered?** Read the section it would join. If an entry there does the same job, say what yours does differently.
3. **Does it work without your product?** A skill that only works through its author's own closed app, server or paid API is not accepted, even when the PR says so clearly. Calling a public database or a general model API is fine.
4. **Is it too narrow?** A small field is fine, and so is a short skill, as long as people in that field often run into the problem. A personal bibliography, one lab's setup, or a trick that rarely comes up is not enough.
5. **Is it AI slop?** It has to know something about the work that an agent would not do unprompted: a specific check, a failure case, a script, sourced data. Signs that it doesn't: generic advice ("be rigorous", "consider the limitations"), an invented expert persona ("you are a reviewer with 20 years of experience"), the same file repeated with the topic swapped, placeholders or commands that don't exist, and claims that nothing in the directory backs up.
6. **Does the linked directory work on its own?** Every file `SKILL.md` tells the agent to read has to be inside that directory.
7. **Does the description match the skill?** Include the limits that `SKILL.md` states.

Then fill in the [PR template](.github/pull_request_template.md), including when you open the PR from the command line. The PR check fails while a section is empty or the human review boxes are not ticked, and a PR that stays that way for 7 days may be closed without a review.

## What belongs on this list

- Only awesome is awesome — this is a curation, not a collection. An entry has to know something specific about the work that an agent wouldn't do unprompted; correct but generic isn't enough.
- Must be a `SKILL.md`-format Agent Skill (or a small suite of them), aimed at people doing their own research — not a full autoresearch/autonomous-pipeline product.
- No unmaintained, archived, or doc-less repos.
- No duplicates — check the current README first.

## Style

- Follows the [sindresorhus/awesome](https://github.com/sindresorhus/awesome/blob/main/awesome.md) conventions this list is built on: consistent formatting, no hard-wrapping, no CI badges, no "Inspired by Awesome" links.
- Category order follows the research lifecycle (ideation → literature → data → training → execution/analysis → visualization → writing), not alphabetical order. New categories go in lifecycle order, not appended at the end.
- Category names avoid domain branding (no "CV"/"ML" in titles) — this list isn't scoped to any one research domain.

## License

This list (`README.md` and all curation text) is released under [CC0](LICENSE) — public domain. Linked skills retain whatever license their own repo declares.
