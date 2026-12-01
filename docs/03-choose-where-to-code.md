# Step 3: choose where to code

[Back to the steps](../README.md#the-steps) · Previous: [Create your repository](02-create-your-repository.md) · Next: [Your daily routine](04-daily-routine.md)

Choose one option. You can switch later.

| | A. Codespaces (in the browser) | B. Your own machine |
|---|---|---|
| Install anything? | No | Git and Python (or your language) |
| Works on a locked-down work laptop? | Usually, if github.com isn't blocked | Only if you're allowed to install tools |
| Cost | Free within the monthly allowance for personal accounts | Free |
| Best for | Getting going today | People who already code locally |

## Option A: GitHub Codespaces

A codespace is a ready-made computer in the cloud with an editor (VS Code) in your browser. This template sets it up with Python and the tests ready to run.

1. In your repository, press **Code** → **Codespaces** → **Create codespace on main**.
2. Wait about a minute for it to build. You'll see an editor with your files on the left and a terminal at the bottom.
3. In the terminal, run:

   ```sh
   python -m pytest
   ```

   You should see the example tests pass.

**Stop it when you're done.** Codespaces count time while they run. Press **Codespaces** in the bottom-left corner → **Stop current codespace**, or manage them at [github.com/codespaces](https://github.com/codespaces). An idle codespace stops on its own after 30 minutes by default.

## Option B: your own machine

1. Install [Git](https://git-scm.com/downloads) and [Python 3.12 or later](https://www.python.org/downloads/). On a work laptop you may need your IT team's software centre.
2. Copy your repository to your machine. On your repository's page press **Code** → **HTTPS**, copy the address, then run:

   ```sh
   git clone https://github.com/your-username/advent-of-code-2026.git
   cd advent-of-code-2026
   python -m pip install pytest
   python -m pytest
   ```

3. The first time you push, git asks you to sign in. [GitHub CLI](https://cli.github.com/) (`gh auth login`) or Git Credential Manager handles this safely. Don't paste a token into a file.

## Done when

- [ ] You can open your repository in an editor.
- [ ] `python -m pytest` shows the example tests passing.

Next: [Your daily routine](04-daily-routine.md)
