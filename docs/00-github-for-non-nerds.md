# GitHub for ~~dummies~~ non-nerds

[Back to the steps](../README.md#the-steps)

This guide is click by click, with no commands to type and no jargon you haven't been told about. If you can use SharePoint, you can do this. It takes about 30 minutes, once.

**You'll need:** a web browser, an email address, your phone (for a sign-in code), and a cup of tea.

## You already have the skills

If you can…

- **ride a bike**, you can **learn git**. Wobbly at first, then it becomes automatic. The template is your stabilisers, and you never really forget.
- **follow a recipe**, you can **write code**. A program is a recipe: the ingredients are your input, the method is your code, and the dish is your answer.
- **write an Excel formula**, you can **program**. =SUM(A1:A10) takes inputs, does something to them and gives an answer. That's exactly what a function is.
- **press Save and look at Version history**, you can **commit**. A commit is a saved version with a note saying what changed.
- **use Track Changes and ask a colleague to review**, you can **open a pull request**. Changes that are proposed, discussed, approved, then merged.
- **keep a to-do list**, you can **use issues**. One item per job, ticked off when it's done. A commit can even tick it for you.
- **do a jigsaw, sudoku or crossword**, you can **solve the puzzles**. Break the problem into pieces, start with the edges, and check against the example.
- **write a clear email subject line**, you can **write a commit message**. Short, specific and useful to someone reading it months later.

## 1. Make your GitHub account (10 minutes)

1. Go to **github.com/signup**.
2. Type your email address, then press **Continue**.
3. Make up a password and press **Continue**.
4. Choose a username. It's public, so pick something you're happy for colleagues to see. Press **Continue**.
5. GitHub emails you a code. Type it in.
6. You're in. Now protect your account: click your picture (top right) → **Settings** → **Password and authentication** → **Enable two-factor authentication**, and follow the steps with an authenticator app on your phone.

## 2. Get your own copy of the starter kit (2 minutes)

Think of it as copying a SharePoint site template.

1. Go to **github.com/cyberdudeuk/dsit-aoc-2026**.
2. Press the green **Use this template** button, then **Create a new repository**.
3. In **Repository name**, type `advent-of-code-2026`.
4. Leave it on **Public**.
5. Press **Create repository**. That's your own project space now.

## 3. Open it in your browser, like Office on the web (3 minutes)

1. On your new repository's page, press the green **Code** button.
2. Choose the **Codespaces** tab, then **Create codespace on main**.
3. Wait about a minute. An editor opens in your browser, with your files listed on the left. Nothing is installed on your computer.

## 4. Do the day's puzzle (as long as you like)

1. Open **adventofcode.com/2026** in another tab, sign in (the GitHub option is easiest) and open today's puzzle.
2. Back in the editor, open the folder `solutions` → `day00` → `solution.py` to see an example of the layout.
3. Write your answer in a new day's folder. The [daily routine](04-daily-routine.md) shows the quickest way to make one.
4. Your puzzle input goes in the `inputs` folder. It stays on your side and is never shared, which is what Advent of Code asks.

## 5. Save your work, the git way (1 minute)

This is the one bit that's different from OneDrive: nothing is saved to GitHub until you say so.

1. On the far left of the editor, click the **Source Control** icon (it looks like a little branch with three dots).
2. In the **Message** box, type what you did, such as `Day 1 part 1`.
3. Press **Commit**. That's like saving a version, with a note.
4. Press **Sync Changes**. That's like OneDrive syncing it to the cloud.

## 6. Look for the green tick (30 seconds)

1. Go back to your repository's page on github.com.
2. Open the **Actions** tab.
3. A green tick means your tests passed. A red cross means something needs fixing: click it to see what. Asking in `#all-dsit-aoc` is always fine.

## 7. Switch off when you're done (10 seconds)

Press **Codespaces** in the bottom-left corner of the editor → **Stop current codespace**. It also stops by itself after 30 minutes of doing nothing.

## 8. Say hello

Post your repository link in `#all-dsit-aoc`. You're coding in the open now.

**Words you've just learned:** repository (your project space), commit (save a version), sync or push (send it to GitHub), Actions (automatic checks). There's more in [GitHub explained with OneDrive and SharePoint](github-for-sharepoint-users.md).
