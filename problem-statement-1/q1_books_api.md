# Q1: API Data Retrieval and Storage

## Prompt Question

> API Data Retrieval and Storage: You are tasked with fetching data from an external REST API, storing it in a local SQLite database, and displaying the retrieved data. The API provides a list of books in JSON format with attributes like title, author, and publication year.

## Assumptions

- Since no external API is specified, assuming one as: `www.api.com` (`https://www.api.com`)
- Because `https://www.api.com` is an imaginary placeholder endpoint, the script will not run successfully against a live API as-is; fetching books (menu option `1`) requires replacing `API_URL` with a reachable endpoint returning the assumed JSON schema.
- Assuming the JSON structure with fields: `key`, `title`, `author_name`, `first_publish_year` (wrapped under `docs`)
- Records missing a `key` or `title` are skipped.
- Missing or empty author lists default to `"Unknown"`, and multiple authors are joined into a comma-separated string.
- Missing or non-integer publication years are stored as `NULL` in SQLite and displayed as `"N/A"`.
- Data is persisted locally in `books.db` in the working directory using Python's built-in `sqlite3` module.

## Implementation Overview

- **Source Code:** [q1_books_api.py](./q1_books_api.py)
- **API Retrieval & Error Handling:** `fetch_books()` queries `https://www.api.com` with `q`, `limit`, and `fields` query parameters (`timeout=10`), handling network/HTTP errors (`requests.exceptions.RequestException`) and invalid JSON (`ValueError`).
- **Parameterized Queries & Idempotent Upsert:** `store_books()` uses parameterized `sqlite3` `executemany()` statements with named bindings and `ON CONFLICT(external_id) DO UPDATE` so repeated fetches update existing book records rather than duplicating rows.
- **Interactive CLI Menu:** `main()` initializes the `books` table (`init_db()`) and runs a menu loop allowing the user to:
  1. Fetch books from the API (with customizable topic query and result limit) and store them in `books.db`.
  2. Retrieve and display stored records in a formatted console table (`fetch_stored_books()`, `display_books()`).
  3. Exit cleanly.

## How to Run

**Dependency:** `requests`

```bash
python q1_books_api.py
```
