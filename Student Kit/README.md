# Student Kit: Claude Code for Global Relay

Everything you need for the two-session Claude Code course (Fractal × Anthropic).

## Slides
1. [Session 1 - Foundations and Codebase](Slides/01%20-%20Session%201%20-%20Foundations%20and%20Codebase.pdf) (52 slides)
2. [Session 2 - Shipping, Team Workflow and Governance](Slides/02%20-%20Session%202%20-%20Shipping,%20Team%20Workflow%20and%20Governance.pdf) (41 slides)

## Lab Guides
1. [Lab Guide - Sessions 1 and 2](Lab%20Guides/01%20-%20Lab%20Guide%20-%20Sessions%201%20and%202.pdf): setup, how to work in pairs, Labs 2 to 11 (each with why, what to watch for, proof, stuck tips and stretch tasks), Demo 12, the capstone with its rubric, troubleshooting, and two addendums. Every screenshot is numbered and marked with red boxes.

2. [Lab Guide (Markdown, for copy and paste)](Lab%20Guides/01%20-%20Lab%20Guide%20-%20Sessions%201%20and%202.md): the same guide; open it on GitHub to copy any command with one click.

## The lab repo
```
git clone https://github.com/fenago/claude_dev.git gr-archive-api
```
Can't clone? Open https://github.com/fenago/claude_dev, click **Code → Download ZIP**, and follow Setup in the lab guide.

## Optional: run it in VS Code for the web (GitHub Codespaces)

The course is built for your own local VS Code. If you'd like to try it in the browser instead (this is how the instructor runs the demos), here's how. Check your company's policy first: a Codespace runs in GitHub's cloud, not on your laptop.

1. Sign in to GitHub with your own account.
2. Open https://codespaces.new/fenago/claude_dev, or on the repo page click **Code → Codespaces → Create codespace on main**.
3. Wait a minute or two. VS Code opens in your browser with the repo already loaded.
4. Open the terminal (**View → Terminal**) and set up Python and the tests. Python is already installed in a Codespace:

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
```

You should see **28 passed**.

5. Install Claude Code and start it:

```
npm install -g @anthropic-ai/claude-code
claude
```

6. Sign in with your Global Relay Claude account. In a Codespace the browser can't hand the sign-in back automatically, so the sign-in page shows a code. Copy it and paste it into the terminal where Claude is waiting.
7. Follow the lab guide as written. For Lab 8, a Codespace only starts with `main`, so fetch the bug branch first:

```
git fetch origin seeded-bugs:seeded-bugs
git switch seeded-bugs
python -m pytest -q
```

You should see **22 passed** on `seeded-bugs` (28 on `main`).

**When you're done:**

- Go to https://github.com/codespaces, click **…** next to your Codespace, and choose **Stop codespace**. It keeps your work, and a stopped Codespace stops using your free monthly hours.
- Don't push. Everything in this course stays in your own copy.
