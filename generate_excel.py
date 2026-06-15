# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "yfinance",
#     "pandas",
#     "requests",
#     "openpyxl",
#     "lxml",
#     "reportlab",
#     "pypdf",
# ]
# ///

import os
import io
import requests
import pandas as pd
import yfinance as yf
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
import random

# Global requests Session to handle cookies/crumbs and reuse TCP connections
session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
})

import metadata
import generate_reports


def fetch_nasdaq100_list():
    return generate_reports.fetch_nasdaq100_list()

def process_item(item):
    ticker = item["ticker"]
    cache_path = f"data_cache/{ticker}.json"
    import json
    if os.path.exists(cache_path):
        try:
            with open(cache_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data
        except Exception as e:
            print(f"Error loading cache for {ticker}: {e}")
    try:
        data = generate_reports.extract_financial_data(item["ticker"], item["cleaned_ticker"], item["company"], item["sector"])
        return data
    except Exception as e:
        print(f"Error extracting {item['ticker']}: {e}")
        return None

def main():
    print("Fetching Nasdaq-100 components...")
    listings = fetch_nasdaq100_list()
    
    # Pre-initialize Yahoo Finance session crumbs sequentially in the main thread
    print("Pre-initializing Yahoo Finance session cookies/crumbs...")
    for attempt in range(5):
        try:
            dummy = yf.Ticker("AAPL", session=session)
            _ = dummy.info
            print("Yahoo Finance session successfully initialized.")
            break
        except Exception as e:
            if attempt < 4:
                time.sleep(1.0 + attempt * 0.5)
            else:
                print(f"Note: Yahoo Finance session initialization deferred: {e}")
        
    print(f"Discovered {len(listings)} listings. Downloading financial data...")

    results = []
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = {executor.submit(process_item, item): item for item in listings}
        for future in as_completed(futures):
            res = future.result()
            if res:
                ticker = futures[future]["ticker"]
                res["ticker"] = ticker
                results.append(res)
                print(f"  [+] Downloaded data for {ticker}")

    # Build the multi-year rows for Overview, Regions, Segments, and Risks
    overview_rows = []
    regions_rows = []
    segments_rows = []
    timeline_rows = []
    risks_rows = []

    for res in results:
        ticker = res["ticker"]
        company_name = res["company_name"]
        sector = res["sector"]
        industry = res["industry"]
        employees = res["employees"]
        
        # Sort years descending (latest first)
        years = sorted(res["years"], key=lambda y: int(y), reverse=True)
        metrics = res["metrics"]
        
        for yr_str in years:
            year_val = int(yr_str)
            m = metrics[yr_str]
            
            # Get yearly-adjusted segments/regions/risks
            qual_meta_yr = metadata.get_metadata(
                ticker, 
                company_name, 
                sector, 
                industry, 
                year=yr_str
            )
            regions_yr = qual_meta_yr.get("regions", [])
            segments_yr = qual_meta_yr.get("segments", [])
            risks_yr = qual_meta_yr.get("risks", [])
            total_rev = m["revenue"]
            
            # Find milestone for this specific year
            milestone = ""
            for entry in qual_meta_yr.get("timeline", []):
                if int(entry.get("year")) == year_val:
                    milestone = entry.get("event", "")
                    break
            
            # Only populate employees for the latest year to avoid estimating historical counts
            latest_year_in_data = years[0]
            emp_count = employees if yr_str == latest_year_in_data else None
            if emp_count == "N/A":
                emp_count = None

            overview_rows.append({
                "Ticker": ticker,
                "Company Name": company_name,
                "Sector": sector,
                "Industry": industry,
                "Employees": emp_count,
                "Year": year_val,
                "Revenue ($)": total_rev,
                "Net Income ($)": m["net_profit"],
                "Gross Margin (%)": m["gross_margin"],
                "Cash on Hand ($)": m["cash"],
            })

            # Populate regional breakdown sheet data
            for r in regions_yr:
                reg_rev = total_rev * (r["percentage"] / 100.0) if total_rev not in ["N/A", None] else None
                regions_rows.append({
                    "Ticker": ticker,
                    "Company Name": company_name,
                    "Year": year_val,
                    "Region": r["name"],
                    "Revenue Share (%)": r["percentage"],
                    "Regional Revenue ($)": reg_rev,
                    "Trend": r["trend"]
                })

            # Populate segment breakdown sheet data
            for s in segments_yr:
                seg_rev = total_rev * (s["percentage"] / 100.0) if total_rev not in ["N/A", None] else None
                segments_rows.append({
                    "Ticker": ticker,
                    "Company Name": company_name,
                    "Year": year_val,
                    "Segment": s["name"],
                    "Revenue Share (%)": s["percentage"],
                    "Segment Revenue ($)": seg_rev,
                    "Segment Margin (%)": s["margin"]
                })

            # Populate milestone timeline sheet data (2001 - 2025)
            if 2001 <= year_val <= 2025:
                timeline_rows.append({
                    "Ticker": ticker,
                    "Company Name": company_name,
                    "Year": year_val,
                    "Event / Milestone": milestone
                })

            # Populate major risks sheet data
            for idx, r in enumerate(risks_yr):
                risks_rows.append({
                    "Ticker": ticker,
                    "Company Name": company_name,
                    "Year": year_val,
                    "Risk Number": idx + 1,
                    "Major Risk": r
                })

    df = pd.DataFrame(overview_rows)
    df_regions = pd.DataFrame(regions_rows)
    df_segments = pd.DataFrame(segments_rows)
    df_timeline = pd.DataFrame(timeline_rows)
    df_risks = pd.DataFrame(risks_rows)

    # Sort dataframes alphabetically by Ticker, then chronologically descending by Year
    df = df.sort_values(by=["Ticker", "Year"], ascending=[True, False])
    df_regions = df_regions.sort_values(by=["Ticker", "Year", "Region"], ascending=[True, False, True])
    df_segments = df_segments.sort_values(by=["Ticker", "Year", "Segment"], ascending=[True, False, True])
    df_timeline = df_timeline.sort_values(by=["Ticker", "Year"], ascending=[True, False])
    df_risks = df_risks.sort_values(by=["Ticker", "Year", "Risk Number"], ascending=[True, False, True])

    # Save to Excel (multi-sheet)
    excel_path = "nasdaq100_financials_2025.xlsx"
    with pd.ExcelWriter(excel_path) as writer:
        df.to_excel(writer, sheet_name="Overview", index=False)
        df_regions.to_excel(writer, sheet_name="Regional Breakdown", index=False)
        df_segments.to_excel(writer, sheet_name="Segment Breakdown", index=False)
        df_timeline.to_excel(writer, sheet_name="Milestone Timeline", index=False)
        df_risks.to_excel(writer, sheet_name="Major Risks", index=False)
    
    # Visual styling
    style_excel_file(excel_path)
    
    print("==================================================")
    print(f"Excel spreadsheet successfully generated!")
    print(f"Saved at: {os.path.abspath(excel_path)}")
    print("==================================================")

def style_excel_file(excel_path):
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter

    if not os.path.exists(excel_path):
        return

    wb = openpyxl.load_workbook(excel_path)
    
    # Visual Design System
    banner_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid") # Dark steel blue banner
    banner_font = Font(name="Segoe UI", size=14, bold=True, color="FFFFFF")
    
    header_fill = PatternFill(start_color="2F5597", end_color="2F5597", fill_type="solid") # Steel blue for table headers
    header_font = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
    
    zebra_fill = PatternFill(start_color="F2F6F9", end_color="F2F6F9", fill_type="solid")
    white_fill = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
    
    data_font = Font(name="Segoe UI", size=10)
    
    thin_border = Border(
        left=Side(style='thin', color='D9D9D9'),
        right=Side(style='thin', color='D9D9D9'),
        top=Side(style='thin', color='D9D9D9'),
        bottom=Side(style='thin', color='D9D9D9')
    )
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        # Force grid lines to be visible in Excel
        ws.sheet_view.showGridLines = True
        
        # 1. Extract headers from row 1 before inserting the banner
        headers = [cell.value for cell in ws[1]]
        num_cols = ws.max_column
        
        # 2. Insert new row at row 1
        ws.insert_rows(1, 1)
        
        # 3. Merge and style title banner in Row 1
        ws.row_dimensions[1].height = 35
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=num_cols)
        for col_idx in range(1, num_cols + 1):
            cell = ws.cell(row=1, column=col_idx)
            cell.fill = banner_fill
            
        top_cell = ws.cell(row=1, column=1)
        top_cell.value = ws.title
        top_cell.font = banner_font
        top_cell.alignment = Alignment(horizontal="center", vertical="center")
        
        # 4. Style Header Row (now Row 2)
        ws.row_dimensions[2].height = 26
        for cell in ws[2]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = thin_border
            
        # 5. Style Data Rows (now Row 3 onwards) - for all sheets
        num_rows = ws.max_row
        header_lowers = [str(h).lower() if h else "" for h in headers]
        col_widths = [0] * num_cols
        
        for row_idx in range(3, num_rows + 1):
            max_lines = 1
            is_zebra = (row_idx % 2 == 1)
            row_fill = zebra_fill if is_zebra else white_fill
            
            for col_idx, cell in enumerate(ws[row_idx], 1):
                header_lower = header_lowers[col_idx - 1]
                val = cell.value
                
                # Apply custom cell styling (fonts, borders, fills) to all sheets
                cell.font = data_font
                cell.fill = row_fill
                cell.border = thin_border
                
                wrap = False
                val_str = ""
                if val is not None:
                    val_str = str(val)
                    lines_count = len(val_str.split('\n'))
                    if "breakdown" in header_lower or "milestone" in header_lower or "timeline" in header_lower or "risk" in header_lower or len(val_str) > 35:
                        wrap = True
                        estimated_wrap_lines = sum((len(line) // 35) + 1 for line in val_str.split('\n'))
                        lines_count = max(lines_count, estimated_wrap_lines)
                    if lines_count > max_lines:
                        max_lines = lines_count
                
                # Alignments and number formats
                if "ticker" in header_lower or "symbol" in header_lower:
                    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=wrap)
                elif "year" in header_lower:
                    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=wrap)
                    cell.number_format = '0'
                elif "growth" in header_lower or "margin" in header_lower or "share" in header_lower:
                    cell.alignment = Alignment(horizontal="right", vertical="center", wrap_text=wrap)
                    if val is not None and isinstance(val, (int, float)):
                        cell.number_format = '0.0"%"'
                elif ("revenue" in header_lower or "income" in header_lower or "profit" in header_lower or "cash" in header_lower) and "breakdown" not in header_lower:
                    cell.alignment = Alignment(horizontal="right", vertical="center", wrap_text=wrap)
                    if val is not None and isinstance(val, (int, float)):
                        cell.number_format = '$#,##0'
                elif "employees" in header_lower:
                    cell.alignment = Alignment(horizontal="right", vertical="center", wrap_text=wrap)
                    if val is not None and isinstance(val, (int, float)):
                        cell.number_format = '#,##0'
                else:
                    cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=wrap)
                
                # Track max length for column width adjustment
                formatted_val_str = ""
                if val is not None:
                    if ("revenue" in header_lower or "income" in header_lower or "profit" in header_lower or "cash" in header_lower) and "breakdown" not in header_lower:
                        if isinstance(val, (int, float)):
                            formatted_val_str = f"${val:,.0f}"
                        else:
                            formatted_val_str = val_str
                    elif "growth" in header_lower or "margin" in header_lower or "share" in header_lower:
                        if isinstance(val, (int, float)):
                            formatted_val_str = f"{val:.1f}%"
                        else:
                            formatted_val_str = val_str
                    else:
                        formatted_val_str = val_str
                
                cell_max_line_len = max([len(line) for line in formatted_val_str.split('\n')]) if formatted_val_str else 0
                if cell_max_line_len > col_widths[col_idx - 1]:
                    col_widths[col_idx - 1] = cell_max_line_len
            
            # Set dynamic row height based on max lines in the row
            ws.row_dimensions[row_idx].height = max(20, max_lines * 15)
                    
        # 6. Apply column widths directly from pre-computed values
        for col_idx in range(1, num_cols + 1):
            col_letter = get_column_letter(col_idx)
            header_lower = header_lowers[col_idx - 1]
            max_len = col_widths[col_idx - 1]
            if "breakdown" in header_lower or "milestone" in header_lower or "timeline" in header_lower or "event" in header_lower or "risk" in header_lower:
                ws.column_dimensions[col_letter].width = min(max(max_len + 4, 12), 60)
            else:
                ws.column_dimensions[col_letter].width = max(max_len + 4, 12)
            
    wb.save(excel_path)


def generate_ticker_excel(ticker, data, output_path, target_year=None):
    """
    Generates a dedicated Excel file for a single ticker with years from 2001 to 2026 (or filtered by target_year).
    """
    # Retrieve qualitative metadata dynamically
    import metadata
    
    # Identify the latest year in data["years"] (sorted descending, so index 0 is the latest)
    latest_year = data["years"][0] if data.get("years") else None

    rows = []
    # data["years"] is in descending order, we sort it chronologically for Excel time-series
    for yr in sorted(data["years"]):
        if target_year and int(yr) > int(target_year):
            continue
        m = data["metrics"][yr]
        
        # Get yearly-adjusted segments/regions
        qual_meta_yr = metadata.get_metadata(
            ticker, 
            data.get("company_name"), 
            data.get("sector"), 
            data.get("industry"), 
            year=str(yr)
        )
        regions_yr = qual_meta_yr.get("regions", [])
        segments_yr = qual_meta_yr.get("segments", [])
        
        # Only populate employees for the latest year to avoid estimating historical employee counts
        if str(yr) != str(latest_year):
            emp_count = None
        else:
            emp_count = m.get("employees")
            if emp_count is None or emp_count == "N/A":
                emp_count = data.get("employees")
            if emp_count == "N/A":
                emp_count = None
            
        total_rev = m["revenue"]
        
        rows.append({
            "Ticker": ticker,
            "Company Name": data.get("company_name", ""),
            "Sector": data.get("sector", ""),
            "Industry": data.get("industry", ""),
            "Employees": emp_count,
            "Revenue": total_rev,
            "Net Income": m["net_profit"],
            "Gross Margin": m["gross_margin"],
            "Cash on Hand": m["cash"],
            "Year": int(yr),
        })
    df = pd.DataFrame(rows)
    
    # Regional breakdown sheet (chronological for every year)
    regions_rows = []
    # Segment breakdown sheet (chronological for every year)
    segments_rows = []
    # Timeline sheet (chronological for every year from 2001 to 2025)
    timeline_rows = []
    # Risks breakdown sheet (chronological for every year)
    risks_rows = []
    
    for yr in sorted(data["years"]):
        if target_year and int(yr) > int(target_year):
            continue
        m = data["metrics"][yr]
        year_val = int(yr)
        total_rev = m["revenue"]
        
        # Get yearly-adjusted segments/regions/risks
        qual_meta_yr = metadata.get_metadata(
            ticker, 
            data.get("company_name"), 
            data.get("sector"), 
            data.get("industry"), 
            year=str(yr)
        )
        regions_yr = qual_meta_yr.get("regions", [])
        segments_yr = qual_meta_yr.get("segments", [])
        risks_yr = qual_meta_yr.get("risks", [])
        
        for r in regions_yr:
            reg_rev = total_rev * (r["percentage"] / 100.0) if total_rev not in ["N/A", None] else None
            regions_rows.append({
                "Ticker": ticker,
                "Company Name": data.get("company_name", ""),
                "Year": year_val,
                "Region": r["name"],
                "Revenue Share (%)": r["percentage"],
                "Regional Revenue ($)": reg_rev,
                "Trend": r["trend"]
            })
            
        for s in segments_yr:
            seg_rev = total_rev * (s["percentage"] / 100.0) if total_rev not in ["N/A", None] else None
            segments_rows.append({
                "Ticker": ticker,
                "Company Name": data.get("company_name", ""),
                "Year": year_val,
                "Segment": s["name"],
                "Revenue Share (%)": s["percentage"],
                "Segment Revenue ($)": seg_rev,
                "Segment Margin (%)": s["margin"]
            })
            
        if 2001 <= year_val <= 2025:
            milestone_val = ""
            for entry in qual_meta_yr.get("timeline", []):
                if int(entry.get("year")) == year_val:
                    milestone_val = entry.get("event", "")
                    break
            timeline_rows.append({
                "Ticker": ticker,
                "Company Name": data.get("company_name", ""),
                "Year": year_val,
                "Event / Milestone": milestone_val
            })
            
        for idx, r in enumerate(risks_yr):
            risks_rows.append({
                "Ticker": ticker,
                "Company Name": data.get("company_name", ""),
                "Year": year_val,
                "Risk Number": idx + 1,
                "Major Risk": r
            })
            
    df_regions = pd.DataFrame(regions_rows)
    df_segments = pd.DataFrame(segments_rows)
    df_timeline = pd.DataFrame(timeline_rows)
    df_risks = pd.DataFrame(risks_rows)
    
    with pd.ExcelWriter(output_path) as writer:
        df.to_excel(writer, sheet_name="Financial History", index=False)
        if not df_regions.empty:
            df_regions.to_excel(writer, sheet_name="Regional Breakdown", index=False)
        if not df_segments.empty:
            df_segments.to_excel(writer, sheet_name="Segment Breakdown", index=False)
        if not df_timeline.empty:
            df_timeline.to_excel(writer, sheet_name="Milestone Timeline", index=False)
        if not df_risks.empty:
            df_risks.to_excel(writer, sheet_name="Major Risks", index=False)
            
    # Apply beautiful formatting to the generated ticker sheet
    style_excel_file(output_path)

if __name__ == "__main__":
    main()
