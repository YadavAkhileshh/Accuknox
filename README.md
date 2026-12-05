AccuKnox assignment

Three small Python tasks. Books from a public API into SQLite, student scores fetched and charted, and a CSV of users loaded into SQLite.

What I assumed

No API was given for task 1, so I used Open Library. It is free, needs no key, and returns title, author and publish year.

There is no public student scores API, so I wrote a small Flask server for task 2 and the script fetches from it over HTTP. Still a real API call, just one I had to make myself.

The CSV in task 3 is broken on purpose. One row has a bad email, one is missing a name, one is a duplicate. The script skips all three and prints why.

Running it

python -m venv urenv
urenv\Scripts\activate
pip install -r requirements.txt

cd t1_books && python books.py
cd t3_csv && python csv_import.py

Task 2 needs two terminals. Run scores_api.py in one, scores.py in the other.

Notes

SQL uses placeholders, never string formatting. Both tables have a unique constraint so running a script twice does not duplicate anything. The .db files are not committed because they build themselves on the first run.
Screenshots are in /screenshots