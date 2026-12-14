import os
import threading
from flask import Flask, abort, jsonify, request, send_file, send_from_directory

import generate_excel
import sec_client
import zacks_loader

app = Flask(__name__, static_folder="static", static_url_path="")

SEC = sec_client.SECClient()


def _warm_caches_async() -> None:
    """Load Zacks CP and SEC CIK ticker map into memory in the background on boot."""
    try:
        zacks_loader.load_zacks_universe()
    except Exception:
        pass
    try:
        SEC.get_cik_map()
    except Exception:
        pass


threading.Thread(target=_warm_caches_async, daemon=True).start()


def _resolve_zacks_record(symbol: str):
    cleaned = (symbol or "").strip().upper()
    if not cleaned:
        abort(400, description="Ticker symbol is required.")
    rec = zacks_loader.get_zacks_ticker(cleaned)
    return cleaned, rec


@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.route("/api/info")
def api_info():
    facets = zacks_loader.get_facets()
    cik_ready = False
    sec_mapped_count = 0
    try:
        cik_map = SEC.get_cik_map()
        cik_ready = True
        records = zacks_loader.load_zacks_universe()
        sec_mapped_count = sum(1 for r in records if SEC.lookup_cik(r["ticker"]) is not None)
    except Exception:
        cik_ready = False

    return jsonify(
        {
            "universe_total": facets["total"],
            "sec_mapped_total": sec_mapped_count,
            "sec_cik_ready": cik_ready,
            "exchanges": facets["exchanges"],
            "countries": facets["countries"],
            "user_agent": SEC.user_agent,
            "cache": SEC._bundle_cache.stats(),
            "local_storage_mode": "disabled (direct memory stream)",
        }
    )


@app.route("/api/listings")
def api_listings():
    q = request.args.get("q", "")
    exchange = request.args.get("exchange", "")
    country = request.args.get("country", "")
    sec_only = request.args.get("sec_only", "false").lower() in ("1", "true", "yes")
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 50, type=int)

    # Ensure CIK map is loaded if possible (non-fatal if network unavailable)
    cik_lookup = None
    try:
        SEC.get_cik_map()
        cik_lookup = SEC.lookup_cik
    except Exception:
        cik_lookup = None

    result = zacks_loader.search_zacks_universe(
        query=q,
        exchange=exchange,
        country=country,
        sec_only=sec_only,
        cik_lookup=cik_lookup,
        page=page,
        per_page=per_page,
    )
    return jsonify(result)


@app.route("/api/ticker/<path:symbol>")
def api_ticker_detail(symbol: str):
    ticker, rec = _resolve_zacks_record(symbol)
    fast = request.args.get("fast", "0") == "1"
    try:
        bundle = SEC.fetch_company_bundle(
            ticker,
            zacks_rec=rec,
            include_insiders=True,
            include_10k_risks=not fast,
        )
        return jsonify(bundle)
    except Exception as exc:
        abort(500, description=str(exc))


@app.route("/api/ticker/<path:symbol>/excel")
def download_ticker_excel(symbol: str):
    ticker, rec = _resolve_zacks_record(symbol)
    year = request.args.get("year")
    fast = request.args.get("fast", "0") == "1"
    try:
        bundle = SEC.fetch_company_bundle(
            ticker,
            zacks_rec=rec,
            include_insiders=True,
            include_10k_risks=not fast,
        )
        excel_buf = generate_excel.generate_sec_excel_bytes(bundle, target_year=year)
        history = bundle.get("financial_history", [])
        latest_year = history[0]["year"] if history else "Latest"
        suffix = f"_{year}" if year else f"_{latest_year}"
        safe_ticker = ticker.replace("/", "_").replace("\\", "_")
        filename = f"{safe_ticker}_Financial_History{suffix}.xlsx"

        return send_file(
            excel_buf,
            as_attachment=True,
            download_name=filename,
            mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
    except Exception as exc:
        abort(500, description=str(exc))


@app.route("/api/settings/user-agent", methods=["POST"])
def update_user_agent():
    body = request.get_json(silent=True) or {}
    ua = (body.get("user_agent") or "").strip()
    if not ua or "@" not in ua:
        return jsonify({"error": "Provide a valid SEC User-Agent like 'CompanyName email@domain.com'."}), 400
    SEC.set_user_agent(ua)
    return jsonify({"status": "ok", "user_agent": SEC.user_agent})


@app.route("/api/upload-zacks", methods=["POST"])
def upload_zacks():
    file = request.files.get("file")
    if not file or not file.filename:
        return jsonify({"error": "No file uploaded."}), 400
    try:
        records = zacks_loader.load_zacks_from_bytes(file.filename, file.read())
        facets = zacks_loader.get_facets()
        return jsonify({"status": "ok", "loaded": len(records), "exchanges": facets["exchanges"]})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/api/cache/clear", methods=["POST"])
def clear_cache():
    SEC._bundle_cache.clear()
    SEC._sub_cache.clear()
    return jsonify({"status": "ok", "cache": SEC._bundle_cache.stats()})


if __name__ == "__main__":
    zacks_loader.load_zacks_universe()
    port = int(os.environ.get("PORT", 7860))
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug, threaded=True)
