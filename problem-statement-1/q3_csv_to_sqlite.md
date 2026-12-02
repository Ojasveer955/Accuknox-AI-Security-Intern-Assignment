# Q3: CSV Data Import to a Database

## Prompt Question

> CSV Data Import to a Database: Write a Python script that reads data from a CSV file containing user information (e.g., name, email) and inserts it into a SQLite database.

## Assumptions

- The input file is named `users.csv` in the same directory as the script, encoded in UTF-8, with a header row containing at least `name` and `email` columns.
- Rows with a missing or empty `name` or `email` are skipped. Whitespace is stripped, and emails are normalized to lowercase.
- `email` is treated as a unique identifier (`UNIQUE` constraint in SQLite). If an `email` already exists in the database, its `name` is updated (`ON CONFLICT(email) DO UPDATE`) rather than throwing an error or creating a duplicate.

## Implementation Overview

- **Source Code:** [q3_csv_to_sqlite.py](./q3_csv_to_sqlite.py)
- **Standard Library Only:** Implemented exclusively with Python's built-in modules (`csv`, `os`, `sqlite3`, `sys`) with no external dependencies.
- **Header & Input Validation:** `read_users_from_csv()` verifies `users.csv` exists (`FileNotFoundError`), parses UTF-8 rows via `csv.DictReader`, and ensures required `name` and `email` headers are present (`ValueError`) before normalizing values and filtering empty rows.
- **Idempotent Upsert:** `init_db()` creates the `users` table with `email TEXT UNIQUE NOT NULL`, and `insert_users()` runs parameterized `executemany()` inserts with `ON CONFLICT(email) DO UPDATE SET name = excluded.name`.

## How to Run

```bash
python q3_csv_to_sqlite.py
```
