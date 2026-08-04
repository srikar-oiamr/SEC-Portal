import pyodbc

def verify():
    conn_str = (
        r'DRIVER={ODBC Driver 17 for SQL Server};'
        r'SERVER=SRIKAR-LAPTOP\SQLEXPRESS;'
        r'DATABASE=nasdaq100;'
        r'Trusted_Connection=yes;'
    )
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()
    
    tables = ["financial_history", "regional_breakdown", "segment_breakdown", "milestone", "risks"]
    for t in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {t}")
        count = cursor.fetchone()[0]
        print(f"Table: {t:20} Row Count: {count}")
        
    print("\nSample check from financial_history (AAPL 2025):")
    cursor.execute("SELECT * FROM financial_history WHERE ticker='AAPL' AND year=2025")
    print(cursor.fetchone())
    
    conn.close()

if __name__ == "__main__":
    verify()
