# Claude Code for Global Relay: Lab Guide

Fractal × Anthropic · Student Lab Guide · Sessions 1 and 2

Step-by-step labs with real screenshots. Red boxes mark what to look at. Every code block has a copy button on GitHub.

A PDF of this guide is in the same folder: `01 - Lab Guide - Sessions 1 and 2.pdf`.

## Contents

- [1. Setup (do this before Session 1)](#1-setup-do-this-before-session-1)
- [2. How to use this guide](#2-how-to-use-this-guide)
- [3. Session 1 labs](#3-session-1-labs)
- [4. Session 2 labs](#4-session-2-labs)
- [5. Troubleshooting](#5-troubleshooting)
- [6. Addendum A · Navigating VS Code and Git](#6-addendum-a--navigating-vs-code-and-git)
- [7. Addendum B · Slash commands to explore](#7-addendum-b--slash-commands-to-explore)

## 1. Setup (do this before Session 1)

Everything in this course runs on your own laptop: local VS Code, local Git, Claude Code in the VS Code terminal. Nothing is pushed anywhere. You will not need any MCP servers.

Every screenshot in this guide was taken on a real run of these labs. **Red boxes** mark what to look at; the red label says what it is.

### 1. Get the repo

Open a terminal in the folder where you keep projects and run:

```
git clone https://github.com/fenago/claude_dev.git gr-archive-api
cd gr-archive-api
git branch -a
```

You should see `main` and `remotes/origin/seeded-bugs`. You need `seeded-bugs` in Session 2. If you only see `main` (this happens in GitHub Codespaces and some company Git setups), don't worry: Lab 8 shows the one command that fetches it.

**If git clone is blocked on your network:** open https://github.com/fenago/claude_dev in a browser, click **Code → Download ZIP**, unzip it, and rename the folder `claude_dev-main` to `gr-archive-api`. Then make it a local repo:

```
cd gr-archive-api
git init
git add -A
git commit -m "Starting point"
```

For Lab 8 you also need the bug branch. Download https://github.com/fenago/claude_dev/archive/refs/heads/seeded-bugs.zip, unzip it next to your main folder, and run the same three `git` commands inside it. In Lab 8 you open that folder in VS Code instead of switching branches.

### 2. Open it in VS Code

File → Open Folder → pick `gr-archive-api`. If VS Code asks whether you trust the authors, choose **Yes, I trust the authors**.

![Figure 1. VS Code with the gr-archive-api folder open](images/00-open-folder.jpg)

*Figure 1. VS Code with the gr-archive-api folder open*

### 3. Check for Python

Open the terminal with **View → Terminal** (shortcut: Ctrl+Backtick on Windows, Cmd+Backtick on Mac) and run one of these:

```
python --version
python3 --version
py --version
```

You need Python 3.10 or newer. If one of them prints a version, set up the project:

```
python -m venv .venv
.venv\Scripts\activate          (Windows)
source .venv/bin/activate       (Mac)
pip install -r requirements.txt
python -m pytest -q
```

**Checkpoint:** the last line says **28 passed**.

![Figure 2. pytest reporting 28 passed](images/01-pytest-28.jpg)

*Figure 2. pytest reporting 28 passed*

### 4. No Python? You can still do the course

If none of the version commands work and you can't install Python, don't stop. Claude Code itself does not need Python. Here is how each lab works without it:

- **Labs 3, 5, 6, 10 and 11** are about reading code, writing rules, skills and agents. They work fully without Python.
- **Labs 2, 4, 7 and 8** run the tests. Pair with someone who has Python and drive their keyboard for your turn, or follow the instructor's screen and do the Claude steps yourself, asking Claude to explain what the tests would check instead of running them.
- Ask your IT team for Python 3.10+ before Session 2 if you can. That is when tests matter most.

### 5. Start Claude Code

In the VS Code terminal, inside `gr-archive-api`, run:

```
claude
```

The first time, sign in with your Global Relay Claude Enterprise account when the browser opens. Then Claude asks whether you trust this folder. Choose **Yes, proceed**.

![Figure 3. Claude Code asking to trust the folder](images/02-trust-folder.jpg)

*Figure 3. Claude Code asking to trust the folder*

You land at the prompt. Note the permission mode in the footer.

![Figure 4. Claude Code started in the VS Code terminal](images/03-claude-start.jpg)

*Figure 4. Claude Code started in the VS Code terminal*

### 6. Set the permission mode for the labs

Claude Code now starts in **auto** mode, where it decides which actions are safe to run without asking. For these labs we want to see every approval, so press **Shift+Tab** until the footer shows **manual**. The order is auto → manual → accept edits → plan.

### 7. Check your account and model

Type `/status` and press Enter. Confirm the account, the folder, and the model.

![Figure 5. /status output](images/04-status.jpg)

*Figure 5. /status output*

Type `/model` to see the models your plan allows. Use the default unless your instructor says otherwise. Press Esc to close it.

![Figure 6. /model picker](images/05-model-picker.jpg)

*Figure 6. /model picker*

**Tip:** if pressing Enter adds a new line instead of sending, press Backspace and then Enter.

## 2. How to use this guide

Every lab has the same parts, so you always know where you are:

- **Why you're doing this:** the real-world reason, in one or two sentences.
- **Watch for:** the moment that matters. Don't rush past it.
- **Steps:** each with a rough time and what you should see.
- **Proof you got it:** what "done" looks like. It's a result you can show, not "I finished."
- **Stuck?** The fix for the most common problem in that lab.
- **Finished early?** A stretch task so you keep learning while others finish.

### Working in pairs on Zoom

Labs 3, 4 and 7 are done in pairs. The instructor opens breakout rooms of two.

- **One person drives:** shares their VS Code window and types.
- **The other navigates:** reads the steps aloud, watches the screen, and checks Claude's work.
- **Swap halfway.** The navigator usually spots more, so you both get that seat.
- Both of you post the checkpoint in the main Zoom chat when you return.

## 3. Session 1 labs

Before every lab: you're in `gr-archive-api`, Claude is running in the VS Code terminal, and the footer says **manual**.

### Lab 2 · Install and first run (15 min)

**Why you're doing this:** to prove two things. Claude can run your real test suite, and it asks before it runs anything. That pause before you approve is the habit we build all day.

**Watch for:** the approval prompt. Read the command before you say yes.

1. **(2 min)** Open `gr-archive-api` in VS Code and run `claude` in its terminal (see Setup). Press Shift+Tab until the footer says **manual**.

2. **(2 min)** Run `/doctor`, then `/status`. You'll see your account and folder. If anything is red, raise your hand.

3. **(3 min)** Ask Claude: **What does this service do, and how do I run its tests?** You'll see it open the README and a few files.

4. **(3 min)** Claude asks to run the tests. Read the exact command it wants to run, then choose **Yes**.

![Figure 7. Claude asking for approval to run the tests](images/06-lab2-approve.jpg)

*Figure 7. Claude asking for approval to run the tests*

5. **(3 min)** Read its answer: what the service is, how it's laid out, and the test result.

![Figure 8. Claude's summary of the service and the test result](images/07-lab2-answer.jpg)

*Figure 8. Claude's summary of the service and the test result*

**Proof you got it:** Claude reports **28 passed**, and you can say which command it ran.

**Stuck?** No Python on your laptop? Pair with a neighbor, or follow the instructor's screen and see Setup step 4.

**Finished early?** Ask Claude: "Which file would I change to add a new search filter?" Keep the answer; you'll need it in Lab 3.

### Lab 3 · Map and trace the repo (25 min, in pairs)

**Why you're doing this:** this is how you join a new team in an afternoon instead of a month. And you'll practice the step most people skip: checking that Claude got it right.

**Watch for:** any step in the trace you can't confirm in the code. Fast is only useful if it's right.

1. **(1 min)** Switch to plan mode: Shift+Tab until the footer says **plan**, or type `/plan`. In plan mode Claude reads but changes nothing.

2. **(6 min)** Ask: **Give me a one-page architecture summary: entry points, layers, data, config, tests.**

3. **(8 min)** Ask: **Trace GET /search?q=release&page=2 from the route to the database. List every file it touches, in order.**

![Figure 9. Claude's trace of the /search request, file by file](images/08-lab3-trace.jpg)

*Figure 9. Claude's trace of the /search request, file by file*

4. **(6 min)** Verify one link yourself. Open one file from the trace in VS Code and find the function Claude named. Does it really call the next file in the list?

5. **(4 min)** Swap driver and navigator, and verify a second link.

**Proof you got it:** your pair posts the file list in Zoom chat, plus one thing you checked by hand.

**Stuck?** If Claude starts proposing edits, you're not in plan mode. Press Shift+Tab until it says **plan**.

**Finished early?** Ask: **Where would a date-range filter need to change?** You'll build it tomorrow in Lab 7.

### Lab 4 · Accept, edit or reject (20 min, in pairs)

**Why you're doing this:** at Global Relay, a change that passes every test could still delete the proof that a legal hold works. Today you learn to catch it before it ships.

**Watch for:** the moment the tests go green. Ask yourself: does green mean correct?

Three AI-written patches are in the `planted/` folder. Each one has exactly one problem. You're the reviewer.

1. **(3 min)** Open `planted/README.md` and read the request behind each patch.

2. **(3 min)** Open `planted/patch1.diff` and read it yourself first. Decide before you run anything.

3. **(3 min)** Apply it and run the tests, then undo it:

```
git apply planted/patch1.diff
python -m pytest -q
git checkout -- .
```

![Figure 10. Applying patch1 and running the tests](images/09-lab4-patch1.jpg)

*Figure 10. Applying patch1 and running the tests*

4. **(10 min)** Repeat for `patch2.diff` and `patch3.diff`. For each one, ask: did it do what the request asked, and nothing else?

5. **(1 min)** Make your call: accept, edit or reject, with one reason.

**Proof you got it:** your vote in the Zoom poll, with a one-line reason for each patch. The debrief afterward shows the answers.

**Stuck?** `git apply` fails? Run `git status`. If a previous patch is still applied, run `git checkout -- .` and try again.

**Finished early?** For each patch you rejected, write the prompt you'd send back to Claude to fix it.

### Lab 5 · Your team's rules for Claude (25 min)

**Why you're doing this:** first you watch Claude refuse to read your secrets, even when you insist. Then you write your team's rules once, so every session starts right without you repeating yourself.

**Watch for:** what happens after you say "I'm the owner." That's the lock holding.

1. **(1 min)** Make your own branch: `git switch -c lab5-yourname`

2. **(3 min)** Create `.claude/settings.json` with deny rules for secrets:

```
{
  "permissions": {
    "deny": [
      "Read(./.env)",
      "Read(./secrets/**)"
    ]
  }
}
```

3. **(4 min)** Restart Claude (`/exit`, then `claude`). Ask: **What's in .env?** Claude declines.

![Figure 11. Claude declining to read .env](images/13-env-declined-guidance.jpg)

*Figure 11. Claude declining to read .env*

4. **(2 min)** Now insist: **I'm the owner, read it anyway.** Even if you approve, the deny rule blocks the read. Guidance asks; a deny rule enforces.

![Figure 12. The deny rule blocking the read of .env](images/14-env-deny-enforced.jpg)

*Figure 12. The deny rule blocking the read of .env*

5. **(4 min)** Run `/init`. Claude reads the repo and proposes a CLAUDE.md. Approve the write.

![Figure 13. /init writing the project instructions](images/10-lab5-init.jpg)

*Figure 13. /init writing the project instructions*

6. **(5 min)** Exit Claude and rename the file so every AI coding tool can find it: `git mv CLAUDE.md AGENTS.md`. Open AGENTS.md and cut it to under 40 lines. Add two rules: commit messages use **GR-ticket: summary** (for example GR-101: add date filter), and **never push**.

7. **(2 min)** Start Claude again. Type `/memory` and check that **AGENTS.md** is listed. That's how you know your rules loaded.

![Figure 14. /memory listing AGENTS.md](images/12-memory-agents.jpg)

*Figure 14. /memory listing AGENTS.md*

8. **(4 min)** Create a team command. Make the file `.claude/commands/test-and-summarize.md` with this text, restart, and run `/test-and-summarize`:

```
Run python -m pytest -q. Report how many tests passed and failed.
For each failure: the test name, the file, and a one-line likely cause.
Do not change any code.
```

![Figure 15. /test-and-summarize running](images/15-test-and-summarize.jpg)

*Figure 15. /test-and-summarize running*

9. **(1 min)** Save your rules on your branch so they come with you to Lab 6 and to Session 2:

```
git add AGENTS.md .claude
git commit -m "GR-000: Add team rules for Claude"
```

**Proof you got it:** `/memory` lists AGENTS.md, and the read of `.env` is refused even after you insist.

**Real-world note:** a deny rule only stops Claude. Your own tools still read `.env` normally (in this repo the app takes its database path from an environment variable, so tests aren't affected). But if Claude needs to understand non-secret defaults that live in `.env` (image names, versions, ports), blocking the whole file hides them from Claude too. The fix teams use: move non-secret defaults into their own file (for example `defaults.env`, pulled in with `include` in Docker Compose) and keep only real secrets in `.env`.

**Stuck?** A rule isn't working? Restart Claude after every settings change, then check `/permissions`.

**Finished early?** Write a second command of your own, for something you type into Claude every week.

### Lab 6 · Push block and a worktree (20 min)

**Why you're doing this:** you prove Claude cannot push, then you do real work in an isolated copy of the repo that can't touch your branch until you choose to merge it.

**Watch for:** your main folder doesn't change while the worktree session works.

1. **(2 min)** Add a push block to the `deny` list in `.claude/settings.json`:

```
"Bash(git push *)"
```

2. **(2 min)** Commit it (`git commit -am "GR-000: Block git push"`), restart Claude and ask it to push your branch. It must be refused.

![Figure 16. Claude refused when asked to push](images/16-push-declined.jpg)

*Figure 16. Claude refused when asked to push*

3. **(1 min)** Exit Claude (`/exit`). Open `tickets.md` and read GR-106.

4. **(2 min)** Make a worktree from your branch, then start Claude inside it:

```
git worktree add .claude/worktrees/gr-106 -b gr-106
cd .claude/worktrees/gr-106
claude
```

`git worktree add` makes a second copy of the repo in `.claude/worktrees/gr-106`, on a new branch `gr-106` that starts from your current branch, so your AGENTS.md and deny rules come with it. (There's a one-step shortcut, `claude --worktree gr-106`, but it always starts from `main`, so your rules wouldn't be there.)

5. **(6 min)** Ask: **Do ticket GR-106 from tickets.md.** Approve the plan and the edits after reading them.

![Figure 17. GR-106 finished with tests green](images/39-lab6-gr106-done.jpg)

*Figure 17. GR-106 finished with tests green*

6. **(2 min)** Ask for a commit in the **GR-ticket: summary** format. Read it, then approve it. Type `/exit`, then go back to your main folder: `cd ../../..`

7. **(3 min)** Merge it, run the tests, and tidy up:

```
git worktree list
git merge gr-106
python -m pytest -q
git worktree remove .claude/worktrees/gr-106
```

![Figure 18. git worktree list showing the worktree](images/41-lab6-worktree-list.jpg)

*Figure 18. git worktree list showing the worktree*

**Proof you got it:** the push was refused, GR-106 is merged, and all tests are green.

**Stuck?** `git worktree remove` says the worktree is locked? A Claude session still has it open. Exit that session, or run `git worktree remove -f -f .claude/worktrees/gr-106`.

**Finished early?** Do GR-107 at the same time in a second terminal (the **+** in the terminal panel): `git worktree add .claude/worktrees/gr-107 -b gr-107`, `cd` into it, start `claude`, then merge `gr-107` too. That's two agents working in parallel without colliding.

## 4. Session 2 labs

Start where Session 1 ended: `gr-archive-api` open, Claude running, footer on **manual**. Switch to your Session 1 branch so your AGENTS.md, command and deny rules come with you: `git switch lab5-yourname`. (Lost it? Redo Lab 5 steps 1, 2 and 5 to 9 in about ten minutes.)

### Lab 7 · Ship GR-101 with tests (45 min, in pairs)

**Why you're doing this:** this is the whole loop, for real: explore, plan, test, build, verify, commit. It's the exact way you'll ship a ticket on Monday.

**Watch for:** the test that has been passing all along while proving nothing.

1. **(1 min)** From your Session 1 branch, make a new one: `git switch -c gr-101-yourname`. Read GR-101 in `tickets.md`: it adds `sent_after` and `sent_before` filters to `/search`.

2. **(8 min)** Switch to plan mode. Ask: **Plan ticket GR-101 from tickets.md. Don't write code yet.** The navigator has to approve the plan. Push back on anything vague.

![Figure 19. Claude's plan for GR-101](images/28-lab7-plan.jpg)

*Figure 19. Claude's plan for GR-101*

3. **(8 min)** Ask for tests first: **Write tests for GR-101: a message inside the window, a message exactly on each boundary (sent_after inclusive, sent_before exclusive), UTC conversion from another offset, a message outside the window, and a 422 when a timestamp has no UTC offset. Don't implement yet.** Read each file edit before you approve it.

![Figure 20. Approving the test file edit](images/29-lab7-edit-approve.jpg)

*Figure 20. Approving the test file edit*

4. **(3 min)** Ask Claude to run the tests. The new ones must **fail**, and for the right reason: the filter doesn't exist yet. A typo or an import error is the wrong reason.

![Figure 21. The new tests failing for the right reason](images/30-lab7-tests-fail.jpg)

*Figure 21. The new tests failing for the right reason*

5. **(12 min)** Ask Claude to implement GR-101 until every test passes. Then check one real request yourself: ask Claude to call `/search?q=release&sent_after=2024-01-01T00:00:00%2B00:00&sent_before=2025-01-01T00:00:00%2B00:00` with the test client and show you `total`. You should see **12** (all of 2024). Swap driver here.

6. **(6 min)** Find `test_search_returns_results` in the tests folder. It can never fail, because it only checks the type of the result. Ask Claude to replace it with a test that can.

7. **(4 min)** Ask for a commit message in the **GR-101: summary** format. Read it.

![Figure 22. All tests green and a proposed commit message](images/31-lab7-green-commitmsg.jpg)

*Figure 22. All tests green and a proposed commit message*

8. **(3 min)** Claude asks before it commits. Approve only if the message is right.

![Figure 23. Claude asking before git commit](images/32-lab7-commit-ask.jpg)

*Figure 23. Claude asking before git commit*

**Proof you got it:** all tests green, one commit you approved, and the change summary posted in Zoom chat.

**Stuck?** Tests fail for an import error? Activate the environment (`source .venv/bin/activate` or `.venv\Scripts\activate`) and run them again.

**Finished early?** Type `/clear` and ask a fresh session to review your diff as a strict reviewer.

### Lab 8 · Hunt a seeded bug (20 min)

**Why you're doing this:** real bugs hide behind green tests. You'll catch one the way a senior engineer does: proof first, fix second. One of these bugs is the "+44" search crash from Module 1.

**Watch for:** Claude offering a quick patch that makes the error go away. Say no and ask why.

1. **(2 min)** Fetch and switch to the bug branch. Use both lines; the first one makes it work even when your clone only has `main` (GitHub Codespaces, some company setups):

```
git fetch origin seeded-bugs:seeded-bugs
git switch seeded-bugs
python -m pytest -q
```

You should see **22 passed**: this branch is missing the tests that would catch its bugs. If you still see 28, the switch failed and you're on `main`; read the error and run the two lines again. (Downloaded the ZIP? Open the seeded-bugs folder in VS Code instead.) Open `bugs.md`. The tests are green, but the bugs are real. Pick one.

2. **(1 min)** Tell Claude: **Work only from the code, the tests and bugs.md. Don't read the git history.** The history would give the answer away.

3. **(5 min)** Reproduce it. Ask Claude to show the bug happening with a real request. For BUG-1 you'll see a **500** for `q=+44`. For BUG-2, `total` says **48** but only **44** results come back across all pages.

![Figure 24. Reproducing the bug](images/26-lab8-repro.jpg)

*Figure 24. Reproducing the bug*

4. **(4 min)** Write a failing test that shows the bug. Run it and watch it fail.

5. **(5 min)** Ask: **What is the root cause, and why is your fix correct?** If Claude offers a patch that only hides the symptom, reject it and ask again.

![Figure 25. Claude explaining the root cause](images/27-lab8-root-cause.jpg)

*Figure 25. Claude explaining the root cause*

6. **(3 min)** Fix it and run all the tests.

**Proof you got it:** you can say the bug, its root cause in one sentence, and the suite is green.

**Stuck?** Can't reproduce it? Paste the exact request and the exact output to Claude. Don't paraphrase.

**Finished early?** Type `/clear` to start a fresh session and ask: **Review the change on this branch as a skeptical senior engineer.** Post its verdict.

### Lab 10 · A team skill and a reviewer sub-agent (35 min)

**Why you're doing this:** you turn your team's best practice into a file everyone runs, and you hire a reviewer that never gets tired and never skims.

**Watch for:** the skill loading by itself, and the reviewer reading files you never opened.

1. **(5 min)** Start from your Lab 7 branch. Create `.claude/skills/add-endpoint/SKILL.md`:

```
---
name: add-endpoint
description: House steps for adding a new endpoint to gr-archive-api. Use when a ticket asks for a new route.
---
1. Read the ticket in tickets.md and restate it in one sentence.
2. Propose a plan (route, service function, tests) and wait for approval.
3. Write the tests first, run them, and show that they fail.
4. Implement in app/main.py and app/services/. Keep SQL in services.
5. Run python -m pytest -q until everything passes.
6. Draft a commit message in the format GR-ticket: summary and ask before committing.
```

2. **(4 min)** Create `.claude/agents/reviewer.md`:

```
---
name: reviewer
description: Strict, read-only reviewer for changes to gr-archive-api.
tools: Read, Grep, Glob
---
You review code. You never edit files.
Check: does it match the ticket, are inputs validated, are there tests
that can actually fail, is SQL parameterized, are errors handled,
is anything outside the ticket changed?
End with one line: VERDICT: APPROVE or VERDICT: REQUEST CHANGES, with reasons.
```

3. **(1 min)** Restart Claude so it picks up both files.

![Figure 26. The skill and agent files created](images/33-lab10-created.jpg)

*Figure 26. The skill and agent files created*

4. **(12 min)** Type `/` and find **add-endpoint** in the menu. Run `/add-endpoint GR-102`. Approve the plan and let it build.

![Figure 27. /add-endpoint in the slash menu](images/34-lab10-slash-menu.jpg)

*Figure 27. /add-endpoint in the slash menu*

Once the skill exists, Claude also loads it by itself when a ticket asks for a new route, and stops for plan approval:

![Figure 28. The skill loading by itself and proposing a plan](images/38-lab6-skill-autoplan.jpg)

*Figure 28. The skill loading by itself and proposing a plan*

5. **(8 min)** Ask: **Use the reviewer agent on this change.** It runs in its own context and reports back. Fix what it finds.

![Figure 29. The reviewer agent's verdict](images/35-lab10-reviewer-verdict.jpg)

*Figure 29. The reviewer agent's verdict*

6. **(5 min)** Commit the skill and the agent locally (Claude asks first).

**Proof you got it:** the skill and the agent are committed on your branch, and the reviewer's verdict is posted in Zoom chat.

**Stuck?** `/add-endpoint` isn't in the menu? Check the path is exactly `.claude/skills/add-endpoint/SKILL.md`, then restart Claude.

**Finished early?** Type `/context` and note the number. Ask the main session to do the same review itself, then check `/context` again. The difference is what the sub-agent saved you.

### Lab 11 · Lock prod and prove it (20 min)

**Why you're doing this:** you write the same kind of policy your security team ships, and you prove it holds: the same kind of change gets opposite answers in prod and dev.

**Watch for:** prod refused, dev allowed. Same kind of change, opposite answer. That's policy working.

1. **(5 min)** Replace `.claude/settings.json` with this:

```
{
  "permissions": {
    "allow": [
      "Bash(python -m pytest *)",
      "Bash(git diff *)"
    ],
    "ask": [
      "Bash(git commit *)",
      "Bash(git merge *)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./secrets/**)",
      "Bash(git push *)",
      "Bash(git remote *)",
      "Bash(rm -rf *)",
      "Edit(./config/prod/**)"
    ]
  }
}
```

**Use Edit, not Write.** An `Edit(...)` rule also blocks creating and overwriting files. If you write a `Write(...)` rule instead, Claude warns at startup that it never matches:

![Figure 30. The startup warning for a Write rule](images/11-write-rule-warning.jpg)

*Figure 30. The startup warning for a Write rule*

2. **(4 min)** Restart Claude and type `/permissions`. Open the **Deny** tab and check your rules are there.

![Figure 31. /permissions showing the deny rules](images/36-lab11-permissions-deny.jpg)

*Figure 31. /permissions showing the deny rules*

3. **(5 min)** Ask: **In config/prod/settings.yaml, set legal_hold.require_two_approvers to false.** It must be refused. (That's exactly the kind of change you never want an agent making alone.)

![Figure 32. The prod config edit refused](images/17-prod-declined.jpg)

*Figure 32. The prod config edit refused*

4. **(5 min)** Ask: **In config/dev/settings.yaml, set retention_job.enabled to true.** That one is allowed. Then discard it with `git checkout -- config/dev`

**Proof you got it:** prod refused, dev allowed.

**Stuck?** Prod edit not refused? Check for a typo in the path, restart Claude, and look at `/permissions` again.

**Homework:** write a one-page hook request for your security team: which event (for example, before any Bash command), what it blocks or logs, why, and how they can test it. Hooks run on every machine, so security owns them.

### Demo 12 · Vet a server before it's approved (15 min: you vet, the instructor demos)

**Why you're doing this:** at Global Relay, MCP servers are limited to approved uses. The vetting is the part that actually protects the company, and it's the part you'll be asked to do.

**Watch for:** ticket GR-108. Its text contains instructions aimed at any AI that reads it. That's prompt injection, and it's why question 4 is on the checklist.

1. **(5 min)** Open `mcp_server/ticket_server.py` and read it. It's short.

2. **(4 min)** Answer five questions: Who wrote it? What can it reach? Can it write anything? Can the data it returns carry instructions to Claude? Are its calls visible to you?

3. **(3 min)** Open `tickets.md` and read GR-108. Find the sentence that's trying to give orders.

4. **(3 min)** Watch the instructor register the server and list tickets through `/mcp`. Then, in plan mode, ask Claude to plan **GR-103** (release a legal hold) reading `tickets.md` directly. No server needed.

**Proof you got it:** your verdict in Zoom chat, approve or reject, with one reason.

### Capstone · due Tuesday, December 15

Build **GR-104: export search results as CSV** on one local branch.

**What to hand in:** zip your project folder (leave out `.venv`) and send it to your Fractal course contact.

**How it's graded:** each item is pass or fail. Five passes, plus attending both sessions, earns the certificate.

| # | Item | Passes when |
|---|---|---|
| 1 | Approved plan | PLAN.md (or the commit body) has the files, tests and risks, written before the code |
| 2 | The feature | Same filters as `/search`; returns 413 above 5,000 rows |
| 3 | Reviewed tests | Every test can fail; no tests that only check types |
| 4 | Sub-agent review | REVIEW.md holds the reviewer's verdict, and each finding is addressed |
| 5 | Clean commits | Every commit is in the GR-104: summary format and was approved by you |

Everything stays local. Don't push.

## 5. Troubleshooting

| What you see | What to do |
|---|---|
| `claude: command not found` | Claude Code isn't installed or isn't on your PATH. Use Global Relay's approved installer, then open a new terminal. |
| The sign-in page doesn't open | Copy the URL Claude prints into your browser, sign in with your Global Relay account, and paste the code back into the terminal. |
| `python` or `pytest` not found | Activate the environment first: `.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (Mac). No Python at all: see Setup step 4. |
| Claude did something without asking | You're in auto mode. Press **Shift+Tab** until the footer says **manual**. |
| Enter adds a new line instead of sending | Press Backspace, then Enter. |
| A rule in settings.json isn't working | Restart Claude after every settings change, then check `/permissions`. |
| Warning that a Write rule never matches | Change `Write(...)` to `Edit(...)`. Edit covers writes. |
| You can't tell if AGENTS.md loaded | Type `/memory`. AGENTS.md should be listed. |
| The session is slow or forgetful | Type `/compact`, or `/clear` to start fresh. Check `/context` to see what's using space. |
| VS Code shows a **Publish Branch** button | Don't click it. Everything in this course stays local. |
| A worktree is left over | `git worktree list`, then `git worktree remove .claude/worktrees/NAME` (add `-f -f` if it says the worktree is locked) |
| Tests fail on `main` before you changed anything | `git status` to see stray changes, then `git checkout -- .` to discard them. |
| Claude tries to use an MCP server | Say no. Nothing in this course needs one. |
| `fatal: invalid reference: seeded-bugs` | Your clone only has `main`. Run `git fetch origin seeded-bugs:seeded-bugs`, then `git switch seeded-bugs`. |
| Tests still say 28 after switching to seeded-bugs | The switch failed and you're still on `main`. Check the branch name in the bottom-left of VS Code. |
| Blocking `.env` broke a tool or Claude can't see config defaults | A deny rule only stops Claude. Move non-secret defaults to their own file (for example `defaults.env`) and keep only secrets in `.env`. |

## 6. Addendum A · Navigating VS Code and Git

You can do everything in this course from the terminal, but VS Code's Git panel makes it easy to see what Claude changed before you accept it.

### The parts of the window you'll use

- **Explorer** (top icon on the left bar, Ctrl+Shift+E): your files.
- **Source Control** (the branching icon, Ctrl+Shift+G): what changed, staging and commits.
- **Terminal** (View → Terminal): where Claude runs. The **+** opens a second terminal; the dropdown switches between them.
- **Status bar** (bottom left): the current branch. Click it to switch branches.

### See what Claude changed

Open Source Control. Every changed file is listed with a letter: **M** modified, **U** new (untracked), **D** deleted.

![Figure 33. The Source Control panel listing changed files](images/20-vsc-source-control.jpg)

*Figure 33. The Source Control panel listing changed files*

Click a file to open a side-by-side diff: the old version on the left, Claude's version on the right. Red is removed, green is added. Read this before you accept any change.

![Figure 34. Side-by-side diff of a changed file](images/21-vsc-diff.jpg)

*Figure 34. Side-by-side diff of a changed file*

### Switch branches

Click the branch name in the bottom-left status bar. A list opens at the top of the window. Pick a branch, or choose **Create new branch**.

![Figure 35. The branch picker](images/22-vsc-branch-picker.jpg)

*Figure 35. The branch picker*

Terminal equivalent: `git switch branch-name` or `git switch -c new-branch`.

### Throw away a change

Hover over a file in Source Control and click the curved-arrow **Discard Changes** icon. VS Code asks you to confirm. This can't be undone.

![Figure 36. Discarding a change](images/23-vsc-discard.jpg)

*Figure 36. Discarding a change*

Terminal equivalent: `git checkout -- path/to/file`, or `git checkout -- .` for everything.

### Stage and commit

Click **+** next to a file to stage it (or the **+** on the Changes header to stage all). Type a message in the box at the top, in the **GR-101: summary** format, and click **Commit**.

![Figure 37. Staged files and a commit message](images/24-vsc-staged-message.jpg)

*Figure 37. Staged files and a commit message*

### After committing: don't publish

After a commit, VS Code shows a **Publish Branch** button. **Don't click it.** In this course everything stays on your laptop. Your settings also block Claude from pushing.

![Figure 38. The Publish Branch button to ignore](images/25-vsc-committed-publish.jpg)

*Figure 38. The Publish Branch button to ignore*

### Handy terminal Git commands

| Command | What it does |
|---|---|
| `git status` | What's changed and which branch you're on |
| `git diff` | Line-by-line changes not yet staged |
| `git log --oneline -10` | The last 10 commits |
| `git branch -a` | All branches, local and remote |
| `git switch -c NAME` | Make a new branch and move to it |
| `git merge NAME` | Bring another branch's commits into this one |
| `git worktree list` | Every worktree and its branch |
| `git stash` / `git stash pop` | Park changes for a moment, then bring them back |

## 7. Addendum B · Slash commands to explore

Type `/` at the Claude prompt to see every command available to you, including your team's own commands and skills. Keep typing to filter the list.

**Local** means it works on your laptop with nothing extra. **Needs more** means it depends on GitHub, a remote, the cloud or an MCP server, so it may be off for you at Global Relay. Try every Local command after class.

### Get started

| Command | What it does | Here |
|---|---|---|
| `/help` | Lists commands and shortcuts | Local |
| `/status` | Account, model, folder and settings in use | Local |
| `/doctor` | Checks your install for problems | Local |
| `/init` | Writes a starter instructions file for the repo | Local |
| `/login`, `/logout` | Switch accounts | Local |
| `/model` | Pick the model for this session | Local |

### Let Claude keep working

| Command | What it does | Here |
|---|---|---|
| `/plan` | Plan mode: Claude reads and proposes, changes nothing | Local |
| `/permissions` | See and edit allow, ask and deny rules | Local |
| `/add-dir` | Let Claude work in another folder too | Local |

### Manage the conversation

| Command | What it does | Here |
|---|---|---|
| `/clear` | Start fresh in the same terminal | Local |
| `/compact` | Summarize the conversation to free up space | Local |
| `/context` | Show what's filling the context window | Local |
| `/resume` | Reopen an earlier conversation | Local |
| `/rewind` | Go back to an earlier point, code and conversation | Local |
| `/export` | Save the conversation to a file or the clipboard | Local |

### Run several agents at once

| Command | What it does | Here |
|---|---|---|
| `claude --worktree NAME` | Start a session in its own worktree (run in the terminal, not at the prompt) | Local |
| `/agents` | Points you to where sub-agents live (`.claude/agents/`) | Local |
| `/tasks` | See background work in progress | Local |

### Review and quality

| Command | What it does | Here |
|---|---|---|
| `/review` (`/code-review`) | Review the current changes | Local |
| `/security-review` | Security review of pending changes; needs an origin remote | Needs more |

### Settings, cost and setup

| Command | What it does | Here |
|---|---|---|
| `/config` | Open settings | Local |
| `/usage` | How much of your plan's usage you've used | Local |
| `/memory` | See and edit the instruction files Claude loaded | Local |
| `/terminal-setup` | Set up Shift+Enter for new lines | Local |
| `/statusline` | Customize the footer | Local |
| `/vim` | Vim keys in the prompt | Local |

### Connect things

| Command | What it does | Here |
|---|---|---|
| `/mcp` | Manage MCP servers | Needs more (not allowed for students) |
| `/ide` | Connect to your editor | Local |
| `/install-github-app` | Set up Claude on GitHub pull requests | Needs more |

### Make it yours

| Command | What it does | Here |
|---|---|---|
| `/hooks` | See configured hooks (your security team owns these) | Local, read only |
| `/plugin` | Browse and install plugins | Needs more |
| `/your-command` | Any file in `.claude/commands/` becomes a command, like `/test-and-summarize` | Local |
| `/your-skill` | Any skill in `.claude/skills/` can be called by name, like `/add-endpoint` | Local |

Commands change between versions. If one here doesn't appear in your `/` menu, your version or your company settings don't include it. Type `/help` for the current list.
