import os
import json
import pyodbc
import metadata

def init_db(conn):
    cursor = conn.cursor()
    
    # 1. Drop existing tables if they exist to ensure a clean slate
    print("Dropping old tables if they exist...")
    cursor.execute("IF OBJECT_ID('dbo.financial_history', 'U') IS NOT NULL DROP TABLE dbo.financial_history")
    cursor.execute("IF OBJECT_ID('dbo.regional_breakdown', 'U') IS NOT NULL DROP TABLE dbo.regional_breakdown")
    cursor.execute("IF OBJECT_ID('dbo.segment_breakdown', 'U') IS NOT NULL DROP TABLE dbo.segment_breakdown")
    cursor.execute("IF OBJECT_ID('dbo.milestone', 'U') IS NOT NULL DROP TABLE dbo.milestone")
    cursor.execute("IF OBJECT_ID('dbo.risks', 'U') IS NOT NULL DROP TABLE dbo.risks")
    
    # 2. Create financial_history
    print("Creating tables...")
    cursor.execute('''
        CREATE TABLE financial_history (
            ticker VARCHAR(20),
            company_name NVARCHAR(255),
            sector NVARCHAR(100),
            industry NVARCHAR(100),
            employees INT,
            total_cash FLOAT,
            year INT,
            revenue FLOAT,
            net_profit FLOAT,
            gross_margin FLOAT,
            cash FLOAT,
            CONSTRAINT PK_financial_history PRIMARY KEY (ticker, year)
        )
    ''')
    
    # 3. Create regional_breakdown
    cursor.execute('''
        CREATE TABLE regional_breakdown (
            ticker VARCHAR(20),
            company_name NVARCHAR(255),
            year INT,
            region NVARCHAR(150),
            percentage FLOAT,
            regional_revenue FLOAT,
            trend NVARCHAR(50),
            CONSTRAINT PK_regional_breakdown PRIMARY KEY (ticker, year, region)
        )
    ''')
    
    # 4. Create segment_breakdown
    cursor.execute('''
        CREATE TABLE segment_breakdown (
            ticker VARCHAR(20),
            company_name NVARCHAR(255),
            year INT,
            segment NVARCHAR(150),
            percentage FLOAT,
            segment_revenue FLOAT,
            margin FLOAT,
            CONSTRAINT PK_segment_breakdown PRIMARY KEY (ticker, year, segment)
        )
    ''')
    
    # 5. Create milestone
    cursor.execute('''
        CREATE TABLE milestone (
            ticker VARCHAR(20),
            company_name NVARCHAR(255),
            year INT,
            event NVARCHAR(MAX),
            CONSTRAINT PK_milestone PRIMARY KEY (ticker, year)
        )
    ''')
    
    # 6. Create risks
    cursor.execute('''
        CREATE TABLE risks (
            ticker VARCHAR(20),
            company_name NVARCHAR(255),
            year INT,
            risk_number INT,
            risk NVARCHAR(MAX),
            CONSTRAINT PK_risks PRIMARY KEY (ticker, year, risk_number)
        )
    ''')
    
    conn.commit()

def import_data():
    # Connection string to SRIKAR-LAPTOP\SQLEXPRESS
    conn_str = (
        r'DRIVER={ODBC Driver 17 for SQL Server};'
        r'SERVER=SRIKAR-LAPTOP\SQLEXPRESS;'
        r'DATABASE=nasdaq100;'
        r'Trusted_Connection=yes;'
    )
    
    try:
        conn = pyodbc.connect(conn_str)
    except Exception as e:
        print(f"Connection Error: {e}")
        print("Please check if your SQL Server is running and you have ODBC Driver 17 for SQL Server installed.")
        return
        
    init_db(conn)
    cursor = conn.cursor()
    
    cache_dir = "data_cache"
    if not os.path.exists(cache_dir):
        print(f"Error: Cache directory '{cache_dir}' does not exist.")
        conn.close()
        return
        
    json_files = [f for f in os.listdir(cache_dir) if f.endswith(".json")]
    print(f"Found {len(json_files)} company cache files. Starting import...")
    
    for filename in json_files:
        ticker = filename.replace(".json", "")
        filepath = os.path.join(cache_dir, filename)
        
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        company_name = data.get("company_name", "")
        sector = data.get("sector", "")
        industry = data.get("industry", "")
        employees = data.get("employees")
        total_cash = data.get("total_cash")
        
        # Convert total_cash and employees to appropriate numeric values/None
        try:
            total_cash_val = float(total_cash)
        except (ValueError, TypeError):
            total_cash_val = None
            
        metrics = data.get("metrics", {})
        
        # Process years 2001 to 2025
        for year_val in range(2001, 2026):
            year_str = str(year_val)
            
            if year_str in metrics:
                m = metrics[year_str]
                rev = m.get("revenue")
                net = m.get("net_profit")
                gm = m.get("gross_margin")
                cash = m.get("cash")
                
                # Dynamic metadata resolution
                qual_meta = metadata.get_metadata(ticker, company_name, sector, industry, year=year_str)
                
                # Determine employees
                latest_year_in_cache = sorted(data.get("years", []), key=lambda y: int(y), reverse=True)[0]
                emp_count = employees if year_str == latest_year_in_cache else None
                if emp_count == "N/A" or emp_count is None:
                    emp_count = None
                else:
                    emp_count = int(emp_count)
                
                # Insert financial_history
                cursor.execute('''
                    INSERT INTO financial_history (ticker, company_name, sector, industry, employees, total_cash, year, revenue, net_profit, gross_margin, cash)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (ticker, company_name, sector, industry, emp_count, total_cash_val, year_val, rev, net, gm, cash))
                
                # Insert regional_breakdown
                regions = qual_meta.get("regions", [])
                for r in regions:
                    pct = r.get("percentage", 0)
                    reg_rev = rev * (pct / 100.0) if rev is not None else None
                    cursor.execute('''
                        INSERT INTO regional_breakdown (ticker, company_name, year, region, percentage, regional_revenue, trend)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                    ''', (ticker, company_name, year_val, r.get("name"), pct, reg_rev, r.get("trend")))
                    
                # Insert segment_breakdown
                segments = qual_meta.get("segments", [])
                for s in segments:
                    pct = s.get("percentage", 0)
                    seg_rev = rev * (pct / 100.0) if rev is not None else None
                    cursor.execute('''
                        INSERT INTO segment_breakdown (ticker, company_name, year, segment, percentage, segment_revenue, margin)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                    ''', (ticker, company_name, year_val, s.get("name"), pct, seg_rev, s.get("margin")))
                    
                # Insert milestone
                milestones = qual_meta.get("timeline", [])
                event_val = ""
                for entry in milestones:
                    if int(entry.get("year", 0)) == year_val:
                        event_val = entry.get("event", "")
                        break
                cursor.execute('''
                    INSERT INTO milestone (ticker, company_name, year, event)
                    VALUES (?, ?, ?, ?)
                ''', (ticker, company_name, year_val, event_val))
                
                # Insert risks
                risks_list = qual_meta.get("risks", [])
                for idx, r_text in enumerate(risks_list):
                    cursor.execute('''
                        INSERT INTO risks (ticker, company_name, year, risk_number, risk)
                        VALUES (?, ?, ?, ?, ?)
                    ''', (ticker, company_name, year_val, idx + 1, r_text))
                    
    conn.commit()
    conn.close()
    print("Database successfully generated and populated on MS SQL Server.")

if __name__ == "__main__":
    import_data()
