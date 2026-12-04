import sqlite3
import os

DATABASE_PATH = "data/weather.db"


def create_database():

    os.makedirs("data", exist_ok=True)

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_data(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT UNIQUE,
            temp_max REAL,
            temp_min REAL
        )
    """)

    conn.commit()
    conn.close()


def save_weather(date, temp_max, temp_min):

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO weather_data
        (date, temp_max, temp_min)
        VALUES (?, ?, ?)
    """, (date,
          temp_max,
          temp_min
        ))

    conn.commit()
    conn.close()