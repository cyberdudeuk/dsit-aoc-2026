# DSIT Advent of Code 2026: code in the open

A step-by-step starter for people in DSIT and across government taking part in [Advent of Code 2026](https://adventofcode.com/2026). Join in on Slack in [`#all-dsit-aoc`](https://dsitaoc.slack.com/archives/C0837KX20P2), where the channel's **Handbook** tab has this guide in short.

**Prefer a web page?** The same guide, with a progress checklist: [cyberdudeuk.github.io/dsit-aoc-2026](https://cyberdudeuk.github.io/dsit-aoc-2026/).

Advent of Code is a set of small programming puzzles, one a day from 1 December until mid-December. You can use any language. New puzzles unlock at **5am UK time** (midnight US Eastern).

This repository does two jobs:

1. It's a **guide**: if you've never used GitHub, you'll have your own public repository with your solutions in it by the end of day 1.
2. It's a **template**: press **Use this template** and you get a ready-made repository with folders, tests, a safe `.gitignore` and automatic checks.

Coding in the open is how [government is asked to work](https://www.gov.uk/service-manual/technology/making-source-code-open-and-reusable). Advent of Code is a low-stakes way to practise it.

## Learn it. Do it. Prove it.

This guide is part of a wider push to make everyone in government, in every profession, confident with GitHub:

1. **Learn it:** [GitHub for ~~dummies~~ non-nerds](docs/00-github-for-non-nerds.md), click by click.
2. **Do it:** Advent of Code in the open, following the steps below.
3. **Prove it:** a free GitHub certification through Get Tech Certified, open until 31 December 2026. See [Prove it: get certified](docs/09-prove-it-get-certified.md), which also covers One Big Thing 2026 (AI in Action) and what GitHub can do for each profession.

## What DSIT AoC 2026 is

DSIT AoC 2026 is DSIT's own run of Advent of Code 2026. Everyone gets the same puzzles; DSIT adds a private leaderboard, a Slack channel and this guide.

- **Advent of Code** is made by Eric Wastl and has run every December since 2015. It's free. Since 2025 there have been 12 puzzles and no global leaderboard, only private ones.
- **DSIT's version** has had its own Slack and private leaderboard since at least December 2024. This year the DSIT Advent of Code Challenge runs **1 to 20 December**, with daily puzzles, the `#all-dsit-aoc` channel for spoiler-free chat, and an edible prize for the leaderboard winner. Daily links go up in Slack and in the directorate's Teams channel.
- **Why we're doing it**
  - *Purpose:* build coding and problem-solving confidence across DSIT, in a fun, low-pressure way.
  - *Aims:* make coding feel approachable for anyone, and make GitHub feel as ordinary as SharePoint.
  - *Goals:* more people coding in the open, and more people able to review and approve each other's work.
  - *Objectives:* by the end of December, everyone taking part has their own public repository, commits on the days they play, gets green ticks from the automatic checks, and has reviewed at least one pull request.
- **How it joins up with the [GitHub Repos Asset Catalogue](https://cyberdudeuk.github.io/github-repos-asset-catalogue/)**: the catalogue started as an inventory of the code our directorate keeps on GitHub, so it can be found, reused and looked after rather than built again. Both follow the same idea: [use GitHub](https://gds-way.digital.cabinet-office.gov.uk/standards/source-code/use-github.html) and [make new source code open](https://www.gov.uk/service-manual/service-standard/point-12-make-new-source-code-open). The catalogue shows what exists; AoC builds the skills to work with it.
- **AI is out for the puzzles.** AI coding assistants such as GitHub Copilot can explain code, suggest lines, write tests and review pull requests, and this year's One Big Thing, AI in Action, is about using tools like these at work. But Advent of Code's maker asks people not to use AI to solve the puzzles, and DSIT's welcome post asks the same. Solve each day yourself, turn off Copilot suggestions in your AoC repository while you do, and never paste puzzle text or your input into an AI tool. Once you've solved a day, using AI to explain another approach is a fair way to learn the tools.

## The steps

**New to all this?** Start with [GitHub for ~~dummies~~ non-nerds](docs/00-github-for-non-nerds.md): click by click, no commands.

Take them in order. Each takes 5 to 15 minutes. If you use OneDrive and SharePoint at work, [GitHub explained with OneDrive and SharePoint](docs/github-for-sharepoint-users.md) maps each idea to one you already know.

| Step | What you'll do | Guide |
|---|---|---|
| 1 | Get a GitHub account and make it safe | [Set up GitHub](docs/01-set-up-github.md) |
| 2 | Make your own repository from this template | [Create your repository](docs/02-create-your-repository.md) |
| 3 | Choose where to write code: in the browser or on your machine | [Choose where to code](docs/03-choose-where-to-code.md) |
| 4 | Solve a day: write, test, commit, push | [Your daily routine](docs/04-daily-routine.md) |
| 5 | Keep puzzle inputs and anything private out of your repository | [What not to commit](docs/05-what-not-to-commit.md) |
| 6 | Share your progress and help each other | [Share and get help](docs/06-share-and-get-help.md) |
| 7 | Optional: branches, pull requests and code review | [Going further](docs/07-going-further.md) |
| 8 | Review and approve others' work, and use GitHub to collaborate on more than code | [Review, approve and collaborate](docs/08-review-and-collaborate.md) |
| 9 | Optional: prove it with a free GitHub certification | [Prove it: get certified](docs/09-prove-it-get-certified.md) |

Stuck? Look at the [frequently asked questions](docs/faq.md), ask in `#all-dsit-aoc`, or [open a help request](https://github.com/cyberdudeuk/dsit-aoc-2026/issues/new/choose) on the guide's repository.

## Three rules that matter

- **Never commit your puzzle input or the puzzle text.** Advent of Code asks people not to share them, and this template's `.gitignore` keeps the `inputs/` folder out of git for you.
- **No secrets in code.** That covers your Advent of Code session cookie, tokens and passwords. Read [what not to commit](docs/05-what-not-to-commit.md).
- **Solve it yourself.** Advent of Code asks people not to use AI to solve the puzzles. Using it to explain an error or a GitHub feature is a different thing. Check what our leaderboard expects in `#all-dsit-aoc`.

## What's in the template

```text
inputs/            your puzzle inputs, kept out of git (see .gitignore)
solutions/day00/   a worked example of the layout: solution.py and test_solution.py
scripts/new_day.py makes the folder for a new day: python scripts/new_day.py 1
scripts/make_it_mine.py  run once in your copy: swaps this README for one about your solutions
.github/workflows/ runs your tests on every push, using the examples from the puzzle
.devcontainer/     sets up GitHub Codespaces so you can code in the browser
site/              the guide's web page (make_it_mine.py removes it from your copy)
```

The template uses Python because it's free, widely used in government and quick to start with. Use any language you like: keep the same `inputs/` and `solutions/dayNN/` layout and replace the test command in `.github/workflows/tests.yml`.

## How we'll know it helped

The guide tracks no one, so it counts things that need no tracking:

- **Copies made from the template.** Repositories created with **Use this template**, where their owners make them public.
- **Activity in `#all-dsit-aoc`.** Posts and solutions shared, counted by hand, not by a bot.
- **Certifications.** Numbers from the Get Tech Certified team, if they can share them.
- **The [three-question feedback form](https://github.com/cyberdudeuk/dsit-aoc-2026/issues/new?template=feedback.yml).** How far people got, and whether they'd use GitHub at work.

These are proxies. They show reach and intent, not skill.

## Effort and cost

- **For you:** about 30 minutes to get set up, then a few minutes a day on git on top of the puzzle.
- **Cost:** nothing. A personal GitHub account, public repositories, GitHub Actions on public repositories and the monthly Codespaces allowance for personal accounts are all free. Stop your codespace when you finish (step 3 explains how) and you'll stay well inside the allowance.
- **To keep this guide running:** one person checking it at the start of each December, plus answering help requests.

## Licence

The code is released under the [MIT licence](LICENSE). The guide text is © Crown copyright, released under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

Advent of Code is made by Eric Wastl. This is an independent community guide, not affiliated with Advent of Code, and it contains no puzzle text or inputs.
