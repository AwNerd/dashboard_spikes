"""Gradescope spike: can the unofficial gradescopeapi library log in as me?

Pass: login succeeds and you can list courses and assignments with due dates.
Run:  python -m spikes.gradescope_spike

Note: this library scrapes gradescope.com, so be gentle. A handful of requests is fine;
don't loop it.
"""

import os
from getpass import getpass

from gradescopeapi.classes.connection import GSConnection

from spikes.common import save_fixture

EMAIL = os.environ.get("GRADESCOPE_EMAIL")


def main():
    if not EMAIL:
        raise SystemExit("Set GRADESCOPE_EMAIL in .env")
    password = getpass("Gradescope password (not stored): ")

    # TODO 1: connection = GSConnection(); connection.login(EMAIL, password)
    #         If login fails and you normally sign in with CalNet/school SSO, you probably have no
    #         Gradescope-native password. Reset it on gradescope.com with your Berkeley email and retry.

    # TODO 2: courses = connection.account.get_courses()
    #         It returns a dict with "student" and "instructor" keys. Print your student courses and their IDs.

    # TODO 3: for one course, connection.account.get_assignments(course_id)
    #         Print name, due date, late due date and submission status. Check what type the dates come back as.

    # TODO 4: save_fixture("gradescope_courses", ...) and save_fixture("gradescope_assignments_<course>", ...)
    #         These are objects, not dicts. Convert with vars(obj) or a small helper before saving.

    # Things to note in the README results table:
    #   - Are dates timezone-aware? If naive, what timezone are they in?
    #   - Same assignment titles as Canvas for any course that uses both?


if __name__ == "__main__":
    main()
