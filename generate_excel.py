import io
from typing import Any, Dict, List, Optional

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

try:
    import metadata as legacy_metadata
except Exception:
    legacy_metadata = None

NAVY_BANNER_FILL = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
HEADER_FILL = PatternFill(start_color="2F5597", end_color="2F5597", fill_type="solid")
ZEBRA_FILL = PatternFill(start_color="F2F6F9", end_color="F2F6F9", fill_type="solid")
WHITE_FILL = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")

BANNER_FONT = Font(name="Segoe UI", size=14, bold=True, color="FFFFFF")
HEADER_FONT = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
DATA_FONT = Font(name="Segoe UI", size=10, color="000000")

THIN_BORDER = Border(
    left=Side(style="thin", color="D9D9D9"),
    right=Side(style="thin", color="D9D9D9"),
    top=Side(style="thin", color="D9D9D9"),
    bottom=Side(style="thin", color="D9D9D9"),
)

CURRENCY_HEADERS = {
    "Revenue",
    "Net Income",
    "Cash on Hand",
    "Regional Revenue ($)",
    "Segment Revenue ($)",
    "Share Buybacks ($)",
    "Dividends Paid ($)",
    "Operating Cash Flow ($)",
    "CapEx ($)",
    "Free Cash Flow ($)",
    "Total Capital Returned ($)",
    "Total Assets ($)",
    "Long-Term Debt ($)",
    "Total Value ($)",
}
PRICE_HEADERS = {"Price ($)", "EPS (Diluted)"}
PERCENT_HEADERS = {
    "Gross Margin",
    "Revenue Share (%)",
    "Segment Margin (%)",
}
INTEGER_HEADERS = {
    "Year",
    "Risk Number",
    "Employees",
    "Shares Repurchased",
    "Shares",
    "Shares After",
}
CENTER_HEADERS = {"Ticker", "Year", "Risk Number", "Form", "Code", "10b5-1", "Filing Date", "Report Date", "Period End"}
WRAP_HEADERS = {
    "Event / Milestone",
    "Major Risk",
    "Event / Description",
    "Value",
    "Role / Detail",
    "Insider / Form",
    "SEC Document URL",
}


def _write_styled_sheet(
    wb: openpyxl.Workbook,
    sheet_name: str,
    headers: List[str],
    rows: List[List[Any]],
    banner_title: Optional[str] = None,
) -> None:
    ws = wb.create_sheet(title=sheet_name[:31])
    num_cols = max(1, len(headers))

    # Row 1: Navy banner (exact AAPL format)
    ws.cell(row=1, column=1, value=banner_title or sheet_name)
    if num_cols > 1:
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=num_cols)
    for col_idx in range(1, num_cols + 1):
        c = ws.cell(row=1, column=col_idx)
        c.fill = NAVY_BANNER_FILL
        c.font = BANNER_FONT
        c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 35

    # Row 2: Column headers
    for col_idx, h in enumerate(headers, start=1):
        c = ws.cell(row=2, column=col_idx, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.border = THIN_BORDER
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[2].height = 26

    # Rows 3+: Data rows
    for r_offset, row_vals in enumerate(rows):
        row_num = 3 + r_offset
        fill = ZEBRA_FILL if r_offset % 2 == 1 else WHITE_FILL
        max_lines = 1

        for col_idx, h in enumerate(headers, start=1):
            val = row_vals[col_idx - 1] if col_idx - 1 < len(row_vals) else None
            c = ws.cell(row=row_num, column=col_idx, value=val)
            c.font = DATA_FONT
            c.fill = fill
            c.border = THIN_BORDER

            if h in WRAP_HEADERS:
                c.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
                if isinstance(val, str) and len(val) > 85:
                    max_lines = max(max_lines, min(8, (len(val) // 75) + 1))
            elif h in CENTER_HEADERS and isinstance(val, (int, str)):
                c.alignment = Alignment(horizontal="center", vertical="center")
            elif isinstance(val, (int, float)) and not isinstance(val, bool):
                c.alignment = Alignment(horizontal="right", vertical="center")
            else:
                c.alignment = Alignment(horizontal="left", vertical="center")

            if isinstance(val, (int, float)) and not isinstance(val, bool):
                if h in CURRENCY_HEADERS:
                    c.number_format = "\\$#,##0"
                elif h in PRICE_HEADERS:
                    c.number_format = "\\$#,##0.00"
                elif h in PERCENT_HEADERS:
                    c.number_format = '0.0"%"'
                elif h == "Year" or h == "Risk Number":
                    c.number_format = "0"
                elif h in INTEGER_HEADERS:
                    c.number_format = "#,##0"

        ws.row_dimensions[row_num].height = max(20, max_lines * 15 + 6)

    # Auto-fit columns cleanly
    for col_idx, h in enumerate(headers, start=1):
        col_letter = get_column_letter(col_idx)
        max_len = len(str(h))
        for r_idx in range(3, 3 + len(rows)):
            cell_val = ws.cell(row=r_idx, column=col_idx).value
            if cell_val is not None:
                s = str(cell_val)
                if h in WRAP_HEADERS:
                    max_len = max(max_len, min(len(s), 75))
                else:
                    max_len = max(max_len, min(len(s), 44))
        ws.column_dimensions[col_letter].width = max(max_len + 4, 12)

    ws.freeze_panes = "A3"
    if rows:
        ws.auto_filter.ref = f"A2:{get_column_letter(num_cols)}{2 + len(rows)}"


def _build_legacy_regional_segment_rows(
    ticker: str,
    company: str,
    history_rows: List[Dict[str, Any]],
) -> Optional[Dict[str, List[List[Any]]]]:
    """Use curated custom splits when ticker exists in legacy metadata; otherwise return None."""
    if legacy_metadata is None:
        return None
    custom = getattr(legacy_metadata, "CUSTOM_METADATA", {}).get(ticker.upper())
    if not custom or not history_rows:
        return None

    reg_rows: List[List[Any]] = []
    seg_rows: List[List[Any]] = []
    hist_by_year = {r["year"]: r for r in history_rows}
    custom_reg_hist = custom.get("regional_history", {})
    custom_seg_hist = custom.get("segment_history", {})
    base_regions = custom.get("regions", [])
    base_segments = custom.get("segments", [])

    if not (custom_reg_hist or custom_seg_hist or base_regions or base_segments):
        return None

    sorted_years = sorted(hist_by_year.keys())
    reg_keys = sorted(custom_reg_hist.keys()) if custom_reg_hist else []
    seg_keys = sorted(custom_seg_hist.keys()) if custom_seg_hist else []

    for y in sorted_years:
        rev = hist_by_year[y].get("revenue") or 0
        if reg_keys:
            pick_ry = max([k for k in reg_keys if k <= y], default=reg_keys[0])
            for region, share, trend in custom_reg_hist[pick_ry]:
                reg_rows.append(
                    [ticker, company, y, region, share, (rev * (share / 100.0)) if rev else None, trend]
                )
        elif base_regions:
            for item in base_regions:
                share = item.get("percentage")
                reg_rows.append(
                    [
                        ticker,
                        company,
                        y,
                        item.get("name", ""),
                        share,
                        (rev * (share / 100.0)) if (rev and share is not None) else None,
                        item.get("trend", "Reference Split"),
                    ]
                )

        if seg_keys:
            pick_sy = max([k for k in seg_keys if k <= y], default=seg_keys[0])
            for segment, share, margin in custom_seg_hist[pick_sy]:
                seg_rows.append(
                    [ticker, company, y, segment, share, (rev * (share / 100.0)) if rev else None, margin]
                )
        elif base_segments:
            for item in base_segments:
                share = item.get("percentage")
                seg_rows.append(
                    [
                        ticker,
                        company,
                        y,
                        item.get("name", ""),
                        share,
                        (rev * (share / 100.0)) if (rev and share is not None) else None,
                        item.get("margin"),
                    ]
                )

    return {"regional": reg_rows, "segment": seg_rows}


def generate_sec_excel_bytes(
    bundle: Dict[str, Any],
    target_year: Optional[str] = None,
) -> io.BytesIO:
    """
    Build a styled 9-sheet SEC Portal workbook in memory (io.BytesIO) with ZERO disk writes.
    Preserves exact 5 core sheets first:
      1. Financial History
      2. Regional Breakdown
      3. Segment Breakdown
      4. Milestone Timeline
      5. Major Risks
    Followed by SEC Portal sheets:
      6. Company Profile
      7. Share Buybacks & Capital
      8. SEC Filings & 8-K Events
      9. Insiders & Major Holders
    """
    wb = openpyxl.Workbook()
    # Remove default sheet once populated
    default_ws = wb.active

    ticker = bundle["ticker"]
    company = bundle["company"]
    profile = bundle.get("profile", {})
    history = list(bundle.get("financial_history", []))
    buybacks = list(bundle.get("buybacks", []))
    filings = list(bundle.get("filings", []))
    milestones = list(bundle.get("milestones", []))
    risks = list(bundle.get("risks", []))
    insiders = list(bundle.get("insiders", []))
    major_holders = list(bundle.get("major_holders", []))

    year_filter: Optional[int] = None
    if target_year and str(target_year).strip().isdigit():
        year_filter = int(str(target_year).strip())

    # Sort ascending by Year in Sheet 1 to match AAPL_Financial_History_2025.xlsx format
    history_asc = sorted(history, key=lambda r: r["year"])
    if year_filter is not None:
        filtered = [r for r in history_asc if r["year"] == year_filter]
        if filtered:
            history_asc = filtered

    # 1. Financial History (exact AAPL columns)
    fin_headers = [
        "Ticker",
        "Company Name",
        "Sector",
        "Industry",
        "Employees",
        "Revenue",
        "Net Income",
        "Gross Margin",
        "Cash on Hand",
        "Year",
    ]
    fin_rows: List[List[Any]] = []
    for r in history_asc:
        fin_rows.append(
            [
                ticker,
                company,
                r.get("sector") or profile.get("sector", ""),
                r.get("industry") or profile.get("industry", ""),
                r.get("employees"),
                r.get("revenue"),
                r.get("net_income"),
                r.get("gross_margin"),
                r.get("cash"),
                r.get("year"),
            ]
        )
    if not fin_rows:
        fin_rows.append(
            [
                ticker,
                company,
                profile.get("sector", ""),
                profile.get("industry", ""),
                None,
                None,
                None,
                None,
                None,
                year_filter or "",
            ]
        )
    _write_styled_sheet(wb, "Financial History", fin_headers, fin_rows, "Financial History")

    # 2 & 3. Regional Breakdown & Segment Breakdown (exact columns)
    reg_headers = [
        "Ticker",
        "Company Name",
        "Year",
        "Region",
        "Revenue Share (%)",
        "Regional Revenue ($)",
        "Trend",
    ]
    seg_headers = [
        "Ticker",
        "Company Name",
        "Year",
        "Segment",
        "Revenue Share (%)",
        "Segment Revenue ($)",
        "Segment Margin (%)",
    ]

    latest_year = history_asc[-1]["year"] if history_asc else (year_filter or "")
    legacy_splits = _build_legacy_regional_segment_rows(ticker, company, history_asc)

    if legacy_splits and legacy_splits["regional"]:
        reg_rows = legacy_splits["regional"]
    else:
        reg_rows = [
            [
                ticker,
                company,
                latest_year,
                "Not segmented in SEC companyfacts XBRL (see 10-K/20-F footnote)",
                None,
                None,
                "SEC 10-K Note",
            ]
        ]

    if legacy_splits and legacy_splits["segment"]:
        seg_rows = legacy_splits["segment"]
    else:
        seg_rows = [
            [
                ticker,
                company,
                latest_year,
                "Not segmented in SEC companyfacts XBRL (see 10-K/20-F footnote)",
                None,
                None,
                None,
            ]
        ]

    _write_styled_sheet(wb, "Regional Breakdown", reg_headers, reg_rows, "Regional Breakdown")
    _write_styled_sheet(wb, "Segment Breakdown", seg_headers, seg_rows, "Segment Breakdown")

    # 4. Milestone Timeline (exact columns, sourced from SEC filings / 8-K events)
    ms_headers = ["Ticker", "Company Name", "Year", "Event / Milestone"]
    ms_rows: List[List[Any]] = []
    for m in sorted(milestones, key=lambda x: (x.get("year") or 0, x.get("date") or "")):
        if year_filter is not None and m.get("year") and m.get("year") != year_filter:
            continue
        ms_rows.append([ticker, company, m.get("year") or "", m.get("event", "")])
    if not ms_rows:
        ms_rows.append([ticker, company, latest_year, "No SEC filing milestones available."])
    _write_styled_sheet(wb, "Milestone Timeline", ms_headers, ms_rows, "Milestone Timeline")

    # 5. Major Risks (exact columns, sourced from SEC 8-K alerts + 10-K Item 1A)
    risk_headers = ["Ticker", "Company Name", "Year", "Risk Number", "Major Risk"]
    risk_rows_excel: List[List[Any]] = []
    for idx, rk in enumerate(risks, start=1):
        txt = rk.get("risk", "")
        src = rk.get("source", "")
        full_txt = f"[{src}] {txt}" if src and not txt.startswith("[") else txt
        risk_rows_excel.append([ticker, company, rk.get("year") or latest_year, idx, full_txt])
    if not risk_rows_excel:
        risk_rows_excel.append([ticker, company, latest_year, 1, "No SEC risk disclosures parsed."])
    _write_styled_sheet(wb, "Major Risks", risk_headers, risk_rows_excel, "Major Risks")

    # 6. Company Profile (Zacks CP + SEC Master Metadata)
    prof_headers = ["Field", "Value"]
    prof_rows = [
        ["Ticker", profile.get("ticker", ticker)],
        ["Company Name (SEC)", profile.get("company", company)],
        ["Company Name (Zacks CP)", profile.get("zacks_name", "")],
        ["Exchange", profile.get("exchange", "")],
        ["Currency", profile.get("currency", "")],
        ["SEC CIK", profile.get("cik", "") or "Not mapped in SEC"],
        ["SIC Code", profile.get("sic", "")],
        ["SIC Industry", profile.get("sic_description", "")],
        ["Sector", profile.get("sector", "")],
        ["Entity Type", profile.get("entity_type", "")],
        ["Filer Category", profile.get("filer_category", "")],
        ["Fiscal Year End", profile.get("fiscal_year_end", "")],
        ["State / Country", profile.get("state_of_inc", "")],
        ["HQ Address (Zacks CP)", profile.get("address", "")],
        ["SEC Business Address", profile.get("sec_business_address", "")],
        ["Website", profile.get("website", "")],
        ["Phone", profile.get("phone", "")],
        ["Former Names", "; ".join(profile.get("former_names", []))],
        ["SEC EDGAR URL", profile.get("edgar_url", "")],
        ["Business Description", profile.get("description", "")],
    ]
    _write_styled_sheet(
        wb,
        "Company Profile",
        prof_headers,
        prof_rows,
        f"{ticker} - Company Profile (SEC + Zacks CP)",
    )

    # 7. Share Buybacks & Capital (SEC XBRL Cash Flow & Capital Return)
    bb_headers = [
        "Ticker",
        "Company Name",
        "Year",
        "Period End",
        "Form",
        "Share Buybacks ($)",
        "Shares Repurchased",
        "Dividends Paid ($)",
        "Operating Cash Flow ($)",
        "CapEx ($)",
        "Free Cash Flow ($)",
        "Total Capital Returned ($)",
    ]
    buybacks_asc = sorted(buybacks, key=lambda r: r["year"])
    bb_rows: List[List[Any]] = [
        [
            ticker,
            company,
            r["year"],
            r.get("period_end", ""),
            r.get("form", ""),
            r.get("buybacks_usd"),
            r.get("buybacks_shares"),
            r.get("dividends_usd"),
            r.get("operating_cash_flow"),
            r.get("capex"),
            r.get("free_cash_flow"),
            r.get("total_capital_returned"),
        ]
        for r in buybacks_asc
    ]
    if not bb_rows:
        bb_rows.append([ticker, company, latest_year, "", "", None, None, None, None, None, None, None])
    _write_styled_sheet(
        wb,
        "Share Buybacks & Capital",
        bb_headers,
        bb_rows,
        f"{ticker} - Share Buybacks & Capital Return",
    )

    # 8. SEC Filings & 8-K Events
    fil_headers = [
        "Ticker",
        "Filing Date",
        "Report Date",
        "Form",
        "8-K Items",
        "Event / Description",
        "Accession Number",
        "SEC Document URL",
    ]
    fil_rows: List[List[Any]] = [
        [
            ticker,
            f.get("filing_date", ""),
            f.get("report_date", ""),
            f.get("form", ""),
            f.get("items", ""),
            f.get("summary", ""),
            f.get("accession_number", ""),
            f.get("sec_url", ""),
        ]
        for f in filings
    ]
    if not fil_rows:
        fil_rows.append([ticker, "", "", "N/A", "", "No SEC filings found for this ticker.", "", profile.get("edgar_url", "")])
    _write_styled_sheet(
        wb,
        "SEC Filings & 8-K Events",
        fil_headers,
        fil_rows,
        f"{ticker} - SEC Filings & 8-K Events",
    )

    # 9. Insiders & Major Holders (Form 4 + Schedule 13D/13G + Form 144)
    ins_headers = [
        "Ticker",
        "Filing Date",
        "Transaction / Category",
        "Insider / Form",
        "Role / Detail",
        "Code",
        "Shares",
        "Price ($)",
        "Total Value ($)",
        "Shares After",
        "10b5-1",
        "SEC Document URL",
    ]
    ins_rows: List[List[Any]] = []
    for tx in insiders:
        ins_rows.append(
            [
                ticker,
                tx.get("tx_date") or tx.get("filing_date", ""),
                tx.get("type", ""),
                tx.get("owner", ""),
                tx.get("role", ""),
                tx.get("code", ""),
                tx.get("shares"),
                tx.get("price"),
                tx.get("value"),
                tx.get("shares_after"),
                tx.get("is_10b5_1", ""),
                tx.get("sec_url", ""),
            ]
        )
    for mh in major_holders:
        ins_rows.append(
            [
                ticker,
                mh.get("filing_date", ""),
                mh.get("category", ""),
                mh.get("form", ""),
                mh.get("summary", ""),
                mh.get("form", ""),
                None,
                None,
                None,
                None,
                "",
                mh.get("sec_url", ""),
            ]
        )
    if not ins_rows:
        ins_rows.append([ticker, "", "SEC Note", "", "No recent Form 4 / 13D / 13G / 144 filings found.", "", None, None, None, None, "", profile.get("edgar_url", "")])
    _write_styled_sheet(
        wb,
        "Insiders & Major Holders",
        ins_headers,
        ins_rows,
        f"{ticker} - Form 4 Insiders & 13D/13G/144",
    )

    # Remove initial empty sheet created by Workbook()
    if default_ws in wb.worksheets and len(wb.worksheets) > 1:
        wb.remove(default_ws)

    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return buf
