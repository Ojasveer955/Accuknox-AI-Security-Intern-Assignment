import csv
import os
import sqlite3
import sys

csv_path = "users.csv"
DB_PATH = "users.db"


def init_db(db_path=DB_PATH):  # Initialize the database and create the users table.
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
            """
        )


def read_users_from_csv(csv_path=csv_path):  # Read and validate user records from the CSV file.
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"CSV file not found: '{csv_path}'")
    users = []
    with open(csv_path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or "name" not in reader.fieldnames or "email" not in reader.fieldnames:
            raise ValueError("CSV file must contain 'name' and 'email' headers.")
        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower()
            if not name or not email:
                continue
            users.append({"name": name, "email": email})
    return users


def insert_users(users, db_path=DB_PATH):  # Insert or update user records in SQLite.
    if not users:
        return 0
    with sqlite3.connect(db_path) as conn:
        cursor = conn.executemany(
            """
            INSERT INTO users (name, email)
            VALUES (:name, :email)
            ON CONFLICT(email) DO UPDATE SET
                name = excluded.name
            """,
            users,
        )
        return cursor.rowcount


def main():
    try:
        init_db()
        users = read_users_from_csv()
        inserted_count = insert_users(users)
        print(f"Read {len(users)} valid rows from '{csv_path}'.")
        print(f"Processed {inserted_count} rows into '{DB_PATH}'.")
    except (FileNotFoundError, ValueError, sqlite3.Error) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
