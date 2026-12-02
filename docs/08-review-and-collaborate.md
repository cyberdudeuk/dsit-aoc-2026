# Step 8: review, approve and collaborate

[Back to the steps](../README.md#the-steps) · Previous: [Going further](07-going-further.md)

Advent of Code gets you comfortable with GitHub. This step is about the skills teams need most: **reviewing and approving other people's changes**, and using GitHub to work together on more than code.

## Why reviewers matter

On a government repository, nothing should reach `main` without a second pair of eyes. That's the same principle as clearance: a submission doesn't go to a minister until someone has checked it. Teams often get stuck because only one or two people can approve. Every new reviewer takes that pressure off.

You don't need to be a developer to review. Most reviews ask: is it clear, does it do what it says, is anything missing, and is anything here that shouldn't be public?

## Review a pull request, click by click (10 minutes)

Practise on a colleague's Advent of Code repository. Ask them to add you as a collaborator and request your review.

1. Open the pull request (the **Pull requests** tab, then its title).
2. Read the **Conversation** tab first: what is it for, and what does the author want checked?
3. Open **Files changed**. Red lines are being removed and green lines are being added. It's like Track Changes, side by side.
4. To comment on a line, hover over it and press the blue **+**. Write your comment and press **Start a review**. Comments wait until you finish, like writing notes in the margin before handing a document back.
5. Something small to fix? Press the **±** (suggestion) button and type the corrected line. The author can accept it with one click.
6. When you've finished, press **Review changes** (called **Submit review** in GitHub's newer view), top right, and choose one:
   - **Comment:** general thoughts, no decision.
   - **Approve:** it's good to go. This is your sign-off.
   - **Request changes:** it needs work before it can be merged.
7. Press **Submit review**.

**Good review habits:** say what's good as well as what to change; ask questions rather than give orders ("could this be clearer if…?"); keep to the change in front of you; and approve when it's good enough, not perfect.

## GitHub features, and what they're like at work

| GitHub feature | What it's like in our day-to-day work |
|---|---|
| **Pull request** | A document sent for clearance, with tracked changes and comments |
| **Approve** | Signing off a submission |
| **Request changes** | Sending a draft back with comments |
| **Required reviews and branch protection** | The rule that nothing goes out without clearance |
| **CODEOWNERS** | The named approver for each area, like the policy lead who has to sign off their section |
| **Issues** | A correspondence log or request tracker: each item has an owner, a thread and a status |
| **Labels** | Email categories or Planner tags |
| **Milestones** | A delivery date that a set of tasks is working towards |
| **Projects** | A Planner board, with To do, Doing and Done columns |
| **Discussions** | A Teams channel for questions and ideas that aren't tasks yet |
| **Releases** | Publishing a final version, like a document going live on GOV.UK |
| **Actions** | A Power Automate flow: automatic checks each time something changes |
| **History and blame** | Version history, showing who changed each line, when and why |
| **Mentions (`@name`)** | Tagging a colleague in a Teams message so they get notified |

## Collaborate on more than code

GitHub works for any work you'd like reviewed, versioned and open:

- **Guidance and standards:** draft them in Markdown, review them through pull requests, and publish them with GitHub Pages. This guide is written that way.
- **Glossaries, data dictionaries and code lists:** shared files in a public repo, where anyone can propose a change and the owner approves it.
- **Meeting notes and decision logs:** one file per meeting, with decisions linked to the issues they close.
- **Requests and feedback:** an issue form instead of an inbox, so every request is visible, labelled and tracked.
- **Team planning:** a Project board for the team's work, linked to the issues and pull requests behind each card.

## Done when

- [ ] You've reviewed a colleague's pull request and left at least one comment.
- [ ] You've approved, or asked for changes on, a pull request.
- [ ] You can name two things your team could run on GitHub besides code.
