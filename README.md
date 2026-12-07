# gr-archive-api

A small message-archive service for the Global Relay Claude Code workshop.
It stores fake archived messages (email, chat, SMS, voice), applies retention
rules per channel, and lets compliance staff place legal holds. Every lab in
the workshop runs on this repo.

Everything runs on your laptop. No cloud accounts, no GitHub, no network.
All data is invented.

## Setup (5 minutes)

You need Python 3.11+, Git, VS Code, and Claude Code v2.1.277 or later.

```bash
cd gr-archive-api
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest
```

All tests should pass. To run the service:

```bash
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs to try the endpoints.

## What's in here

| Path | What it is |
|---|---|
| `app/main.py` | Routes: search, get message, retention policies, expired messages, legal holds |
| `app/services/` | Business logic: `search.py`, `retention.py`, `holds.py` |
| `app/db.py` | SQLite access (standard library only) |
| `app/pagination.py` | Shared paging helper |
| `data/archive.db` | ~500 fake messages; rebuild with `python -m data.seed` |
| `tests/` | pytest suite, runs on a fresh temp database every test |
| `tickets.md` | Your work queue for the labs (GR-101 to GR-107) |
| `planted/` | Three AI-written patches to review (Module 4) |
| `mcp_server/` | A read-only MCP server over `tickets.md` (Module 12) |
| `config/prod/` | Protected production settings: never edited by an agent |
| `.env`, `secrets/` | Dummy credentials: you will block Claude from reading these |

## House rules for this repo

These match Global Relay's rules for Claude Code:

1. Work on a local branch. Claude never pushes, force-pushes or touches a remote.
2. Commit messages follow `GR-<ticket>: <imperative summary>` (72 characters max),
   blank line, then the why.
3. A person approves every commit Claude drafts.
4. No edits under `config/prod/` by an agent.

## Student Kit

Slides and the lab guide for the course are in [Student Kit](Student%20Kit/):

1. [Session 1 slides](Student%20Kit/Slides/01%20-%20Session%201%20-%20Foundations%20and%20Codebase.pdf)
2. [Session 2 slides](Student%20Kit/Slides/02%20-%20Session%202%20-%20Shipping,%20Team%20Workflow%20and%20Governance.pdf)
3. [Lab Guide - Sessions 1 and 2 (PDF)](Student%20Kit/Lab%20Guides/01%20-%20Lab%20Guide%20-%20Sessions%201%20and%202.pdf)
4. [Lab Guide - Sessions 1 and 2 (Markdown, copy and paste)](Student%20Kit/Lab%20Guides/01%20-%20Lab%20Guide%20-%20Sessions%201%20and%202.md)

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
