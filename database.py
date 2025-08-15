import sqlite3

def init_db():
    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()

    # Interactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS interactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_input TEXT,
            response TEXT,
            vader_score REAL,
            blob_score REAL,
            feedback TEXT,
            username TEXT
        )
    ''')

    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

def save_interaction(user_input, response, vader_score, blob_score, feedback=None, username=None):
    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO interactions (user_input, response, vader_score, blob_score, feedback, username)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (user_input, response, vader_score, blob_score, feedback, username))
    conn.commit()
    conn.close()

def add_feedback_column():
    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()
    try:
        cursor.execute('ALTER TABLE interactions ADD COLUMN feedback TEXT')
        conn.commit()
    except sqlite3.OperationalError:
        pass  # Column already exists
    conn.close()

def add_username_column():
    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()
    try:
        cursor.execute("ALTER TABLE interactions ADD COLUMN username TEXT")
        conn.commit()
    except sqlite3.OperationalError:
        pass  # Column already exists
    conn.close()
