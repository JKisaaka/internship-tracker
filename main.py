import argparse
from datetime import date

from application import Application
from database import (
    add_application,
    create_table,
    delete_application,
    get_applications,
    update_status,
)

STATUSES = ["Applied", "Interview", "Offer", "Rejected"]


def main():
    create_table()

    parser = argparse.ArgumentParser(description="Internship Application Tracker")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new application")
    add_parser.add_argument("company")
    add_parser.add_argument("role")

    subparsers.add_parser("list", help="Show all applications")

    update_parser = subparsers.add_parser("update", help="Change an application's status")
    update_parser.add_argument("id", type=int)
    update_parser.add_argument("status", choices=STATUSES)

    delete_parser = subparsers.add_parser("delete", help="Remove an application")
    delete_parser.add_argument("id", type=int)

    followups_parser = subparsers.add_parser(
        "followups", help="Show applications that need a follow-up"
    )
    followups_parser.add_argument("--days", type=int, default=7)

    args = parser.parse_args()

    if args.command == "add":
        app = Application(args.company, args.role, str(date.today()))
        add_application(app)
        print(f"Added: {app.role} at {app.company}")
    elif args.command == "list":
        for app in get_applications():
            print(f"{app.id} | {app.company} | {app.role} | {app.date_applied} | {app.status}")
    elif args.command == "update":
        if update_status(args.id, args.status) == 0:
            print(f"No application with ID {args.id}.")
        else:
            print(f"Application {args.id} is now: {args.status}")
    elif args.command == "delete":
        if delete_application(args.id) == 0:
            print(f"No application with ID {args.id}.")
        else:
            print(f"Deleted application {args.id}.")
    elif args.command == "followups":
        due = [
            app
            for app in get_applications()
            if app.status == "Applied" and app.days_since_applied() >= args.days
        ]
        if not due:
            print("No follow-ups needed.")
        for app in due:
            print(f"{app.id} | {app.company} | {app.role} | applied {app.days_since_applied()} days ago")


if __name__ == "__main__":
    main()