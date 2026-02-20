import sqlite3
import csv
import os

DB_PATH = "knowledge_base.db"

def import_csv(csv_path):
    if not os.path.exists(csv_path):
        print(f"❌ Error: {csv_path} not found.")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS general_knowledge (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            english_key TEXT UNIQUE,
            hindi_key TEXT,
            hindi_answer TEXT,
            category TEXT
        )
    ''')
    
    cursor.execute("CREATE VIRTUAL TABLE IF NOT EXISTS gk_fts USING fts5(english_key, hindi_key, hindi_answer, content='general_knowledge', content_rowid='id')")

    count = 0
    with open(csv_path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                cursor.execute('''
                    INSERT OR REPLACE INTO general_knowledge (english_key, hindi_key, hindi_answer, category)
                    VALUES (?, ?, ?, ?)
                ''', (row['english_key'], row['hindi_key'], row['hindi_answer'], row['category']))
                count += 1
            except Exception as e:
                print(f"Skipping row {row.get('english_key')}: {e}")

    cursor.execute("DELETE FROM gk_fts")
    cursor.execute("INSERT INTO gk_fts(rowid, english_key, hindi_key, hindi_answer) SELECT id, english_key, hindi_key, hindi_answer FROM general_knowledge")
    
    conn.commit()
    conn.close()
    print(f"✅ Successfully imported {count} items into {DB_PATH}")

if __name__ == "__main__":
    import_csv("knowledge_base_bulk.csv")
