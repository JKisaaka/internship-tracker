# Internship Application Tracker

A command-line app for tracking internship applications. It saves each one to a local SQLite database, lets you update its status, and shows which ones need a follow-up.

Built in plain Python with no external packages.

## Features

- Add an application with a company and role; the date is filled in automatically
- List all applications with their IDs and statuses
- Update a status: Applied, Interview, Offer or Rejected (anything else is rejected)
- Delete an application
- Show applications still at "Applied" after a set number of days

## Requirements

- Python 3.10 or newer

## Usage

```
python main.py add "Safaricom" "Software Intern"
python main.py list
python main.py update 1 Interview
python main.py followups --days 7
python main.py delete 1
```

`followups` defaults to 7 days if `--days` is left out.

## Running the tests

```
python -m unittest -v
```

The 8 tests cover the `Application` class and every database function. The database tests use a temporary file, so they never touch your real data.

## Project structure

| File | Purpose |
|---|---|
| `main.py` | Command-line interface (argparse) |
| `application.py` | `Application` dataclass and `days_since_applied` method |
| `database.py` | SQLite storage: create, add, list, update, delete |
| `test_application.py` | Tests for the `Application` class |
| `test_database.py` | Tests for the database functions |

## Python concepts used

Dataclasses, type hints, methods, list comprehensions, `argparse` subcommands, SQLite with parameterized queries, `unittest` with `setUp` and `tearDown`.

## Planned

- CSV export
# Internship Application Tracker

A command-line app for tracking internship applications. It saves each one to a local SQLite database, lets you update its status, and shows which ones need a follow-up.

Built in plain Python with no external packages.

## Features

- Add an application with a company and role; the date is filled in automatically
- List all applications with their IDs and statuses
- Update a status: Applied, Interview, Offer or Rejected (anything else is rejected)
- Delete an application
- Show applications still at "Applied" after a set number of days

## Requirements

- Python 3.10 or newer

## Usage

```
python main.py add "Safaricom" "Software Intern"
python main.py list
python main.py update 1 Interview
python main.py followups --days 7
python main.py delete 1
```

`followups` defaults to 7 days if `--days` is left out.

## Running the tests

```
python -m unittest -v
```

The 8 tests cover the `Application` class and every database function. The database tests use a temporary file, so they never touch your real data.

## Project structure

| File | Purpose |
|---|---|
| `main.py` | Command-line interface (argparse) |
| `application.py` | `Application` dataclass and `days_since_applied` method |
| `database.py` | SQLite storage: create, add, list, update, delete |
| `test_application.py` | Tests for the `Application` class |
| `test_database.py` | Tests for the database functions |

## Python concepts used

Dataclasses, type hints, methods, list comprehensions, `argparse` subcommands, SQLite with parameterized queries, `unittest` with `setUp` and `tearDown`.

## Planned

- CSV export
