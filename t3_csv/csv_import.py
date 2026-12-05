import csv
import os
import re
import sqlite3

CSV_FILE = "users.csv"
DB_FILE = "users.db"
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$")


def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            city TEXT
        )
    """)
    conn.commit()


def is_valid(row):
    name = (row.get("name") or "").strip()
    email = (row.get("email") or "").strip().lower()
    if not name:
        return False, "missing name"
    if not EMAIL_PATTERN.match(email):
        return False, "invalid email"
    return True, ""


def import_users(conn, path):
    inserted = 0
    skipped = []

    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for line_number, row in enumerate(reader, start=2):
            ok, reason = is_valid(row)
            if not ok:
                skipped.append((line_number, reason))
                continue

            values = (
                row["name"].strip(),
                row["email"].strip().lower(),
                (row.get("city") or "").strip() or None,
            )
            cursor = conn.execute(
                "INSERT OR IGNORE INTO users (name, email, city) VALUES (?, ?, ?)",
                values,
            )
            if cursor.rowcount:
                inserted += 1
            else:
                skipped.append((line_number, "duplicate email"))

    conn.commit()
    return inserted, skipped


def main():
    if not os.path.exists(CSV_FILE):
        print(f"{CSV_FILE} not found.")
        return

    conn = sqlite3.connect(DB_FILE)
    create_table(conn)
    inserted, skipped = import_users(conn, CSV_FILE)

    print(f"Inserted: {inserted}")
    print(f"Skipped: {len(skipped)}")
    for line_number, reason in skipped:
        print(f"  line {line_number}: {reason}")

    print("\nRows in database:")
    for row in conn.execute("SELECT id, name, email, city FROM users"):
        print(" ", row)
    conn.close()


if __name__ == "__main__":
    main()