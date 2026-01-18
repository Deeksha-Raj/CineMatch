import sqlite3

def get_db_connection():
    conn = sqlite3.connect("cinematch.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT,
        preferred_genre TEXT,
        preferred_language TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS movies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        genre TEXT,
        language TEXT,
        type TEXT,
        rating REAL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reviews (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        movie_id INTEGER,
        review_text TEXT,
        sentiment TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS watchlist (
        user_id INTEGER,
        movie_id INTEGER
    )
    """)

    conn.commit()
    conn.close()
