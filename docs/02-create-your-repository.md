# Step 2: create your repository

[Back to the steps](../README.md#the-steps) · Previous: [Set up GitHub](01-set-up-github.md) · Next: [Choose where to code](03-choose-where-to-code.md)

A repository (repo) is a folder that keeps every version of its files. You'll make your own copy of this template, so you start with everything already in place.

## 2.1 Use the template

1. At the top of this repository's page, press **Use this template** → **Create a new repository**.
2. **Owner:** choose your own account.
3. **Repository name:** something like `advent-of-code-2026` or `aoc-2026`.
4. **Visibility:** choose **Public**. That's the point of coding in the open, and public repositories get free automatic checks.
5. Press **Create repository**.

You now own a repository at `github.com/your-username/advent-of-code-2026`. Nothing you do there affects anyone else.

## 2.2 Look around

- **Code tab:** your files. Click any of them to read it.
- **Commits** (the clock icon next to the latest commit): the history. You'll add a line to it every day.
- **Actions tab:** the automatic checks. A green tick means your tests passed.
- **Issues tab:** a to-do list. Some people open one issue per day and close it when they solve the puzzle.

## 2.3 Make it yours

Your copy starts with this guide's README and some files that only belong in the guide's repository. One command swaps them for a README about your solutions. It doesn't touch the guide in `docs/` or anything in `solutions/` or `inputs/`.

Open your repository in Codespaces or on your machine (step 3 explains how), then run:

```sh
python scripts/make_it_mine.py "Your Name" python
git add -A
git commit -m "Make it mine"
git push
```

Use your own name, and the language you plan to use. Open the **Actions** tab and watch the check run. It should go green.

**Prefer to start in the browser?** Open `README.md` in your repository, press the pencil icon (**Edit this file**), change the first heading to something like `# My Advent of Code 2026`, then press **Commit changes…**. You can run the command above later.

## Done when

- [ ] You have your own public repository made from the template.
- [ ] You've made it yours, with at least one commit.
- [ ] You've seen a green tick on the Actions tab.

Next: [Choose where to code](03-choose-where-to-code.md)
