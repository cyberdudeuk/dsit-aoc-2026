# Step 4: your daily routine

[Back to the steps](../README.md#the-steps) · Previous: [Choose where to code](03-choose-where-to-code.md) · Next: [What not to commit](05-what-not-to-commit.md)

This is the loop you'll repeat each day. The git part takes a couple of minutes.

## 4.1 Make the day's folder

In the terminal (in Codespaces or on your machine), run:

```sh
python scripts/new_day.py 1
```

That creates `solutions/day01/` with two files:

- `solution.py`: your code. `part1` and `part2` each take the puzzle input as text and return the answer.
- `test_solution.py`: tests that check your code against the puzzle's worked example.

## 4.2 Get your input

1. Open the day's puzzle on [adventofcode.com](https://adventofcode.com/2026) and sign in.
2. At the bottom of the puzzle, open **get your puzzle input**.
3. Copy all of it into a new file called `inputs/day01.txt`.

Git ignores the `inputs/` folder, so this file stays on your machine or codespace. See [what not to commit](05-what-not-to-commit.md) for why.

## 4.3 Test with the example first

Each puzzle includes a small worked example with its answer. Put the example and its expected answer in `test_solution.py`. Type the example in yourself: it's short, and puzzle text shouldn't be copied in wholesale. Then run:

```sh
python -m pytest solutions/day01
```

It fails until your code is right. That's the point: when it passes, you can trust your code on the real input.

## 4.4 Run on your real input

```sh
python solutions/day01/solution.py
```

It reads `inputs/day01.txt` and prints both answers. Paste them into the puzzle page.

## 4.5 Commit and push

A commit is a saved snapshot with a message. Pushing sends it to GitHub.

**In Codespaces or VS Code:** open the **Source Control** panel (the branching icon), type a message such as `Day 1 part 1`, press **Commit**, then **Sync changes**.

**In a terminal:**

```sh
git add solutions/day01
git commit -m "Day 1 part 1"
git push
```

Commit after each part, not just at the end. Small commits make your history readable, and you can always go back.

## 4.6 Check the green tick

Open the **Actions** tab. Your tests run on every push. A red cross means a test failed. Open it to see which one, fix it, and push again.

## Good commit messages

- Say what changed: `Day 3 part 2: handle overlapping ranges`.
- Keep the first line under about 70 characters.
- Write it for yourself next December.

Next: [What not to commit](05-what-not-to-commit.md)
