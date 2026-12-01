# Step 5: what not to commit

[Back to the steps](../README.md#the-steps) · Previous: [Your daily routine](04-daily-routine.md) · Next: [Share and get help](06-share-and-get-help.md)

Coding in the open means anyone can read your repository, now and later. Anything you push stays in its history even if you delete it afterwards. So check before you push, not after.

## Never commit

| What | Why | What this template does |
|---|---|---|
| Your puzzle inputs (`inputs/*.txt`) | Advent of Code [asks people not to share them](https://adventofcode.com/2026/about) | `.gitignore` ignores `inputs/` |
| Puzzle text, copied in whole | Same reason: it's Advent of Code's work | Put a link to the puzzle in your code instead |
| Your Advent of Code session cookie | It signs anyone in as you | Never needed: you paste inputs in by hand |
| Tokens, passwords, keys | Same problem, for other accounts | `.gitignore` ignores `.env` files; GitHub's [push protection](https://docs.github.com/en/code-security/secret-scanning/push-protection-for-users) blocks many secrets |
| Anything from work | Not yours to publish, and it may be classified | Keep Advent of Code separate from work code |

## Check before you push

```sh
git status
```

This lists what will go into your next commit. If you see `inputs/` or a `.env` file there, stop.

## If something slips through

1. **A secret (cookie, token, password):** treat it as leaked. Revoke it first. For the Advent of Code cookie, sign out of adventofcode.com and back in. Only then remove it from the code. If it was a work credential, also tell your security team.
2. **A puzzle input:** delete the file, commit, and push. Removing it from the history takes more work. Ask in `#all-dsit-aoc` and someone can help.

## Automating input downloads

You don't need to: pasting takes seconds. If you do automate it, follow the [Advent of Code automation guidelines](https://www.reddit.com/r/adventofcode/wiki/faqs/automation):

- Download each input at most once, and cache it.
- Set a User-Agent that identifies you and your repository.
- Keep requests rare: never loop or retry against the site.
- Read the session cookie from an environment variable, never from a committed file.

Next: [Share and get help](06-share-and-get-help.md)
