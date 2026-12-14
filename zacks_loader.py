import csv
import io
import os
import threading
from typing import Any, Dict, List, Optional, Tuple

import openpyxl

DEFAULT_ZACKS_PATH = os.environ.get(
    "ZACKS_CP_PATH",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "zacks_cp.xlsx"),
)
USA_ONLY = os.environ.get("ZACKS_USA_ONLY", "0") == "1"

_LOCK = threading.Lock()
_UNIVERSE_CACHE: Optional[List[Dict[str, Any]]] = None
_BY_TICKER: Dict[str, Dict[str, Any]] = {}
_EXCHANGES: List[str] = []
_COUNTRIES: List[str] = []


def _clean_cell(val: Any) -> str:
    if val is None:
        return ""
    s = str(val).strip()
    if s.upper() == "NULL":
        return ""
    return s


def _normalize_ticker_key(ticker: str) -> str:
    return ticker.strip().upper().replace(".", "-")


def _build_address(row: Dict[str, str]) -> str:
    parts = [
        row.get("address_line_1", ""),
        row.get("address_line_2", ""),
        row.get("city", ""),
        row.get("state_code", ""),
        row.get("country_code", ""),
    ]
    return ", ".join(p for p in parts if p)


def _rows_from_xlsx(source: Any) -> List[Tuple[Any, ...]]:
    wb = openpyxl.load_workbook(source, read_only=True, data_only=True)
    try:
        ws = wb.active
        return list(ws.iter_rows(values_only=True))
    finally:
        wb.close()


def _rows_from_csv(text: str) -> List[Tuple[Any, ...]]:
    reader = csv.reader(io.StringIO(text))
    return [tuple(r) for r in reader]


def _parse_rows(raw_rows: List[Tuple[Any, ...]]) -> List[Dict[str, Any]]:
    if not raw_rows:
        return []
    headers = [(_clean_cell(h).lower() if h is not None else "") for h in raw_rows[0]]
    records: List[Dict[str, Any]] = []
    seen = set()

    for r in raw_rows[1:]:
        row_map: Dict[str, str] = {}
        for idx, col in enumerate(headers):
            if not col:
                continue
            val = r[idx] if idx < len(r) else None
            row_map[col] = _clean_cell(val)

        ticker = (row_map.get("ticker") or "").upper()
        if not ticker or ticker in seen:
            continue
        country = (row_map.get("country_code") or "").upper()
        if USA_ONLY and country != "US":
            continue
        seen.add(ticker)

        comp_name = row_map.get("comp_name_2") or row_map.get("comp_name") or ticker
        record: Dict[str, Any] = {
            "ticker": ticker,
            "norm_ticker": _normalize_ticker_key(ticker),
            "comp_name": row_map.get("comp_name") or comp_name,
            "comp_name_2": row_map.get("comp_name_2") or comp_name,
            "company": comp_name,
            "exchange": row_map.get("exchange", ""),
            "currency_code": row_map.get("currency_code", ""),
            "comp_desc": row_map.get("comp_desc", ""),
            "address_line_1": row_map.get("address_line_1", ""),
            "address_line_2": row_map.get("address_line_2", ""),
            "city": row_map.get("city", ""),
            "state_code": row_map.get("state_code", ""),
            "country_code": row_map.get("country_code", ""),
            "address": _build_address(row_map),
            # Precomputed lowercase search blob for fast substring filtering
            "_search": " ".join(
                part.lower()
                for part in (
                    ticker,
                    row_map.get("comp_name", ""),
                    row_map.get("comp_name_2", ""),
                    row_map.get("exchange", ""),
                    row_map.get("city", ""),
                    row_map.get("state_code", ""),
                    row_map.get("country_code", ""),
                )
                if part
            ),
        }
        records.append(record)

    return records


def load_zacks_universe(
    path: Optional[str] = None,
    force: bool = False,
) -> List[Dict[str, Any]]:
    global _UNIVERSE_CACHE, _BY_TICKER, _EXCHANGES, _COUNTRIES

    with _LOCK:
        if _UNIVERSE_CACHE is not None and not force:
            return _UNIVERSE_CACHE

        target = path or DEFAULT_ZACKS_PATH
        if not os.path.exists(target):
            _UNIVERSE_CACHE = []
            _BY_TICKER = {}
            _EXCHANGES = []
            _COUNTRIES = []
            return _UNIVERSE_CACHE

        ext = os.path.splitext(target)[1].lower()
        if ext in (".csv", ".txt"):
            with open(target, "r", encoding="utf-8-sig", errors="replace") as f:
                raw_rows = _rows_from_csv(f.read())
        else:
            raw_rows = _rows_from_xlsx(target)

        return _store_records(_parse_rows(raw_rows))


def load_zacks_from_bytes(filename: str, data: bytes) -> List[Dict[str, Any]]:
    """Replace the in-memory Zacks CP universe from an uploaded .xlsx or .csv without storing files on disk."""
    with _LOCK:
        ext = os.path.splitext(filename or "")[1].lower()
        if ext in (".csv", ".txt"):
            raw_rows = _rows_from_csv(data.decode("utf-8-sig", errors="replace"))
        else:
            raw_rows = _rows_from_xlsx(io.BytesIO(data))
        return _store_records(_parse_rows(raw_rows))


def _store_records(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    global _UNIVERSE_CACHE, _BY_TICKER, _EXCHANGES, _COUNTRIES
    _UNIVERSE_CACHE = records
    _BY_TICKER = {}
    exchanges = set()
    countries = set()

    for rec in records:
        _BY_TICKER[rec["ticker"]] = rec
        _BY_TICKER.setdefault(rec["norm_ticker"], rec)
        if rec["exchange"]:
            exchanges.add(rec["exchange"])
        if rec["country_code"]:
            countries.add(rec["country_code"])

    _EXCHANGES = sorted(exchanges)
    _COUNTRIES = sorted(countries)
    return _UNIVERSE_CACHE


def get_zacks_ticker(symbol: str) -> Optional[Dict[str, Any]]:
    load_zacks_universe()
    key = (symbol or "").strip().upper()
    if key in _BY_TICKER:
        return _BY_TICKER[key]
    return _BY_TICKER.get(_normalize_ticker_key(key))


def get_facets() -> Dict[str, Any]:
    records = load_zacks_universe()
    return {
        "total": len(records),
        "exchanges": list(_EXCHANGES),
        "countries": list(_COUNTRIES),
    }


def search_zacks_universe(
    query: str = "",
    exchange: str = "",
    country: str = "",
    sec_only: bool = False,
    cik_lookup: Optional[Dict[str, Any]] = None,
    page: int = 1,
    per_page: int = 50,
) -> Dict[str, Any]:
    records = load_zacks_universe()
    q = (query or "").strip().lower()
    ex = (exchange or "").strip()
    cc = (country or "").strip().upper()

    filtered: List[Dict[str, Any]] = []
    exact_matches: List[Dict[str, Any]] = []
    prefix_matches: List[Dict[str, Any]] = []
    other_matches: List[Dict[str, Any]] = []

    for rec in records:
        if ex and rec["exchange"] != ex:
            continue
        if cc and rec["country_code"].upper() != cc:
            continue

        sec_info = None
        if cik_lookup is not None:
            sec_info = cik_lookup(rec["ticker"])
            if sec_only and not sec_info:
                continue

        if not q:
            filtered.append((rec, sec_info))
            continue

        t_low = rec["ticker"].lower()
        if t_low == q:
            exact_matches.append((rec, sec_info))
        elif t_low.startswith(q):
            prefix_matches.append((rec, sec_info))
        elif q in rec["_search"]:
            other_matches.append((rec, sec_info))

    ordered = (exact_matches + prefix_matches + other_matches) if q else filtered
    total = len(ordered)
    per_page = max(1, min(int(per_page), 200))
    total_pages = max(1, (total + per_page - 1) // per_page)
    page = max(1, min(int(page), total_pages))

    start = (page - 1) * per_page
    end = start + per_page
    page_items = []
    for rec, sec_info in ordered[start:end]:
        if sec_info is None and cik_lookup is not None:
            sec_info = cik_lookup(rec["ticker"])
        page_items.append(
            {
                "ticker": rec["ticker"],
                "company": rec["company"],
                "comp_name": rec["comp_name"],
                "exchange": rec["exchange"] or (sec_info.get("exchange", "") if sec_info else ""),
                "currency_code": rec["currency_code"],
                "city": rec["city"],
                "state_code": rec["state_code"],
                "country_code": rec["country_code"],
                "address": rec["address"],
                "comp_desc": rec["comp_desc"],
                "cik": sec_info.get("cik_str", "") if sec_info else "",
                "has_sec": bool(sec_info),
            }
        )

    return {
        "items": page_items,
        "total": total,
        "page": page,
        "per_page": per_page,
        "total_pages": total_pages,
    }
