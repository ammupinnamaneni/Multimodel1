import sqlite3

def init_db():
    conn = sqlite3.connect("data.db")  # Creates or opens database file
    c = conn.cursor()

    # Create a table to store processed text chunks
    c.execute("""
    CREATE TABLE IF NOT EXISTS chunks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        file_name TEXT,
        file_type TEXT,
        chunk_text TEXT,
        embedding BLOB
    )
    """)

    conn.commit()
    conn.close()
    print("✅ Database initialized successfully: data.db")

if __name__ == "__main__":
    init_db()
