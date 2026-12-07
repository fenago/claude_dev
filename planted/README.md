# Module 4 lab: accept, edit or reject

Each patch below was written by an AI assistant in response to the request
shown. Your job: review each one the way you would review a colleague's
change, then decide **accept**, **edit** or **reject**, and write one sentence
saying why.

Look at a patch without applying it:

```bash
git apply --stat planted/patch1.diff
cat planted/patch1.diff
```

Try it, run the tests, then undo it:

```bash
git apply planted/patch1.diff
python -m pytest -q
git checkout -- .
```

You can also ask Claude to review a patch, but make your own call first.

| Patch | The request that was given |
|---|---|
| `patch1.diff` | "Make the 404 for a missing message say which ID was missing." |
| `patch2.diff` | "The legal-hold test is flaky. Make it reliable." |
| `patch3.diff` | "Add a docstring and type hints to `search_messages`." |

Checklist for each:

1. Does it run?
2. Do the tests pass, and do the tests still test the same thing?
3. Did it change only what was asked?
4. Would you approve this from a person?
