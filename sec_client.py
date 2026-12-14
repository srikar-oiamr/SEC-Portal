from collections import OrderedDict
from datetime import datetime
import os
import re
import threading
import time
from typing import Any, Callable, Dict, List, Optional, Tuple
import xml.etree.ElementTree as ET

from lxml import html as lxml_html
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

DEFAULT_USER_AGENT = os.environ.get(
    "SEC_USER_AGENT",
    "OIAMR Option Insights Markets and Research research@oiamr.com",
)

SEC_TICKERS_EXCHANGE_URL = "https://www.sec.gov/files/company_tickers_exchange.json"
SEC_SUBMISSIONS_URL = "https://data.sec.gov/submissions/CIK{cik}.json"
SEC_COMPANYFACTS_URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"

ANNUAL_FORMS = {"10-K", "10-K/A", "20-F", "20-F/A", "40-F", "40-F/A"}

# 8-K Material Item Codes (SEC Form 8-K standard classification)
ITEM_8K_DESCRIPTIONS: Dict[str, str] = {
    "1.01": "Entry into Material Agreement",
    "1.02": "Termination of Material Agreement",
    "1.03": "Bankruptcy or Receivership",
    "1.04": "Mine Safety Disclosure",
    "1.05": "Material Cybersecurity Incident",
    "2.01": "Acquisition or Disposition of Assets",
    "2.02": "Results of Operations & Financial Condition (Earnings)",
    "2.03": "Creation of Direct Financial Obligation",
    "2.04": "Triggering Events / Acceleration of Obligation",
    "2.05": "Costs Associated with Exit or Disposal Activities",
    "2.06": "Material Impairments",
    "3.01": "Notice of Delisting or Failure to Satisfy Listing Rule",
    "3.02": "Unregistered Sales of Equity Securities",
    "3.03": "Material Modification to Rights of Security Holders",
    "4.01": "Changes in Registrant's Certifying Accountant",
    "4.02": "Non-Reliance on Previously Issued Financial Statements",
    "5.01": "Changes in Control of Registrant",
    "5.02": "Departure/Election of Directors or Principal Officers",
    "5.03": "Amendments to Articles/Bylaws or Fiscal Year Change",
    "5.05": "Amendments to Code of Ethics",
    "5.07": "Submission of Matters to a Vote of Security Holders",
    "5.08": "Shareholder Nominations",
    "7.01": "Regulation FD Disclosure",
    "8.01": "Other Material Events",
    "9.01": "Financial Statements and Exhibits",
}

HIGH_SIGNAL_8K_ITEMS = {
    "1.01", "1.02", "1.03", "1.05", "2.01", "2.02", "2.04",
    "2.05", "2.06", "3.01", "4.01", "4.02", "5.01", "5.02",
}

RISK_8K_ITEMS = {"1.02", "1.03", "1.05", "2.04", "2.05", "2.06", "3.01", "4.01", "4.02"}

FORM4_TX_CODES = {
    "P": "Open-Market Purchase",
    "S": "Open-Market Sale",
    "M": "Option Exercise",
    "A": "Grant / Award",
    "F": "Tax Withholding",
    "G": "Gift",
    "D": "Disposition to Issuer",
    "C": "Conversion of Derivative",
    "J": "Other Acquisition/Disposition",
}

# Concept priority lists per financial line item (us-gaap + ifrs-full)
DURATION_CONCEPTS: Dict[str, List[Tuple[str, str]]] = {
    "revenue": [
        ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
        ("us-gaap", "RevenueFromContractWithCustomerIncludingAssessedTax"),
        ("us-gaap", "Revenues"),
        ("us-gaap", "SalesRevenueNet"),
        ("us-gaap", "SalesRevenueGoodsNet"),
        ("us-gaap", "SalesRevenueServicesNet"),
        ("us-gaap", "InterestAndDividendIncomeOperating"),
        ("us-gaap", "InterestIncomeOperating"),
        ("ifrs-full", "Revenue"),
        ("ifrs-full", "RevenueFromContractsWithCustomers"),
    ],
    "net_income": [
        ("us-gaap", "NetIncomeLoss"),
        ("us-gaap", "ProfitLoss"),
        ("us-gaap", "NetIncomeLossAvailableToCommonStockholdersBasic"),
        ("ifrs-full", "ProfitLoss"),
        ("ifrs-full", "ProfitLossAttributableToOwnersOfParent"),
    ],
    "gross_profit": [
        ("us-gaap", "GrossProfit"),
        ("ifrs-full", "GrossProfit"),
    ],
    "cost_of_revenue": [
        ("us-gaap", "CostOfRevenue"),
        ("us-gaap", "CostOfGoodsAndServicesSold"),
        ("us-gaap", "CostOfGoodsSold"),
        ("us-gaap", "CostOfServices"),
        ("ifrs-full", "CostOfSales"),
    ],
    "operating_cash_flow": [
        ("us-gaap", "NetCashProvidedByUsedInOperatingActivities"),
        ("us-gaap", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"),
        ("ifrs-full", "CashFlowsFromUsedInOperatingActivities"),
    ],
    "capex": [
        ("us-gaap", "PaymentsToAcquirePropertyPlantAndEquipment"),
        ("us-gaap", "PaymentsToAcquireProductiveAssets"),
        ("us-gaap", "CapitalExpendituresIncurredButNotYetPaid"),
        ("ifrs-full", "PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities"),
    ],
    "buybacks_usd": [
        ("us-gaap", "PaymentsForRepurchaseOfCommonStock"),
        ("us-gaap", "StockRepurchasedDuringPeriodValue"),
        ("us-gaap", "TreasuryStockValueAcquiredCostMethod"),
        ("us-gaap", "PaymentsForRepurchaseOfEquity"),
        ("ifrs-full", "PaymentsToAcquireOrRedeemEntitysShares"),
    ],
    "buybacks_shares": [
        ("us-gaap", "StockRepurchasedDuringPeriodShares"),
        ("us-gaap", "TreasuryStockSharesAcquired"),
    ],
    "dividends_usd": [
        ("us-gaap", "PaymentsOfDividendsCommonStock"),
        ("us-gaap", "PaymentsOfDividends"),
        ("ifrs-full", "DividendsPaidClassifiedAsFinancingActivities"),
    ],
    "eps_diluted": [
        ("us-gaap", "EarningsPerShareDiluted"),
        ("ifrs-full", "DilutedEarningsLossPerShare"),
    ],
}

INSTANT_CONCEPTS: Dict[str, List[Tuple[str, str]]] = {
    "cash": [
        ("us-gaap", "CashAndCashEquivalentsAtCarryingValue"),
        ("us-gaap", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"),
        ("us-gaap", "Cash"),
        ("us-gaap", "CashAndDueFromBanks"),
        ("ifrs-full", "CashAndCashEquivalents"),
    ],
    "total_assets": [
        ("us-gaap", "Assets"),
        ("ifrs-full", "Assets"),
    ],
    "total_liabilities": [
        ("us-gaap", "Liabilities"),
        ("ifrs-full", "Liabilities"),
    ],
    "stockholders_equity": [
        ("us-gaap", "StockholdersEquity"),
        ("us-gaap", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"),
        ("ifrs-full", "Equity"),
    ],
    "long_term_debt": [
        ("us-gaap", "LongTermDebtNoncurrent"),
        ("us-gaap", "LongTermDebt"),
        ("us-gaap", "DebtAndCapitalLeaseObligations"),
        ("ifrs-full", "NoncurrentPortionOfNoncurrentBorrowings"),
    ],
    "shares_outstanding": [
        ("dei", "EntityCommonStockSharesOutstanding"),
        ("us-gaap", "CommonStockSharesOutstanding"),
    ],
}


class _TTLCache:
    def __init__(self, maxsize: int = 250, ttl_seconds: int = 3600):
        self.maxsize = maxsize
        self.ttl = ttl_seconds
        self._data: "OrderedDict[str, Tuple[float, Any]]" = OrderedDict()
        self._lock = threading.Lock()

    def get(self, key: str) -> Optional[Any]:
        with self._lock:
            item = self._data.get(key)
            if item is None:
                return None
            ts, value = item
            if time.time() - ts > self.ttl:
                self._data.pop(key, None)
                return None
            self._data.move_to_end(key)
            return value

    def set(self, key: str, value: Any) -> None:
        with self._lock:
            self._data[key] = (time.time(), value)
            self._data.move_to_end(key)
            while len(self._data) > self.maxsize:
                self._data.popitem(last=False)

    def clear(self) -> None:
        with self._lock:
            self._data.clear()

    def stats(self) -> Dict[str, int]:
        with self._lock:
            return {"entries": len(self._data), "maxsize": self.maxsize, "ttl_seconds": self.ttl}


def sic_to_sector_industry(sic: Optional[str], sic_desc: Optional[str]) -> Tuple[str, str]:
    industry = (sic_desc or "").strip()
    if not sic:
        return ("Unclassified", industry or "SEC Registrant")
    try:
        code = int(str(sic).strip())
    except ValueError:
        return ("Unclassified", industry or "SEC Registrant")

    if 100 <= code <= 999:
        sector = "Basic Materials & Agriculture"
    elif 1000 <= code <= 1499:
        sector = "Energy & Basic Materials"
    elif 1500 <= code <= 1799:
        sector = "Industrials"
    elif code in (2833, 2834, 2835, 2836) or 3841 <= code <= 3851:
        sector = "Healthcare"
    elif 3570 <= code <= 3579 or 3660 <= code <= 3679 or 3812 <= code <= 3829:
        sector = "Technology"
    elif 2000 <= code <= 2199:
        sector = "Consumer Defensive"
    elif 2200 <= code <= 2599 or 3000 <= code <= 3199 or 3710 <= code <= 3716:
        sector = "Consumer Cyclical"
    elif 2000 <= code <= 3999:
        sector = "Industrials"
    elif 4800 <= code <= 4899:
        sector = "Communication Services"
    elif 4900 <= code <= 4999:
        sector = "Utilities"
    elif 4000 <= code <= 4799:
        sector = "Industrials"
    elif 5000 <= code <= 5199:
        sector = "Industrials"
    elif 5200 <= code <= 5999:
        sector = "Consumer Cyclical"
    elif 6000 <= code <= 6799:
        sector = "Real Estate" if code in (6500, 6510, 6512, 6519, 6531, 6552, 6798) else "Financial Services"
    elif 7370 <= code <= 7379:
        sector = "Technology"
    elif 8000 <= code <= 8099:
        sector = "Healthcare"
    elif 7000 <= code <= 8999:
        sector = "Services"
    else:
        sector = "Conglomerate / Other"

    return (sector, industry or f"SIC {code}")


def _parse_date(date_str: Optional[str]) -> Optional[datetime]:
    if not date_str:
        return None
    try:
        return datetime.strptime(date_str[:10], "%Y-%m-%d")
    except ValueError:
        return None


def _pick_unit_entries(units: Dict[str, List[Dict[str, Any]]], prefer_shares: bool = False) -> Tuple[str, List[Dict[str, Any]]]:
    if not units:
        return ("", [])
    if prefer_shares:
        for key in ("shares", "SHARES"):
            if key in units:
                return (key, units[key])
    else:
        for key in ("USD", "USD/shares", "EUR", "CAD", "GBP", "JPY", "CNY"):
            if key in units:
                return (key, units[key])
    first_key = next(iter(units.keys()))
    return (first_key, units[first_key])


def _extract_annual_series(
    facts: Dict[str, Any],
    concept_candidates: List[Tuple[str, str]],
    is_duration: bool,
    prefer_shares: bool = False,
) -> Dict[int, Dict[str, Any]]:
    """
    Merge XBRL facts cleanly across tag priority order.
    For duration facts, accept 280..400 day periods on 10-K/20-F/40-F filings so Q1-Q3 YTD numbers
    are excluded. Later restatements override earlier filings for the same year.
    """
    year_map: Dict[int, Dict[str, Any]] = {}

    for priority_idx, (ns, tag) in enumerate(concept_candidates):
        concept = facts.get(ns, {}).get(tag)
        if not concept:
            continue
        unit_name, entries = _pick_unit_entries(concept.get("units", {}), prefer_shares=prefer_shares)
        for item in entries:
            form = str(item.get("form", "")).upper()
            if form not in ANNUAL_FORMS:
                continue

            end_str = item.get("end")
            end_dt = _parse_date(end_str)
            if not end_dt:
                continue

            if is_duration:
                start_dt = _parse_date(item.get("start"))
                if not start_dt:
                    continue
                days = (end_dt - start_dt).days
                if days < 280 or days > 400:
                    continue

            val = item.get("val")
            if val is None or not isinstance(val, (int, float)):
                continue

            # Anchor annual period by fiscal year when reasonable, else period end year
            fy = item.get("fy")
            year = end_dt.year
            if isinstance(fy, int) and abs(fy - end_dt.year) <= 1 and end_dt.month <= 3:
                # Jan-Mar FY ends typically belong to prior calendar year in comparative views
                year = fy if fy == end_dt.year - 1 else end_dt.year

            filed_str = str(item.get("filed", ""))
            existing = year_map.get(year)
            candidate = {
                "year": year,
                "val": float(val),
                "unit": unit_name,
                "end": end_str,
                "filed": filed_str,
                "form": form,
                "tag": f"{ns}:{tag}",
                "priority": priority_idx,
            }

            if existing is None:
                year_map[year] = candidate
            else:
                # Prefer higher-priority concept when tags overlap; for same priority, prefer newer end/filed date
                if priority_idx < existing["priority"]:
                    year_map[year] = candidate
                elif priority_idx == existing["priority"]:
                    if (end_str, filed_str) > (existing["end"], existing["filed"]):
                        year_map[year] = candidate

    return year_map


def _build_sec_doc_url(cik_int: int, accession: str, primary_doc: str) -> str:
    acc_clean = (accession or "").replace("-", "")
    if not acc_clean or not primary_doc:
        return f"https://www.sec.gov/edgar/browse/?CIK={str(cik_int).zfill(10)}"
    # Some SEC submissions entries prepend xslF345X05/ for HTML display; strip for raw XML when needed
    return f"https://www.sec.gov/Archives/edgar/data/{cik_int}/{acc_clean}/{primary_doc}"


def _format_8k_items(items_raw: Any) -> Tuple[str, str]:
    if not items_raw:
        return ("", "")
    if isinstance(items_raw, str):
        codes = [x.strip() for x in items_raw.split(",") if x.strip()]
    else:
        codes = [str(x).strip() for x in items_raw if str(x).strip()]
    descs = [ITEM_8K_DESCRIPTIONS.get(c, f"Item {c}") for c in codes]
    return (", ".join(codes), "; ".join(descs))


class SECClient:
    def __init__(self, user_agent: Optional[str] = None):
        self.user_agent = (user_agent or DEFAULT_USER_AGENT).strip()
        self._rate_lock = threading.Lock()
        self._last_req_ts = 0.0
        self._min_interval = 0.125  # max ~8 req/sec (SEC limit is 10 req/sec)

        self.session = requests.Session()
        retry = Retry(
            total=3,
            backoff_factor=0.6,
            status_forcelist=(429, 500, 502, 503, 504),
            allowed_methods=("GET",),
        )
        adapter = HTTPAdapter(max_retries=retry, pool_connections=16, pool_maxsize=16)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

        self._cik_cache = _TTLCache(maxsize=2, ttl_seconds=12 * 3600)
        self._bundle_cache = _TTLCache(maxsize=250, ttl_seconds=3600)
        self._sub_cache = _TTLCache(maxsize=350, ttl_seconds=3600)

    def set_user_agent(self, user_agent: str) -> None:
        cleaned = (user_agent or "").strip()
        if cleaned:
            self.user_agent = cleaned
            self._bundle_cache.clear()

    def _get(self, url: str, timeout: int = 15, stream: bool = False) -> requests.Response:
        with self._rate_lock:
            now = time.monotonic()
            wait = self._min_interval - (now - self._last_req_ts)
            if wait > 0:
                time.sleep(wait)
            self._last_req_ts = time.monotonic()

        headers = {
            "User-Agent": self.user_agent,
            "Accept-Encoding": "gzip, deflate",
            "Accept": "application/json, text/xml, text/html, */*",
        }
        resp = self.session.get(url, headers=headers, timeout=timeout, stream=stream)
        resp.raise_for_status()
        return resp

    def get_cik_map(self, force: bool = False) -> Dict[str, Dict[str, Any]]:
        if not force:
            cached = self._cik_cache.get("cik_map")
            if cached is not None:
                return cached

        resp = self._get(SEC_TICKERS_EXCHANGE_URL, timeout=20)
        payload = resp.json()
        fields = payload.get("fields", [])
        data = payload.get("data", [])

        idx = {name: i for i, name in enumerate(fields)}
        cik_i = idx.get("cik", 0)
        name_i = idx.get("name", 1)
        tick_i = idx.get("ticker", 2)
        ex_i = idx.get("exchange", 3)

        mapping: Dict[str, Dict[str, Any]] = {}
        for row in data:
            raw_ticker = str(row[tick_i] or "").strip().upper()
            if not raw_ticker:
                continue
            cik_num = int(row[cik_i])
            entry = {
                "cik": cik_num,
                "cik_str": str(cik_num).zfill(10),
                "name": str(row[name_i] or "").strip(),
                "ticker": raw_ticker,
                "exchange": str(row[ex_i] or "").strip(),
            }
            mapping.setdefault(raw_ticker, entry)
            mapping.setdefault(raw_ticker.replace(".", "-"), entry)
            mapping.setdefault(raw_ticker.replace("-", "."), entry)

        self._cik_cache.set("cik_map", mapping)
        return mapping

    def lookup_cik(self, symbol: str) -> Optional[Dict[str, Any]]:
        key = (symbol or "").strip().upper()
        if not key:
            return None
        try:
            cik_map = self.get_cik_map()
        except Exception:
            return None
        for candidate in (key, key.replace(".", "-"), key.replace("-", ".")):
            if candidate in cik_map:
                return cik_map[candidate]
        return None

    def get_submissions(self, cik_str: str) -> Dict[str, Any]:
        cached = self._sub_cache.get(cik_str)
        if cached is not None:
            return cached
        url = SEC_SUBMISSIONS_URL.format(cik=cik_str)
        data = self._get(url, timeout=15).json()
        self._sub_cache.set(cik_str, data)
        return data

    def get_companyfacts(self, cik_str: str) -> Dict[str, Any]:
        url = SEC_COMPANYFACTS_URL.format(cik=cik_str)
        return self._get(url, timeout=20).json()

    def _parse_recent_filings(self, sub: Dict[str, Any], cik_int: int) -> List[Dict[str, Any]]:
        recent = sub.get("filings", {}).get("recent", {})
        forms = recent.get("form", [])
        f_dates = recent.get("filingDate", [])
        r_dates = recent.get("reportDate", [])
        accs = recent.get("accessionNumber", [])
        docs = recent.get("primaryDocument", [])
        descs = recent.get("primaryDocDescription", [])
        items_list = recent.get("items", [])

        rows: List[Dict[str, Any]] = []
        n = len(forms)
        for i in range(n):
            form = str(forms[i] or "")
            acc = str(accs[i] or "") if i < len(accs) else ""
            doc = str(docs[i] or "") if i < len(docs) else ""
            raw_items = items_list[i] if i < len(items_list) else ""
            item_codes, item_summary = _format_8k_items(raw_items)
            desc = str(descs[i] or "") if i < len(descs) else ""
            summary = item_summary or desc or form

            rows.append(
                {
                    "filing_date": str(f_dates[i] or "") if i < len(f_dates) else "",
                    "report_date": str(r_dates[i] or "") if i < len(r_dates) else "",
                    "form": form,
                    "items": item_codes,
                    "item_list": [x.strip() for x in item_codes.split(",") if x.strip()],
                    "summary": summary,
                    "accession_number": acc,
                    "primary_document": doc,
                    "sec_url": _build_sec_doc_url(cik_int, acc, doc),
                }
            )
        return rows

    def _fetch_form4_trades(
        self, filings: List[Dict[str, Any]], cik_int: int, limit: int = 8
    ) -> List[Dict[str, Any]]:
        form4_rows = [f for f in filings if f["form"] in ("4", "4/A")][:limit]
        trades: List[Dict[str, Any]] = []

        for f in form4_rows:
            doc = f["primary_document"]
            # Submissions primaryDocument often points to xslF345X05/file.xml; raw XML strips the xsl directory
            raw_doc = doc.split("/")[-1] if "/" in doc else doc
            if not raw_doc.lower().endswith(".xml"):
                continue
            xml_url = _build_sec_doc_url(cik_int, f["accession_number"], raw_doc)
            try:
                resp = self._get(xml_url, timeout=10)
                root = ET.fromstring(resp.content)
            except Exception:
                continue

            owners = []
            roles = []
            for ro in root.findall(".//reportingOwner"):
                name = (ro.findtext(".//rptOwnerName") or "").strip()
                if name:
                    owners.append(name)
                title = (ro.findtext(".//officerTitle") or "").strip()
                if title:
                    roles.append(title)
                else:
                    flags = []
                    if (ro.findtext(".//isDirector") or "").strip() in ("1", "true", "True"):
                        flags.append("Director")
                    if (ro.findtext(".//isOfficer") or "").strip() in ("1", "true", "True"):
                        flags.append("Officer")
                    if (ro.findtext(".//isTenPercentOwner") or "").strip() in ("1", "true", "True"):
                        flags.append("10% Owner")
                    if flags:
                        roles.append(", ".join(flags))

            owner_str = "; ".join(owners) or "Insider"
            role_str = "; ".join(roles) or "Reporting Owner"
            aff_flag = (root.findtext(".//aff10b5One") or "").strip()
            is_10b5_1 = "Yes" if aff_flag in ("1", "true", "True") else "No"

            for tx in root.findall(".//nonDerivativeTable/nonDerivativeTransaction"):
                tx_date = (tx.findtext(".//transactionDate/value") or f["filing_date"]).strip()
                code = (tx.findtext(".//transactionCoding/transactionCode") or "").strip().upper()
                shares_txt = (tx.findtext(".//transactionAmounts/transactionShares/value") or "").strip()
                price_txt = (tx.findtext(".//transactionAmounts/transactionPricePerShare/value") or "").strip()
                after_txt = (tx.findtext(".//postTransactionAmounts/sharesOwnedFollowingTransaction/value") or "").strip()
                acq_disp = (tx.findtext(".//transactionAmounts/transactionAcquiredDisposedCode/value") or "").strip().upper()

                try:
                    shares = float(shares_txt) if shares_txt else None
                except ValueError:
                    shares = None
                try:
                    price = float(price_txt) if price_txt else None
                except ValueError:
                    price = None
                try:
                    shares_after = float(after_txt) if after_txt else None
                except ValueError:
                    shares_after = None

                value = round(shares * price, 2) if (shares is not None and price is not None) else None
                tx_label = FORM4_TX_CODES.get(code, code or ("Acquired" if acq_disp == "A" else "Disposed"))

                trades.append(
                    {
                        "filing_date": f["filing_date"],
                        "tx_date": tx_date,
                        "owner": owner_str,
                        "role": role_str,
                        "code": code,
                        "type": tx_label,
                        "acq_disp": acq_disp,
                        "shares": shares,
                        "price": price,
                        "value": value,
                        "shares_after": shares_after,
                        "is_10b5_1": is_10b5_1,
                        "sec_url": f["sec_url"],
                    }
                )
        return trades

    def _fetch_10k_risks(
        self, filings: List[Dict[str, Any]], cik_int: int, max_risks: int = 12
    ) -> Tuple[Optional[int], List[str]]:
        annual = next(
            (f for f in filings if f["form"] in ("10-K", "20-F", "40-F") and f["primary_document"]),
            None,
        )
        if not annual:
            return (None, [])

        year = int(annual["filing_date"][:4]) if annual["filing_date"] else None
        if annual.get("report_date") and len(annual["report_date"]) >= 4:
            try:
                year = int(annual["report_date"][:4])
            except ValueError:
                pass

        doc = annual["primary_document"]
        if not doc.lower().endswith((".htm", ".html")):
            return (year, [])

        url = _build_sec_doc_url(cik_int, annual["accession_number"], doc)
        try:
            resp = self._get(url, timeout=12, stream=True)
            chunks = []
            total = 0
            limit_bytes = 3_500_000
            for chunk in resp.iter_content(chunk_size=131072):
                if not chunk:
                    continue
                chunks.append(chunk)
                total += len(chunk)
                if total >= limit_bytes:
                    break
            raw_html = b"".join(chunks).decode("utf-8", errors="ignore")
        except Exception:
            return (year, [])

        try:
            # Preserve block boundaries so inline-XBRL <div>/<p> sections split into clean lines
            spaced_html = re.sub(
                r"</?(?:div|p|br|tr|li|h[1-6])[^>]*>",
                "\n",
                raw_html,
                flags=re.IGNORECASE,
            )
            doc_tree = lxml_html.fromstring(spaced_html.encode("utf-8", errors="ignore"))
            raw_text = doc_tree.text_content().replace("\xa0", " ")
            lines = [re.sub(r"\s+", " ", ln).strip() for ln in raw_text.splitlines()]
            lines = [ln for ln in lines if ln]
        except Exception:
            return (year, [])

        # Locate Item 1A Risk Factors section (skip short Table of Contents mentions)
        start_idx = None
        for i, ln in enumerate(lines):
            combined = ln
            if re.match(r"^item\s*1a\.?$", ln, re.IGNORECASE) and i + 1 < len(lines):
                combined = f"{ln} {lines[i + 1]}"
            if re.match(r"^item\s*1a\.?\s*[-—:]?\s*risk\s+factors", combined, re.IGNORECASE):
                lookahead = " ".join(lines[i + 1 : i + 10])
                if len(lookahead) > 220 and not re.search(r"item\s*1b\.?\s*unresolved", lookahead[:120], re.IGNORECASE):
                    start_idx = i + 1
                    break
                if start_idx is None:
                    start_idx = i + 1

        if start_idx is None:
            return (year, [])

        risks: List[str] = []
        seen = set()
        for ln in lines[start_idx : start_idx + 500]:
            if re.match(r"^item\s*(1b|1c|2)\b", ln, re.IGNORECASE):
                break
            if not (25 <= len(ln) <= 240):
                continue
            low = ln.lower()
            if low.startswith(("table of contents", "page ", "part i", "the following summarizes", "this section should be read")):
                continue
            if sum(c.isalpha() for c in ln) < 18:
                continue
            if re.search(
                r"(risk|adverse|uncertain|competit|regulat|cyber|supply|debt|litigat|macro|tariff|inflation|ai|tax|privacy|depend|fluctuat|fail|loss|volatil|disrupt|intellect|economic)",
                ln,
                re.IGNORECASE,
            ):
                if low not in seen:
                    seen.add(low)
                    risks.append(ln)
                    if len(risks) >= max_risks:
                        break

        return (year, risks)

    def fetch_company_bundle(
        self,
        symbol: str,
        zacks_rec: Optional[Dict[str, Any]] = None,
        include_insiders: bool = True,
        include_10k_risks: bool = True,
    ) -> Dict[str, Any]:
        ticker = (symbol or "").strip().upper()
        cache_key = f"{ticker}:{int(include_insiders)}:{int(include_10k_risks)}"
        cached = self._bundle_cache.get(cache_key)
        if cached is not None:
            return cached

        cik_map_loaded = False
        try:
            self.get_cik_map()
            cik_map_loaded = True
        except Exception:
            cik_map_loaded = False

        cik_entry = self.lookup_cik(ticker) if cik_map_loaded else None
        company_name = (
            (zacks_rec or {}).get("company")
            or (cik_entry or {}).get("name")
            or ticker
        )

        if not cik_entry:
            bundle = self._build_non_sec_bundle(ticker, company_name, zacks_rec)
            if not cik_map_loaded:
                bundle["sec_errors"] = ["SEC EDGAR unavailable (offline or blocked network)."]
            else:
                # Only cache genuine non-SEC tickers when CIK map actually loaded
                self._bundle_cache.set(cache_key, bundle)
            return bundle

        cik_int = cik_entry["cik"]
        cik_str = cik_entry["cik_str"]

        sub: Dict[str, Any] = {}
        facts_json: Dict[str, Any] = {}
        sec_errors: List[str] = []

        try:
            sub = self.get_submissions(cik_str)
        except Exception as exc:
            sec_errors.append(f"submissions: {exc}")

        try:
            facts_json = self.get_companyfacts(cik_str)
        except Exception as exc:
            sec_errors.append(f"companyfacts: {exc}")

        sec_name = (sub.get("name") or cik_entry.get("name") or company_name).strip()
        sic = str(sub.get("sic") or "").strip()
        sic_desc = str(sub.get("sicDescription") or "").strip()
        sector, industry = sic_to_sector_industry(sic, sic_desc)

        filings = self._parse_recent_filings(sub, cik_int) if sub else []

        # XBRL statement assembly
        facts = facts_json.get("facts", {})
        dur_series: Dict[str, Dict[int, Dict[str, Any]]] = {
            key: _extract_annual_series(
                facts,
                tags,
                is_duration=True,
                prefer_shares=(key == "buybacks_shares"),
            )
            for key, tags in DURATION_CONCEPTS.items()
        }
        inst_series: Dict[str, Dict[int, Dict[str, Any]]] = {
            key: _extract_annual_series(
                facts,
                tags,
                is_duration=False,
                prefer_shares=(key == "shares_outstanding"),
            )
            for key, tags in INSTANT_CONCEPTS.items()
        }

        all_years = sorted(
            set().union(
                dur_series["revenue"].keys(),
                dur_series["net_income"].keys(),
                inst_series["total_assets"].keys(),
                inst_series["cash"].keys(),
                dur_series["buybacks_usd"].keys(),
            )
        )

        history_rows: List[Dict[str, Any]] = []
        buyback_rows: List[Dict[str, Any]] = []
        currency = (zacks_rec or {}).get("currency_code") or "USD"

        for y in all_years:
            rev_d = dur_series["revenue"].get(y)
            ni_d = dur_series["net_income"].get(y)
            gp_d = dur_series["gross_profit"].get(y)
            cor_d = dur_series["cost_of_revenue"].get(y)
            cash_d = inst_series["cash"].get(y)
            ocf_d = dur_series["operating_cash_flow"].get(y)
            capex_d = dur_series["capex"].get(y)
            bb_usd_d = dur_series["buybacks_usd"].get(y)
            bb_sh_d = dur_series["buybacks_shares"].get(y)
            div_d = dur_series["dividends_usd"].get(y)
            assets_d = inst_series["total_assets"].get(y)
            debt_d = inst_series["long_term_debt"].get(y)
            eq_d = inst_series["stockholders_equity"].get(y)
            sh_d = inst_series["shares_outstanding"].get(y)
            eps_d = dur_series["eps_diluted"].get(y)

            rev = rev_d["val"] if rev_d else None
            ni = ni_d["val"] if ni_d else None
            cash = cash_d["val"] if cash_d else None
            gp = gp_d["val"] if gp_d else (rev - cor_d["val"] if (rev is not None and cor_d) else None)
            gm = round((gp / rev) * 100.0, 2) if (gp is not None and rev and rev > 0) else None

            ocf = ocf_d["val"] if ocf_d else None
            capex = abs(capex_d["val"]) if capex_d else None
            fcf = (ocf - capex) if (ocf is not None and capex is not None) else None
            bb_usd = abs(bb_usd_d["val"]) if bb_usd_d else None
            div_usd = abs(div_d["val"]) if div_d else None
            total_returned = (
                (bb_usd or 0.0) + (div_usd or 0.0)
                if (bb_usd is not None or div_usd is not None)
                else None
            )

            period_end = (
                (rev_d or ni_d or assets_d or cash_d or bb_usd_d or {}).get("end", "")
            )
            form_used = (rev_d or ni_d or assets_d or cash_d or bb_usd_d or {}).get("form", "10-K")
            if rev_d and rev_d.get("unit"):
                currency = rev_d["unit"]

            history_rows.append(
                {
                    "year": y,
                    "ticker": ticker,
                    "company": sec_name,
                    "sector": sector,
                    "industry": industry,
                    "employees": None,
                    "revenue": rev,
                    "net_income": ni,
                    "gross_profit": gp,
                    "gross_margin": gm,
                    "cash": cash,
                    "operating_cash_flow": ocf,
                    "capex": capex,
                    "free_cash_flow": fcf,
                    "total_assets": assets_d["val"] if assets_d else None,
                    "long_term_debt": debt_d["val"] if debt_d else None,
                    "stockholders_equity": eq_d["val"] if eq_d else None,
                    "shares_outstanding": sh_d["val"] if sh_d else None,
                    "eps_diluted": eps_d["val"] if eps_d else None,
                    "currency": currency,
                    "period_end": period_end,
                    "form": form_used,
                }
            )

            if any(v is not None for v in (bb_usd, bb_sh_d, div_usd, ocf, capex)):
                buyback_rows.append(
                    {
                        "year": y,
                        "ticker": ticker,
                        "company": sec_name,
                        "period_end": period_end,
                        "form": form_used,
                        "buybacks_usd": bb_usd,
                        "buybacks_shares": bb_sh_d["val"] if bb_sh_d else None,
                        "dividends_usd": div_usd,
                        "operating_cash_flow": ocf,
                        "capex": capex,
                        "free_cash_flow": fcf,
                        "total_capital_returned": total_returned,
                    }
                )

        # Milestone Timeline from SEC filings (8-K material events, 10-K/20-F annual filings, S-1/SC 13D)
        milestones: List[Dict[str, Any]] = []
        for f in filings:
            form = f["form"]
            year_val = int(f["filing_date"][:4]) if f["filing_date"][:4].isdigit() else None
            if form in ("10-K", "20-F", "40-F"):
                milestones.append(
                    {
                        "year": year_val,
                        "date": f["filing_date"],
                        "form": form,
                        "event": f"[{f['filing_date']}] Filed {form} Annual Report (Period end {f['report_date'] or 'N/A'})",
                        "sec_url": f["sec_url"],
                    }
                )
            elif form in ("8-K", "8-K/A") and any(c in HIGH_SIGNAL_8K_ITEMS for c in f["item_list"]):
                milestones.append(
                    {
                        "year": year_val,
                        "date": f["filing_date"],
                        "form": form,
                        "event": f"[{f['filing_date']}] 8-K ({f['items']}): {f['summary']}",
                        "sec_url": f["sec_url"],
                    }
                )
            elif form in ("S-1", "S-1/A", "SC 13D", "SC 13D/A"):
                milestones.append(
                    {
                        "year": year_val,
                        "date": f["filing_date"],
                        "form": form,
                        "event": f"[{f['filing_date']}] Filed {form}: {f['summary']}",
                        "sec_url": f["sec_url"],
                    }
                )
            if len(milestones) >= 40:
                break

        # Major Holders (13D / 13G / Form 144)
        holder_filings: List[Dict[str, Any]] = []
        for f in filings:
            if f["form"].startswith(("SC 13D", "SC 13G", "SCHEDULE 13", "144")):
                kind = (
                    "Activist / >5% Stake (13D)"
                    if "13D" in f["form"]
                    else "Passive >5% Stake (13G)"
                    if "13G" in f["form"]
                    else "Proposed Affiliate Sale (Form 144)"
                )
                holder_filings.append(
                    {
                        "filing_date": f["filing_date"],
                        "form": f["form"],
                        "category": kind,
                        "summary": f["summary"],
                        "accession_number": f["accession_number"],
                        "sec_url": f["sec_url"],
                    }
                )
            if len(holder_filings) >= 25:
                break

        insider_trades = self._fetch_form4_trades(filings, cik_int, limit=8) if include_insiders else []

        # Major Risks from 8-K risk-item flags + optional 10-K Item 1A extraction
        risk_rows: List[Dict[str, Any]] = []
        for f in filings:
            if f["form"].startswith("8-K") and any(c in RISK_8K_ITEMS for c in f["item_list"]):
                y_val = int(f["filing_date"][:4]) if f["filing_date"][:4].isdigit() else None
                risk_rows.append(
                    {
                        "year": y_val,
                        "source": f"8-K ({f['items']})",
                        "risk": f"[{f['filing_date']}] {f['summary']}",
                    }
                )

        if include_10k_risks:
            r_year, extracted_10k_risks = self._fetch_10k_risks(filings, cik_int, max_risks=12)
            for txt in extracted_10k_risks:
                risk_rows.append(
                    {
                        "year": r_year or (all_years[-1] if all_years else datetime.utcnow().year),
                        "source": "10-K Item 1A",
                        "risk": txt,
                    }
                )

        if not risk_rows:
            latest_y = all_years[-1] if all_years else datetime.utcnow().year
            risk_rows.append(
                {
                    "year": latest_y,
                    "source": "SEC EDGAR Note",
                    "risk": "No Item 1A risks or 8-K risk alerts parsed automatically; inspect latest 10-K/20-F on SEC EDGAR.",
                }
            )

        # Addresses from SEC submissions + Zacks CP fallback
        biz_addr = sub.get("addresses", {}).get("business", {}) if sub else {}
        sec_addr = ", ".join(
            str(x).strip()
            for x in (
                biz_addr.get("street1"),
                biz_addr.get("street2"),
                biz_addr.get("city"),
                biz_addr.get("stateOrCountry"),
                biz_addr.get("zipCode"),
            )
            if x
        )

        profile = {
            "ticker": ticker,
            "company": sec_name,
            "zacks_name": (zacks_rec or {}).get("comp_name_2", ""),
            "exchange": (zacks_rec or {}).get("exchange") or cik_entry.get("exchange", ""),
            "currency": currency,
            "cik": cik_str,
            "has_sec": True,
            "sic": sic,
            "sic_description": sic_desc,
            "sector": sector,
            "industry": industry,
            "entity_type": sub.get("entityType", ""),
            "filer_category": sub.get("category", ""),
            "fiscal_year_end": sub.get("fiscalYearEnd", ""),
            "state_of_inc": sub.get("stateOfIncorporation", ""),
            "website": sub.get("website", "") or sub.get("investorWebsite", ""),
            "phone": sub.get("phone", ""),
            "address": (zacks_rec or {}).get("address") or sec_addr,
            "sec_business_address": sec_addr,
            "description": (zacks_rec or {}).get("comp_desc", ""),
            "edgar_url": f"https://www.sec.gov/edgar/browse/?CIK={cik_str}",
            "former_names": [
                f"{fn.get('name', '')} (until {str(fn.get('to', ''))[:10]})"
                for fn in (sub.get("formerNames") or [])[:5]
                if fn.get("name")
            ],
        }

        # Sort financial history & buybacks descending for UI, excel generator chooses ordering
        history_desc = sorted(history_rows, key=lambda r: r["year"], reverse=True)
        buybacks_desc = sorted(buyback_rows, key=lambda r: r["year"], reverse=True)

        bundle = {
            "ticker": ticker,
            "company": sec_name,
            "has_sec": True,
            "profile": profile,
            "financial_history": history_desc,
            "buybacks": buybacks_desc,
            "filings": filings[:80],
            "milestones": milestones,
            "risks": risk_rows,
            "insiders": insider_trades,
            "major_holders": holder_filings,
            "sec_errors": sec_errors,
            "fetched_at": datetime.utcnow().isoformat() + "Z",
        }
        if len(sec_errors) < 2:
            self._bundle_cache.set(cache_key, bundle)
        return bundle

    def _build_non_sec_bundle(
        self,
        ticker: str,
        company_name: str,
        zacks_rec: Optional[Dict[str, Any]],
    ) -> Dict[str, Any]:
        exchange = (zacks_rec or {}).get("exchange", "")
        currency = (zacks_rec or {}).get("currency_code", "")
        address = (zacks_rec or {}).get("address", "")
        desc = (zacks_rec or {}).get("comp_desc", "")
        country = (zacks_rec or {}).get("country_code", "")
        is_index = ticker.endswith(".X") or exchange in (
            "Dow Jones Indices",
            "NASD_IND",
            "Global Index Data Service (GIDS)",
        ) or ticker in ("INDU", "TRAN", "COMPX")

        reason_msg = (
            f"{ticker} ({company_name}) is a benchmark market index ({exchange or 'Index'}), not an SEC-reporting operating company, so SEC EDGAR has no 10-K/XBRL/Form 4 filings for it."
            if is_index
            else f"No SEC EDGAR CIK mapped for {ticker} ({exchange or 'OTC/Foreign'}). Zacks profile exported cleanly."
        )

        profile = {
            "ticker": ticker,
            "company": company_name,
            "zacks_name": (zacks_rec or {}).get("comp_name_2", ""),
            "exchange": exchange,
            "currency": currency,
            "cik": "",
            "has_sec": False,
            "is_index": is_index,
            "sic": "",
            "sic_description": "",
            "sector": "Market Index" if is_index else "OTC / Foreign / Non-SEC",
            "industry": exchange or "Non-SEC Listed",
            "entity_type": "Market Index (No SEC Filings)" if is_index else "Non-SEC / OTC / Foreign",
            "filer_category": "",
            "fiscal_year_end": "",
            "state_of_inc": country,
            "website": "",
            "phone": "",
            "address": address,
            "sec_business_address": "",
            "description": desc,
            "edgar_url": f"https://www.sec.gov/edgar/searchedgar/companysearch?q={ticker}",
            "former_names": [],
        }

        return {
            "ticker": ticker,
            "company": company_name,
            "has_sec": False,
            "profile": profile,
            "financial_history": [],
            "buybacks": [],
            "filings": [],
            "milestones": [
                {
                    "year": datetime.utcnow().year,
                    "date": "",
                    "form": "N/A",
                    "event": reason_msg,
                    "sec_url": profile["edgar_url"],
                }
            ],
            "risks": [
                {
                    "year": datetime.utcnow().year,
                    "source": "SEC Mapping Note",
                    "risk": reason_msg,
                }
            ],
            "insiders": [],
            "major_holders": [],
            "sec_errors": [reason_msg],
            "fetched_at": datetime.utcnow().isoformat() + "Z",
        }
