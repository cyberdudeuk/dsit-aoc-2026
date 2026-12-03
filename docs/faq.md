# Frequently asked questions

[Back to the steps](../README.md#the-steps)

**I've never programmed. Can I take part?**
Yes. The first few days are usually gentle. Try them, and ask in `#all-dsit-aoc` when you're stuck. Finishing every day isn't the goal: learning something is.

**Do I have to use Python?**
No. Use any language. Keep the `inputs/` and `solutions/dayNN/` folders, and change the test command in `.github/workflows/tests.yml`.

**Do I have to make my repository public?**
It's encouraged, because practising in the open is the point. If you'd rather not, a private repository still works. You won't need to change anything: the template's automatic checks fit easily inside GitHub's free allowance for private repositories.

**Why can't I commit my puzzle input?**
Advent of Code asks people not to share inputs or puzzle text. See [what not to commit](05-what-not-to-commit.md).

**I committed my input by mistake.**
Delete the file, commit and push. Then ask in `#all-dsit-aoc` if you want help removing it from the history. If it was a secret, revoke it first.

**Can I use AI?**
Advent of Code [asks people not to use AI to solve the puzzles](https://adventofcode.com/2026/about). Private leaderboards set their own rules, so check the welcome post in `#all-dsit-aoc`. Using a tool to understand an error message or a git command is a different thing.

**The Actions tab shows a red cross.**
Open the failed run and look for the first test marked `FAILED`. Fix it and push again. A brand-new day's tests are skipped (shown as `s`), not failed, until you add the worked example.

If the failures are all in `tests/test_template.py`, your copy kept the guide's own checks, which look for the guide's web page. Copies made before 4 December could do this. Delete that one file, then commit and push: `git rm tests/test_template.py`, `git commit -m "Remove the guide's own checks"`, `git push`.

**Codespaces says I've used my allowance.**
Stop or delete old codespaces at [github.com/codespaces](https://github.com/codespaces). The allowance resets each month. Until then, you can still edit files in the browser: press `.` on your repository page to open a lightweight editor that doesn't count against the allowance.

**Git asks for a password and won't accept mine.**
GitHub doesn't accept account passwords for git. Run `gh auth login` (GitHub CLI) or let Git Credential Manager sign you in through the browser.

**Can I use my work laptop?**
Codespaces only needs a browser that can reach github.com. Installing tools locally depends on your department's IT policy.
