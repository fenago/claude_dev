# Bug reports (Module 8 lab)

Three bugs reported by compliance users. The test suite is green, so the
tests don't cover them yet. Pick one and use the debugging loop:

1. Reproduce it on your machine.
2. Write a failing test that shows it.
3. Ask Claude for the root cause and why the fix is right, not just a fix.
4. Fix it and watch the test go green.
5. Open a fresh Claude session (or a reviewer sub-agent) and have it review your fix.

---

## BUG-1: Search crashes on some queries
Reported by: London compliance desk

> "I searched for `+44` to find UK numbers and got an Internal Server Error.
> Same thing when I typed `(draft`. Normal words work fine."

Steps: `GET /search?q=%2B44` returns 500.

---

## BUG-2: Search results are missing messages
Reported by: Vancouver review team

> "The header says 48 results, but when I page through 10 at a time I only
> ever see 9 on a page, and some messages never show up at all."

Steps: `GET /search?q=release&page_size=10`, compare `total` with the number of results across pages.

---

## BUG-3: Messages from Vancouver expire early
Reported by: Records management

> "A one-day-retention test message sent at 8 PM Vancouver time on Jan 1
> showed as expired at 10 PM UTC on Jan 2. By our math it should live until
> 4 AM UTC on Jan 3."

Steps: call `is_expired("2020-01-01T20:00:00-08:00", 1, now)` with `now` = 2020-01-02 22:00 UTC. It returns `True`; it should be `False`.
