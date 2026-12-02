# Engineering assessment — Rekah Ledger

A small donation ledger: campaigns, pledges, and disbursements. You will work on a
scenario that resembles our real work, not a puzzle.

**Time budget: 60–90 minutes.** Do not over-engineer. We would rather see a clear
decision than a complete feature.

---

## AI policy — read this first

**AI tools are allowed and expected.** Use whatever assistant you normally use.

In your pull request, add a short **Tools used** section: which tools, and what you
used them for (scaffolding, debugging, tests, nothing). You will not be penalised for
using AI. You will be assessed on whether you verified what it gave you.

> You may use AI assistants and documentation during this exercise. After you submit,
> we will ask you to walk us through your solution and make a small change live.
> Please do not get help from another person.

---

## Pick your track

| Track | Modules | Time |
|---|---|---|
| Junior Developer | A + extend a feature | 60 min |
| Mid Developer | A + B + D | 80 min |
| Senior / Engineering Lead | A + B + C | 90 min |
| Forward Deployed Engineer | A + C + F | 80 min |
| Product Engineer | A + C + D + E | 90 min |
| QA | A + D + B | 70 min |
| DevOps | A (infra) + G | 60 min |
| Data | A (pipeline) + D | 60 min |

Every technical track includes **Module A**.

| Module | File |
|---|---|
| A — debug a failing scenario | [tasks/A_debug.md](tasks/A_debug.md) |
| B — review a pull request | [tasks/B_review.md](tasks/B_review.md) |
| C — triage an ambiguous request | [tasks/C_triage.md](tasks/C_triage.md) |
| D — verify a patch that passes | [tasks/D_verify.md](tasks/D_verify.md) |
| E — direct the machine | [tasks/E_ai.md](tasks/E_ai.md) |
| F — client status memo | [tasks/F_memo.md](tasks/F_memo.md) |
| G — incident | [tasks/G_incident.md](tasks/G_incident.md) |

---

## How you will be assessed

We read your diff, not the boilerplate, and we look at six things: **judgment and
decomposition**, **debugging**, **verification**, **code quality and review**,
**communication**, and **how you directed and checked the AI you used**. Weighting
differs by track.

After you submit, a 30-minute conversation: you explain your work, we change one
constraint live, and we ask why.

---

## Getting started

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py            # http://localhost:5001
python -m pytest -q      # one test fails — that is Module A
```

Database: SQLite by default. Set `DATABASE_URL` to use Postgres
(`docker compose up -d` starts one).

---

## Submitting

1. Fork this repo (or branch from `main` if you were given access).
2. Commit your work with meaningful messages.
3. Open a pull request to `main` containing:
   - the track you chose,
   - a **Tools used** section,
   - how to run and test your change,
   - decisions you made and anything you deliberately did not do.
4. Send us the PR link.
