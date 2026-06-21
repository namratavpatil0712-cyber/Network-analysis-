import sqlite3

def setup_database():
    conn = sqlite3.connect("complaints.db")
    cursor = conn.cursor()

    # 1. Complaints Table - Map coordinates REAL madhe add kele aahet
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS complaints (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        complaint_type TEXT,
        description TEXT,
        latitude REAL,
        longitude REAL,
        status TEXT DEFAULT 'Pending',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # 2. Analysis Logs - Sector monitoring sathi
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS analysis_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sector TEXT,
        src_ip TEXT,
        dst_ip TEXT,
        protocol TEXT,
        detected_attack TEXT,
        actual_attack TEXT,
        validation_status TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # 3. Fraud Reports - Website reporting sathi
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS fraud_reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        website_url TEXT,
        description TEXT,
        reported_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # 4. Users Table - Login sathi
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()
    print("✅ Database Modified & Initialized Successfully with Map Columns!")

if __name__ == "__main__":
    setup_database()