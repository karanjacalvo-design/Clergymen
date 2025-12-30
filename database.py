import sqlite3
from datetime import datetime

def init_db():
    """Initialize the database and create tables"""
    conn = sqlite3.connect('clergy.db')
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS clergy (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        church TEXT,
        email TEXT,
        phone TEXT,
        date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    conn.commit()
    conn.close()

def get_all_clergy():
    """Get all clergy members"""
    conn = sqlite3.connect('clergy.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM clergy ORDER BY name')
    clergy = cursor.fetchall()
    conn.close()
    
    # Convert to list of dictionaries
    result = []
    for row in clergy:
        result.append({
            'id': row[0],
            'name': row[1],
            'church': row[2],
            'email': row[3],
            'phone': row[4],
            'date_added': row[5]
        })
    return result

def add_clergy_member(name, church, email, phone):
    """Add a new clergy member"""
    conn = sqlite3.connect('clergy.db')
    cursor = conn.cursor()
    cursor.execute('''
    INSERT INTO clergy (name, church, email, phone)
    VALUES (?, ?, ?, ?)
    ''', (name, church, email, phone))
    conn.commit()
    conn.close()

# Initialize database when this module is imported
init_db()