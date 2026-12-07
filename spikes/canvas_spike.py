"""Canvas spike: can a personal access token read my bCourses data?

Pass: /users/self returns your name AND /planner/items returns upcoming work.
Run:  python -m spikes.canvas_spike
"""

import os

import requests

from spikes.common import save_fixture

BASE = os.environ["CANVAS_BASE_URL"].rstrip("/")
TOKEN = os.environ.get("CANVAS_TOKEN")


def main():
    if not TOKEN:
        raise SystemExit("No CANVAS_TOKEN in .env. If bCourses has no token button, that's your answer: fall back to ICS.")

    # TODO 1: build a requests.Session with the header  Authorization: Bearer <TOKEN>

    # TODO 2: GET {BASE}/api/v1/users/self -> print the name. A 401 means the token is bad or tokens are disabled.

    # TODO 3: GET {BASE}/api/v1/planner/items with params start_date=<today ISO>, per_page=50
    #         Print, per item: context_name, plannable_type, plannable["title"], plannable_date, submissions
    #         The `submissions` field is what will tell you submitted/graded status later.

    # TODO 4: Canvas paginates through the `Link` response header (rel="next").
    #         requests parses this for you: resp.links.get("next"). Follow it at least once to see how it works.

    # TODO 5: save_fixture("canvas_planner_items", <list of all items>)
    #         Also save one /users/self response.

    # Things to note in the README results table:
    #   - Do Gradescope-linked assignments show up here? (affects dedupe design)
    #   - Are due dates in UTC with a Z suffix?


if __name__ == "__main__":
    main()
