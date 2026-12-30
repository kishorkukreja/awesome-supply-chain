# Vision

Awesome Supply Chain is a curated collection of things you can use to solve supply chain problems: AI agent skills, open-source code, datasets, libraries and research.

It is for three groups:

- **Practitioners** in planning, procurement, logistics, warehousing and manufacturing who want a tool or method they can try this week.
- **Developers and analysts** building supply chain software, models or agents.
- **Researchers and students** looking for papers and data to build on.

A short list of useful entries is worth more than a long list nobody trusts. An entry earns its place by helping one of these readers do supply chain work.

## What belongs

| Type | Where it goes | What it needs |
| --- | --- | --- |
| **Agent skill** | `skills/` | One supply chain problem, `SKILL.md` with YAML frontmatter, and working Python code, or a clear method when the skill does not need code. It does not repeat an existing skill. |
| **Open-source tool or implementation** | `implementations/` | A public repository with a license, a README that explains how to run it, and code that does what the entry says. |
| **Dataset or benchmark** | `implementations/`, under Public Datasets and Benchmarks | Free to download, with a license, its sources and the date it was collected. |
| **Library** | `libraries/` | Installation instructions and a supply chain use case. |
| **Research paper** | The matching page in `verticals/` or `general-research/` | Title, authors, venue, year and a DOI or link. Preferably 2020 or later. |
| **Bot or agent** | Grok Bots section of the main README | Free to use, built for a supply chain job, and clear about where its information comes from. Open an issue first. |

General-purpose tools such as solvers, forecasting packages and simulation frameworks belong when the entry says what supply chain work they are used for.

Narrow tools are welcome. A calculator for one freight rule or one customs form can be more useful than a broad platform.

## What does not belong

1. **Products you can only buy or sign up for.** This covers paid software, free trials, lead forms, and links to a company homepage. A company may submit something open that it maintains, such as a repository or dataset.
2. **Open repositories that are only a wrapper for a closed service.** If the useful part only works through the submitter's own API or hosted server, it does not belong. An optional hosted demo is fine, and so is running on a general AI platform such as Claude, Codex or Grok.
3. **Anything outside supply chain.** General AI, finance, crypto or marketing tools do not qualify because a supply chain team could use them.
4. **Duplicates.** If a listed entry already does the job, explain in the pull request what yours does better or differently.
5. **Work that cannot be checked.** This covers empty or broken repositories, data with no source, and claims the linked page does not support.
6. **Retracted papers**, and articles whose main purpose is to sell something.
7. **Promotional wording.** Say what the entry does. Leave out "best", "leading" and "revolutionary".

Some `verticals/` and `libraries/` pages name commercial products to describe the market. Those lists are background, and we are not adding to them.

## Rules, rates and compliance

Tariffs, taxes, freight classes and regulations change. An entry that covers them must:

- link to the official source
- show the date the information was last checked
- avoid presenting itself as legal, tax or customs advice

An entry that has gone out of date may be removed.

## Submitting your own work

You can submit something you built. Say so in the pull request.

- Send one entry per pull request. A set of closely related repositories counts as one entry.
- Follow the format of the entries around it, and keep the description to a few factual sentences.
- Link to the repository or dataset first. A hosted version can be a second link.
- Do not add tracking links, referral links or links to unrelated pages on your site.

## Before you open a pull request

Ask yourself:

1. Which supply chain task does this help with, and who does that task?
2. Can a reader use it today without paying or talking to sales?
3. Can a reader check that it works, or see where the data came from?
4. Is it different from what is already listed?

If any answer is no or unclear, open an issue and ask first.

## How decisions are made

The maintainer decides what is included. Meeting these rules does not guarantee a place, and entries can be removed when they break, go stale or are replaced by something better. Being listed is not an endorsement.

If you think a rule here is wrong, open an issue.
