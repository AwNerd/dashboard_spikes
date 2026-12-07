# CLAUDE.md — dashboard-spikes

## What this repo is

Throwaway auth spikes for a personal Mac dashboard (Canvas + Gradescope deadlines, Gmail triage).
Each spike answers one question: **can we authenticate to this source and get one real response back?**

This is NOT the real app. Do not build connectors, a schema, a database, a UI, or abstractions.
The output of this repo is: (1) a filled-in Results table in `README.md`, (2) scrubbed fixtures in `fixtures/scrubbed/`.

The user is Andrew. Talk to him like a senior engineer: direct, concise, no filler.

## Hard rules

- **Never read, print, log or echo secrets.** Do not `cat` `.env`, `credentials.json` or `token.json`. Do not print tokens, passwords or full auth headers. Code reads them; you don't.
- **Never ask Andrew for a password, token or 2FA code in chat.** If a step needs one, hand him the command to run in his own terminal.
- **No browser or interactive steps from you.** OAuth consent, `getpass` prompts and token creation on bCourses are Andrew's. Write the code, then hand off (see "Handoffs").
- **Gradescope is scraped. Be gentle.** At most a handful of requests per run, no loops over every course or assignment, no retries in a tight loop.
- **Don't commit or move anything from `fixtures/raw/`.** It's real personal data and gitignored for a reason.
- **Minimal code.** Fill in the TODOs in the existing spike files. No new modules, classes, CLIs, config systems, logging frameworks or tests. Don't add dependencies beyond `requirements.txt` without asking.
- **Don't change the pass criteria or fallbacks** in `README.md`. If reality differs, record it in the Results table and tell Andrew.

## Setup (assume done; verify, don't redo)

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

If `.venv` doesn't exist, tell Andrew to run the setup block in `README.md`.
Run spikes from the repo root as modules: `python -m spikes.<name>`.

## Order of work

### 1. Canvas (`spikes/canvas_spike.py`) — you can run this one

1. Implement TODOs 1–5. Use a `requests.Session` with a Bearer header; follow `resp.links["next"]` for pagination.
2. Check that `CANVAS_TOKEN` is set **without printing it**: `python -c "import os; from dotenv import load_dotenv; load_dotenv(); print(bool(os.getenv('CANVAS_TOKEN')))"`.
   - `False` → stop and hand off: Andrew needs to create a token on bCourses (Account → Settings → New Access Token). If there's no such button, the spike **fails** and the fallback is the ICS feed. Record that.
3. Run it. On 401, report it. Don't try other auth schemes.
4. Answer in the Results table: Do Gradescope-linked assignments appear in planner items? Are due dates UTC with `Z`? What does the `submissions` field look like?

### 2. Gradescope (`spikes/gradescope_spike.py`) — Andrew runs this one

1. Implement TODOs 1–4. Keep the `getpass` prompt; never replace it with an env var or a hardcoded value.
2. `gradescopeapi` returns objects; convert with `vars()` (or a 3-line helper) before `save_fixture`.
3. Verify it compiles (`python -m py_compile spikes/gradescope_spike.py`), then hand off: Andrew runs `python -m spikes.gradescope_spike` in his own terminal and pastes back the non-secret output.
4. If login fails and he uses CalNet SSO: the fallback is resetting his password on gradescope.com with his Berkeley email. Tell him, don't attempt workarounds.
5. Answer in the Results table: Are dates timezone-aware? If naive, which timezone? Do titles match Canvas for courses that use both?

### 3. Gmail (`spikes/gmail_spike.py`) — Andrew runs this one

1. Implement `get_creds()` (standard installed-app flow, as described in the TODO) and TODOs 2–5. Use `format="metadata"` only; never fetch message bodies (`format="full"` or `"raw"`).
2. Check `credentials.json` exists (`test -f credentials.json && echo yes`); don't open it. If it's missing, hand off the GCP setup steps from the file's docstring.
3. Hand off: Andrew runs `python -m spikes.gmail_spike`, signs in with his **Berkeley** account in the browser, and pastes back the output.
4. "Access blocked: admin has restricted this app" → the spike **fails** for Berkeley. Record it. The fallback is forwarding to a personal Gmail and spiking that account instead (same code, sign in with the other account after deleting `token.json`).
5. Answer in the Results table: Which address is authed? Is the last-message sender easy to get from metadata headers?

## Handoffs

When a step needs Andrew, stop and give him exactly:
1. What to do, in one or two lines.
2. The exact command to run.
3. What to paste back, and what **not** to paste (tokens, passwords, email bodies).

Then wait. Don't continue to the next spike's interactive step until he reports back. You may implement the next spike's code while waiting.

## Scrubbing fixtures (after a spike passes)

Pick 1–2 representative responses per source from `fixtures/raw/` and write scrubbed copies to `fixtures/scrubbed/<source>_<what>.json`:
- Replace names, emails, user/course/assignment/message IDs, URLs containing IDs, subjects and snippets with realistic fakes (`student@example.edu`, `CS 000`, `"Re: project meeting"`).
- **Keep the structure, field names, types, nulls and date formats exactly.** That's the point of the fixtures.
- Keep a mix of states (submitted/unsubmitted, read/unread, thread last-sent by Andrew vs. by someone else) if the raw data has them.
- Show Andrew the scrubbed file before calling the spike done.

## Done when

- [ ] All three rows of the README Results table are filled in (pass/fail, notes, any fallback chosen).
- [ ] `fixtures/scrubbed/` has at least one file per source that passed.
- [ ] `git status` shows no files from `fixtures/raw/` and no secrets staged.

Finish with a 5-line summary to Andrew: per source, pass/fail and anything that changes the real app's design (dedupe, timezones, auth fallback).
