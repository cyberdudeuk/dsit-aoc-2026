# GitHub explained with OneDrive and SharePoint

[Back to the steps](../README.md#the-steps)

If you use OneDrive and SharePoint at work, you already know most of the ideas behind GitHub. It's the same idea of shared, versioned files, built for code.

| In GitHub | Is a bit like… in OneDrive and SharePoint | The difference that matters |
|---|---|---|
| **Repository** (repo) | A SharePoint site with its document library | A repo holds code and the full history of every change |
| **README** | The site's home page | It's a file (`README.md`), shown on the repo's front page |
| **Commit** | Saving a version, which you can see in **Version history** | Nothing saves automatically: you choose when to commit, and you write a note saying what changed |
| **Push** | OneDrive syncing your changes up to the cloud | You push when you're ready, not every few seconds |
| **Clone** | **Sync** a library to your own computer | You get the whole history too, not just the latest files |
| **Pull** | OneDrive bringing down other people's changes | You run it when you choose |
| **Branch** | Saving a copy of a document to try changes without touching the original | Git keeps track of how the copy and the original relate, and can merge them |
| **Pull request** | Sending a document for review and approval, with comments in the margin | Reviewers comment on exact lines, and merging applies the approved changes |
| **Issues** | A Planner board or a SharePoint list of tasks | Linked to the code: a commit can close an issue |
| **GitHub Actions** | A Power Automate flow that runs when a file changes | Here it runs your tests every time you push |
| **Codespaces** | Opening a file in the browser version of Office instead of the desktop app | A whole computer in your browser, with tools ready |
| **Public repository** | A sharing link set to "Anyone" | Anyone can read it, but only people you add can change it |
| **`.gitignore`** | Files you keep on your own machine and never upload | Git doesn't track those files at all, so they can't leak by accident |
| **Template repository** | A SharePoint site template | Press **Use this template** to get your own copy, with no link back |

## The two differences to remember

1. **Saving is deliberate.** OneDrive saves as you type. Git records a version only when you commit. That sounds like more work, but it gives you a clean history of meaningful steps, each with a note saying why.
2. **Public really means public.** A public repo is open to the whole internet, and its history keeps everything you ever committed. Check before you push: see [what not to commit](05-what-not-to-commit.md).
