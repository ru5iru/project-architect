"""Add many items to the database for performance checks: python seed_large.py [count]"""
import sqlite3
import sys

import app

count = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
conn = sqlite3.connect(app.DB_PATH)
conn.executemany('INSERT INTO items (name, description, total_qty) VALUES (?, ?, ?)',
                 [(f'Item {n:05d}', 'Seeded item', 2) for n in range(count)])
conn.commit()
conn.close()
print(f'Added {count} items')
