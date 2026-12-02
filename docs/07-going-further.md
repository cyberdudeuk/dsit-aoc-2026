# Step 7: going further (optional)

[Back to the steps](../README.md#the-steps) · Previous: [Share and get help](06-share-and-get-help.md) · Next: [Review, approve and collaborate](08-review-and-collaborate.md)

These are the habits you'll use on real government repositories. Advent of Code is a safe place to practise them.

## Branches and pull requests

On a team, you rarely commit straight to `main`. You work on a branch and open a pull request (PR) so someone can review it.

```sh
git switch -c day05
# ...write and test your solution...
git add solutions/day05
git commit -m "Day 5 part 1"
git push -u origin day05
```

GitHub shows a **Compare & pull request** button. Open the PR, read your own changes on the **Files changed** tab, then press **Merge**. Afterwards, update your `main`:

```sh
git switch main
git pull
```

## Review each other's code

Pair up with someone from `#all-dsit-aoc`:

1. Add each other as collaborators: **Settings** → **Collaborators**.
2. Open a PR for each day and request your partner as a reviewer.
3. Leave comments on specific lines. Say what you liked as well as what you'd change.

## Track the days with issues and a project board

- Open one issue per day, such as `Day 6`, and close it from your commit message: `Day 6 part 2, closes #6`.
- Make a **Project** (the Projects tab) with To do, Doing and Done columns.

## Add more automatic checks

The workflow in `.github/workflows/tests.yml` runs your tests. You could add:

- a linter such as [Ruff](https://docs.astral.sh/ruff/), so the check fails on style problems;
- a timer that warns when a solution takes longer than 15 seconds, since Advent of Code says every puzzle can be solved within that.

Keep each action pinned to a full commit hash, as this template does. It stops a changed action from running in your repository without you knowing.

## Try another language

Make a folder per language (`python/`, `rust/`, `go/`) and give each its own job in the workflow. Many people pick one new language each December.

## Learn more

- [GitHub Skills](https://skills.github.com/): free, hands-on courses that run inside your own repository.
- [The GDS Way: use GitHub](https://gds-way.digital.cabinet-office.gov.uk/standards/source-code/use-github.html).
- [Service Manual: making source code open and reusable](https://www.gov.uk/service-manual/technology/making-source-code-open-and-reusable).
