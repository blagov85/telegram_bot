"""Створення таблиці cities БД weather (одноразово)"""

import sqlite3
try:
    with sqlite3.connect('weather.db') as conn:
        cursor = conn.cursor()
        cursor.execute("""
                            CREATE TABLE IF NOT EXISTS "cities" (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            user_id INTEGER NOT NULL,
                            city TEXT NOT NULL)
                       """)
        print("Таблицю cities створено")
        conn.commit()
except sqlite3.Error as e:
    print(f"SQLite error: {e}")
