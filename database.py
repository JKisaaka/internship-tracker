import sqlite3

from application import Application

DB_FILE = "applications.db"


def create_table():
    connection = sqlite3.connect(DB_FILE)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            date_applied TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()


def add_application(app):
    connection = sqlite3.connect(DB_FILE)
    connection.execute(
        "INSERT INTO applications (company, role, date_applied, status) VALUES (?, ?, ?, ?)",
        (app.company, app.role, app.date_applied, app.status),
    )
    connection.commit()
    connection.close()


def get_applications():
    connection = sqlite3.connect(DB_FILE)
    rows = connection.execute(
        "SELECT company, role, date_applied, status, id FROM applications"
    ).fetchall()
    connection.close()
    return [Application(*row) for row in rows]


def update_status(app_id, new_status):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.execute(
        "UPDATE applications SET status = ? WHERE id = ?",
        (new_status, app_id),
    )
    connection.commit()
    connection.close()
    return cursor.rowcount


def delete_application(app_id):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.execute(
        "DELETE FROM applications WHERE id = ?",
        (app_id,),
    )
    connection.commit()
    connection.close()
    return cursor.rowcount