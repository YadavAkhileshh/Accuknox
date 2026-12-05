import sqlite3
import requests

API_URL ="https://openlibrary.org/search.json"
DB_FILE="books.db"

def fetch_books(query,limit=20):
    params ={"q":query,"limit":limit}
    response=requests.get(API_URL,params=params, timeout=10)
    response.raise_for_status()

    books=[]
    for index, doc in enumerate(response.json().get("docs",[]), start=1):
        title=doc.get("title")
        if not isinstance(title, str) or not title.strip():
            print(f"Skipping record {index}: missing title")
            continue
        authors = doc.get("author_name")
        author = authors[0] if authors else "Unknown"
        year = doc.get("first_publish_year")
        books.append((title.strip(),author,year))
    return books

def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER,
            UNIQUE (title, author)
        )
    """)
    conn.commit()

def save_books(conn, books):
    cursor = conn.executemany(
        "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
        books,
    )
    conn.commit()
    return cursor.rowcount

def show_books(conn):
    rows = conn.execute(
        "SELECT id, title, author, year FROM books ORDER BY year"
    ).fetchall()

    print(f"{'ID':<4} {'Title':<45} {'Author':<25} Year")
    print("-" * 85)
    for row in rows:
        book_id, title, author, year = row
        print(f"{book_id:<4} {title[:44]:<45} {author[:24]:<25} {year or '-'}")
    print(f"\nTotal rows in database: {len(rows)}")


def main():
    try:
        books = fetch_books("python programming")
    except requests.RequestException as error:
        print("Could not reach the API:", error)
        return

    if not books:
        print("API returned no usable records.")
        return

    conn = sqlite3.connect(DB_FILE)
    create_table(conn)
    inserted = save_books(conn, books)
    print(f"Fetched {len(books)} books, inserted {inserted} new rows.\n")
    show_books(conn)
    conn.close()


if __name__ == "__main__":
    main()