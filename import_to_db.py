import os
import json
import sqlite3
import metadata

def init_db(conn):
    cursor = conn.cursor()
    
    # 1. Drop existing tables if they exist to ensure clean slate
    cursor.execute("DROP TABLE IF EXISTS financial_history")
    cursor.execute("DROP TABLE IF EXISTS regional_breakdown")
    cursor.execute("DROP TABLE IF EXISTS segment_breakdown")
    cursor.execute("DROP TABLE IF EXISTS milestone")
    cursor.execute("DROP TABLE IF EXISTS risks")
    
    # 2. Create financial_history
    cursor.execute('''
        CREATE TABLE financial_history (
            ticker TEXT,
            company_name TEXT,
            sector TEXT,
            industry TEXT,
            employees INTEGER,
            total_cash REAL,
            year INTEGER,
            revenue REAL,
            net_profit REAL,
            gross_margin REAL,
            cash REAL,
            PRIMARY KEY (ticker, year)
        )
    ''')
    
    # 3. Create regional_breakdown
    cursor.execute('''
        CREATE TABLE regional_breakdown (
            ticker TEXT,
            company_name TEXT,
            year INTEGER,
            region TEXT,
            percentage REAL,
            regional_revenue REAL,
            trend TEXT,
            PRIMARY KEY (ticker, year, region)
        )
    ''')
    
    # 4. Create segment_breakdown
    cursor.execute('''
        CREATE TABLE segment_breakdown (
            ticker TEXT,
            company_name TEXT,
            year INTEGER,
            segment TEXT,
            percentage REAL,
            segment_revenue REAL,
            margin REAL,
            PRIMARY KEY (ticker, year, segment)
        )
    ''')
    
    # 5. Create milestone
    cursor.execute('''
        CREATE TABLE milestone (
            ticker TEXT,
            company_name TEXT,
            year INTEGER,
            event TEXT,
            PRIMARY KEY (ticker, year)
        )
    ''')
    
    # 6. Create risks
    cursor.execute('''
        CREATE TABLE risks (
            ticker TEXT,
            company_name TEXT,
            year INTEGER,
            risk_number INTEGER,
            risk TEXT,
            PRIMARY KEY (ticker, year, risk_number)
        )
    ''')
    
    conn.commit()

def import_data():
    db_path = "nasdaq100.db"
    conn = sqlite3.connect(db_path)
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
        
        # Convert total_cash to float if possible
        try:
            total_cash_val = float(total_cash)
        except (ValueError, TypeError):
            total_cash_val = None
            
        metrics = data.get("metrics", {})
        
        # We process years from 2001 to 2025
        for year_val in range(2001, 2026):
            year_str = str(year_val)
            
            # 1. Financial History
            if year_str in metrics:
                m = metrics[year_str]
                rev = m.get("revenue")
                net = m.get("net_profit")
                gm = m.get("gross_margin")
                cash = m.get("cash")
                
                # Dynamic metadata resolution for other tables
                qual_meta = metadata.get_metadata(ticker, company_name, sector, industry, year=year_str)
                
                # Determine employees: only for latest year in cache, otherwise None
                latest_year_in_cache = sorted(data.get("years", []), key=lambda y: int(y), reverse=True)[0]
                emp_count = employees if year_str == latest_year_in_cache else None
                if emp_count == "N/A":
                    emp_count = None
                
                cursor.execute('''
                    INSERT INTO financial_history (ticker, company_name, sector, industry, employees, total_cash, year, revenue, net_profit, gross_margin, cash)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (ticker, company_name, sector, industry, emp_count, total_cash_val, year_val, rev, net, gm, cash))
                
                # 2. Regional Breakdown
                regions = qual_meta.get("regions", [])
                for r in regions:
                    pct = r.get("percentage", 0)
                    reg_rev = rev * (pct / 100.0) if rev is not None else None
                    cursor.execute('''
                        INSERT OR REPLACE INTO regional_breakdown (ticker, company_name, year, region, percentage, regional_revenue, trend)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                    ''', (ticker, company_name, year_val, r.get("name"), pct, reg_rev, r.get("trend")))
                    
                # 3. Segment Breakdown
                segments = qual_meta.get("segments", [])
                for s in segments:
                    pct = s.get("percentage", 0)
                    seg_rev = rev * (pct / 100.0) if rev is not None else None
                    cursor.execute('''
                        INSERT OR REPLACE INTO segment_breakdown (ticker, company_name, year, segment, percentage, segment_revenue, margin)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                    ''', (ticker, company_name, year_val, s.get("name"), pct, seg_rev, s.get("margin")))
                    
                # 4. Milestone
                milestones = qual_meta.get("timeline", [])
                event_val = ""
                for entry in milestones:
                    if int(entry.get("year", 0)) == year_val:
                        event_val = entry.get("event", "")
                        break
                cursor.execute('''
                    INSERT OR REPLACE INTO milestone (ticker, company_name, year, event)
                    VALUES (?, ?, ?, ?)
                ''', (ticker, company_name, year_val, event_val))
                
                # 5. Risks
                risks_list = qual_meta.get("risks", [])
                for idx, r_text in enumerate(risks_list):
                    cursor.execute('''
                        INSERT OR REPLACE INTO risks (ticker, company_name, year, risk_number, risk)
                        VALUES (?, ?, ?, ?, ?)
                    ''', (ticker, company_name, year_val, idx + 1, r_text))
                    
    conn.commit()
    conn.close()
    print("Database successfully generated and populated.")

if __name__ == "__main__":
    import_data()
