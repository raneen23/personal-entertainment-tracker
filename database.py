import sqlite3


DATABASE = "watchdeck.db"


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():

    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS entertainment (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT NOT NULL,

            content_type TEXT NOT NULL,

            genre TEXT,

            release_year INTEGER,

            status TEXT DEFAULT 'watchlist',

            rating REAL,

            description TEXT,

            poster_url TEXT,

            total_seasons INTEGER,

            total_episodes INTEGER,

            current_season INTEGER DEFAULT 0,

            current_episode INTEGER DEFAULT 0,

            date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            date_completed TIMESTAMP

        )
    """)

    connection.commit()
    connection.close()