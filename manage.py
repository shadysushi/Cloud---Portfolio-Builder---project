import os
import sys

from app import create_app, db


def init_db() -> None:
    app = create_app()
    with app.app_context():
        db.create_all()
        print("Initialized the database.")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python manage.py <command>\nCommands: init-db")
        sys.exit(1)

    command = sys.argv[1]

    if command == "init-db":
        init_db()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == "__main__":
    main()
