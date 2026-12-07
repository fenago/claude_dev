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
