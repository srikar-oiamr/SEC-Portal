import sqlite3

def verify():
    conn = sqlite3.connect("nasdaq100.db")
    cursor = conn.cursor()
    
    tables = ["financial_history", "regional_breakdown", "segment_breakdown", "milestone", "risks"]
    for t in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {t}")
        count = cursor.fetchone()[0]
        print(f"Table: {t:20} Row Count: {count}")
        
    # Sample check
    print("\nSample check from financial_history (AAPL 2025):")
    cursor.execute("SELECT * FROM financial_history WHERE ticker='AAPL' AND year=2025")
    print(cursor.fetchone())
    
    conn.close()

if __name__ == "__main__":
    verify()
