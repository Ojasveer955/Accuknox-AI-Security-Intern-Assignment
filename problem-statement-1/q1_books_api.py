import sqlite3
import sys
import requests

API_URL = "https://www.api.com"
DB_PATH = "books.db"
default_query = "software engineering"
base_limit = 10
req_timeout_seconds = 10


def init_db(db_path=DB_PATH):  # Initialise the database and create table if not already there.
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                external_id TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                publication_year INTEGER
            )
            """
        )


def fetch_books(query=default_query, limit=base_limit):  # Fetch the book json from the API.
    params = {
        "q": query,
        "limit": limit,
        "fields": "key,title,author_name,first_publish_year",
    }
    try:
        response = requests.get(API_URL, params=params, timeout=req_timeout_seconds)
        response.raise_for_status()
        payload = response.json()
    except requests.exceptions.RequestException as exc:
        raise RuntimeError(f"Failed to fetch data from API: {exc}") from exc
    except ValueError as exc:
        raise RuntimeError(f"API returned invalid JSON: {exc}") from exc

    books = []
    for item in payload.get("docs", []):
        external_id = item.get("key")
        title = item.get("title")
        if not external_id or not title:
            continue
        authors = item.get("author_name")
        author_str = ", ".join(authors) if isinstance(authors, list) and authors else "Unknown"
        pub_year = item.get("first_publish_year")
        if not isinstance(pub_year, int):
            pub_year = None
        books.append(
            {
                "external_id": external_id,
                "title": title.strip(),
                "author": author_str.strip(),
                "publication_year": pub_year,
            }
        )
    return books


def store_books(books, db_path=DB_PATH):  # Insert the fetched data into the db.
    if not books:
        return 0
    with sqlite3.connect(db_path) as conn:
        cursor = conn.executemany(
            """
            INSERT INTO books (external_id, title, author, publication_year)
            VALUES (:external_id, :title, :author, :publication_year)
            ON CONFLICT(external_id) DO UPDATE SET
                title = excluded.title,
                author = excluded.author,
                publication_year = excluded.publication_year
            """,
            books,
        )
        return cursor.rowcount


def fetch_stored_books(db_path=DB_PATH):  # retrieve the data from the db
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute(
            """
            SELECT id, title, author, publication_year
            FROM books
            ORDER BY id ASC
            """
        )
        return cursor.fetchall()


def display_books(rows):  # print the data in a tabular format
    if not rows:
        print("\nNo books found in the database.")
        return
    header = f"{'ID':<4} | {'Title':<42} | {'Author':<28} | {'Year':<6}"
    separator = "-" * len(header)
    print(f"\n{separator}")
    print(header)
    print(separator)
    for book_id, title, author, year in rows:
        trunc_title = (title[:39] + "...") if len(title) > 42 else title
        trunc_author = (author[:25] + "...") if len(author) > 28 else author
        year_str = str(year) if year is not None else "N/A"
        print(f"{book_id:<4} | {trunc_title:<42} | {trunc_author:<28} | {year_str:<6}")
    print(separator)
    print(f"Total books stored: {len(rows)}")


def handle_fetch_and_store():  # ask user for customise the fetch result
    query = input(f"Enter search topic [default: '{default_query}']: ").strip() or default_query
    limit_input = input(f"Number of books to fetch [default: {base_limit}]: ").strip()
    if limit_input:
        if not limit_input.isdigit() or int(limit_input) <= 0:
            print("Invalid limit. Using default.")
            limit = base_limit
        else:
            limit = int(limit_input)
    else:
        limit = base_limit
    print(f"Fetching up to {limit} books for '{query}'...")
    books = fetch_books(query=query, limit=limit)
    stored_count = store_books(books)
    print(f"Done. Fetched {len(books)} books and processed {stored_count} rows into '{DB_PATH}'.")


def main():
    try:
        init_db()
    except sqlite3.Error as exc:
        print(f"Database initialization error: {exc}", file=sys.stderr)
        sys.exit(1)

    while True:
        print("\n=== Book API & SQLite Menu ===")
        print("1. Fetch books from API and store in database")
        print("2. Display stored books from database")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()
        try:
            if choice == "1":
                handle_fetch_and_store()
            elif choice == "2":
                rows = fetch_stored_books()
                display_books(rows)
            elif choice == "3":
                print("Exiting.")
                break
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
        except (RuntimeError, sqlite3.Error) as exc:
            print(f"Error: {exc}", file=sys.stderr)


if __name__ == "__main__":
    main()
