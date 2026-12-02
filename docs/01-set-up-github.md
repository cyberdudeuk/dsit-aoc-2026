# Step 1: set up GitHub

[Back to the steps](../README.md#the-steps) · Next: [Create your repository](02-create-your-repository.md)

GitHub is a website that stores code and its history. Git is the tool that records that history. Think of it as SharePoint for code: [here's the comparison](github-for-sharepoint-users.md). You'll use GitHub in the browser for most of this guide.

## 1.1 Make an account (or use the one you have)

1. Go to [github.com/signup](https://github.com/signup).
2. Choose a username. Pick one you're happy to keep for years: it appears in every link to your work. Avoid putting your department or grade in it, since those change.
3. Use any email address you like to sign up. You can add your work email afterwards (step 1.3).

**One account or two?** GitHub [suggests one account for everything](https://docs.github.com/en/get-started/learning-about-github/types-of-github-accounts), with your work email added. Some departments prefer a separate work account, so check your department's guidance if you aren't sure. Either way works for Advent of Code.

## 1.2 Turn on two-factor authentication

This protects your account and anything you later contribute to government repositories. Many government GitHub organisations require it.

1. Open **Settings** → **Password and authentication**.
2. Under **Two-factor authentication**, choose **Enable**.
3. Use an authenticator app, or a passkey if your device supports one.
4. Save the recovery codes somewhere safe, such as a password manager, and not in a repository.

## 1.3 Keep your email address private

Every commit records an email address. GitHub can hide yours behind a private one.

1. Open **Settings** → **Emails**.
2. Add your work email if you want commits linked to it, and verify it.
3. Tick **Keep my email addresses private**.
4. Tick **Block command line pushes that expose my email**.

If you'll use git on your own machine (step 3), set it to use the private address GitHub shows on that page:

```sh
git config --global user.name "Your Name"
git config --global user.email "12345678+yourname@users.noreply.github.com"
```

## 1.4 Fill in your profile (optional)

A name and a short bio help colleagues recognise you. Keep it to what you'd put on a conference badge: no phone number and no home address.

## Done when

- [ ] You can sign in to GitHub.
- [ ] Two-factor authentication is on.
- [ ] Your email address is private.

Next: [Create your repository](02-create-your-repository.md)
