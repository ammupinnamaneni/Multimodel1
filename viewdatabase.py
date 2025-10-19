import sqlite3

DB_PATH = "data.db"

conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

print("📦 All records in the 'chunks' table:\n")
for row in c.execute("SELECT id, file_name, file_type, substr(chunk_text, 1, 200) || '...' FROM chunks"):
    print(f"🆔 ID: {row[0]}")
    print(f"📄 File: {row[1]} ({row[2]})")
    print(f"📝 Text: {row[3]}")
    print("-" * 60)

conn.close()
