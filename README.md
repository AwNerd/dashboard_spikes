# dashboard-spikes

Throwaway auth spikes for the Mac dashboard. Each spike asks one question:
**can I authenticate and get one real response back?**

This is not the real app. Once every spike passes (or you've picked a fallback),
the scrubbed fixtures move into the real repo and this repo is done.

## Setup

```bash
cd ~/Documents/dashboard-spikes
git init && git add . && git commit -m "spike scaffold"
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in as you go; .env is gitignored
```

Run each spike from the repo root: `python -m spikes.canvas_spike`, etc.

## The spikes

| Spike | Pass = | If it fails |
|---|---|---|
| Canvas | `/api/v1/users/self` returns your name, `/api/v1/planner/items` returns assignments | No "New Access Token" button on bCourses → use the Canvas calendar ICS feed |
| Gradescope | `GSConnection` logs in and lists your courses and assignments | CalNet-only account → reset password on gradescope.com with your Berkeley email to get a native password |
| Gmail | OAuth consent completes on your **Berkeley** account and you list 5 inbox messages | "Access blocked: admin restricted" → forward Berkeley mail to a personal Gmail and spike that instead |

Each spike file has TODOs telling you what to call. Fill them in yourself.

## Fixtures

Spikes write raw responses to `fixtures/raw/` (gitignored, since it contains your real data).
After a spike passes, copy one or two representative responses into `fixtures/scrubbed/`,
replacing names, emails, IDs and message content with fake values. Those scrubbed
files become the test data the Claude Code agents build connectors against.

## Results

Fill this in as you go. It decides the schema and connector design in the real repo.

| Spike | Result | Notes / fallback chosen |
|---|---|---|
| Canvas | | |
| Gradescope | | |
| Gmail | | |
