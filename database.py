import sqlite3


def create_database():

    connection = sqlite3.connect("jobs.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            title TEXT NOT NULL,
            location TEXT,
            url TEXT NOT NULL UNIQUE,
            description TEXT
        )
    """)

    connection.commit()
    connection.close()

    print("Database created successfully.")

def save_job(company, title, location, url, description, date_posted=None):

    connection = sqlite3.connect("jobs.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO jobs
        (company, title, location, url, description, date_posted)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(url) DO UPDATE SET
            company = excluded.company,
            title = excluded.title,
            location = excluded.location,
            description = excluded.description,
            date_posted = excluded.date_posted
    """, (company, title, location, url, description, date_posted))

    connection.commit()
    connection.close()


def update_database():

    connection = sqlite3.connect("jobs.db")
    cursor = connection.cursor()

    cursor.execute("PRAGMA table_info(jobs)")
    columns = [column[1] for column in cursor.fetchall()]

    if "date_posted" not in columns:
        cursor.execute("""
            ALTER TABLE jobs
            ADD COLUMN date_posted TEXT
        """)

    if "is_active" not in columns:
        cursor.execute("""
            ALTER TABLE jobs
            ADD COLUMN is_active INTEGER NOT NULL DEFAULT 1
        """)

    connection.commit()
    connection.close()

    print("Database updated successfully.")

def get_existing_urls():

    connection = sqlite3.connect("jobs.db")
    cursor = connection.cursor()

    cursor.execute("SELECT url FROM jobs")

    urls = {row[0] for row in cursor.fetchall()}

    connection.close()

    return urls


def update_job_status(active_urls):

    if not active_urls:
        raise ValueError("Empty scan. Job status update cancelled.")

    connection = sqlite3.connect("jobs.db")

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT url FROM jobs
            WHERE company = 'Nordex Group'
        """)

        stored_urls = {row[0] for row in cursor.fetchall()}

        inactive_urls = stored_urls - active_urls
        available_urls = stored_urls & active_urls

        cursor.executemany("""
            UPDATE jobs SET is_active = 0
            WHERE url = ?
        """, [(url,) for url in inactive_urls])

        cursor.executemany("""
            UPDATE jobs SET is_active = 1
            WHERE url = ?
        """, [(url,) for url in available_urls])

        connection.commit()

        print("Active jobs:", len(available_urls))
        print("Inactive jobs:", len(inactive_urls))

    finally:
        connection.close()


def search_database(keywords, location=""):

    connection = sqlite3.connect("jobs.db")
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT company, title, location, url,
               description, date_posted
        FROM jobs
        WHERE is_active = 1
    """)

    jobs = cursor.fetchall()
    connection.close()

    matched_jobs = []

    for row in jobs:

        job = dict(row)

        title = job["title"].lower()
        description = (job["description"] or "").lower()
        job_location = (job["location"] or "").lower()

        matched_keywords = [
            keyword for keyword in keywords
            if keyword.lower() in title
            or keyword.lower() in description
        ]

        if matched_keywords and location.lower() in job_location:

            job["matched_keywords"] = matched_keywords
            matched_jobs.append(job)

    matched_jobs.sort(
        key=lambda job: len(job["matched_keywords"]),
        reverse=True
    )

    return matched_jobs


if __name__ == "__main__":
    create_database()
    update_database()