# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "flask",
#     "pandas",
#     "yfinance",
#     "reportlab",
#     "requests",
#     "pypdf",
#     "lxml",
#     "openpyxl",
# ]
# ///

import os
import sys
import time
import socket
import subprocess
import threading
import queue
from flask import Flask, jsonify, send_from_directory, Response, abort, request

app = Flask(__name__, static_folder='static', static_url_path='/static')

# Application variables
listings_cache = []
pipeline_status = "idle"  # idle, running, success, failed
log_queue = queue.Queue()
log_history = []
process_lock = threading.Lock()
current_process = None

# Get local LAN IP address
def get_local_ip():
    try:
        # Connects to external IP to determine default routing interface
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

LOCAL_IP = get_local_ip()
PORT = int(os.environ.get("PORT", 5000))

# Cache listings on startup
def load_listings():
    global listings_cache
    print("Pre-fetching Nasdaq-100 constituents list from Wikipedia...")
    try:
        # Import dynamically from generate_reports.py
        import generate_reports
        listings = generate_reports.fetch_nasdaq100_list()
        if listings:
            listings_cache = listings
            print(f"Loaded {len(listings_cache)} listings into memory cache.")
        else:
            raise ValueError("No listings returned.")
    except Exception as e:
        print(f"Error pre-fetching listings: {e}")
        # Fallback empty list
        listings_cache = []

# Subprocess worker thread that runs generate_reports.py and logs output
def run_pipeline():
    global pipeline_status, current_process, log_history
    
    with process_lock:
        pipeline_status = "running"
        log_history = []
        # Clear log queue
        while not log_queue.empty():
            try:
                log_queue.get_nowait()
            except queue.Empty:
                break
                
    def add_log(msg):
        log_history.append(msg)
        log_queue.put(msg)

    add_log(f"SYSTEM: Initiating report generation pipeline process.")
    
    try:
        # Run generate_reports.py as a subprocess using same python executable
        cmd = [sys.executable, "generate_reports.py"]
        
        # Start subprocess with environment that prevents buffering
        env = os.environ.copy()
        env["PYTHONUNBUFFERED"] = "1"
        
        current_process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            env=env,
            cwd=os.path.dirname(os.path.abspath(__file__))
        )
        
        # Read stdout line-by-line in real-time
        for line in iter(current_process.stdout.readline, ''):
            clean_line = line.strip('\r\n')
            if clean_line:
                add_log(clean_line)
                
        current_process.stdout.close()
        return_code = current_process.wait()
        
        if return_code == 0:
            add_log("SYSTEM: PDF reports generated successfully. Initiating Excel spreadsheet generation...")
            cmd_excel = [sys.executable, "generate_excel.py"]
            current_process = subprocess.Popen(
                cmd_excel,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                env=env,
                cwd=os.path.dirname(os.path.abspath(__file__))
            )
            for line in iter(current_process.stdout.readline, ''):
                clean_line = line.strip('\r\n')
                if clean_line:
                    add_log(clean_line)
            current_process.stdout.close()
            return_code = current_process.wait()
            
        if return_code == 0:
            add_log("SYSTEM: PDF & Excel generation completed successfully. Refreshing SQLite database...")
            cmd_db = [sys.executable, "import_to_db.py"]
            current_process = subprocess.Popen(
                cmd_db,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                env=env,
                cwd=os.path.dirname(os.path.abspath(__file__))
            )
            for line in iter(current_process.stdout.readline, ''):
                clean_line = line.strip('\r\n')
                if clean_line:
                    add_log(clean_line)
            current_process.stdout.close()
            return_code = current_process.wait()
            
        if return_code == 0:
            add_log("SYSTEM: SQLite database updated. Refreshing MS SQL Server database...")
            cmd_mssql = ["uv", "run", "--with", "pyodbc", "import_to_mssql.py"]
            current_process = subprocess.Popen(
                cmd_mssql,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                env=env,
                cwd=os.path.dirname(os.path.abspath(__file__))
            )
            for line in iter(current_process.stdout.readline, ''):
                clean_line = line.strip('\r\n')
                if clean_line:
                    add_log(clean_line)
            current_process.stdout.close()
            return_code = current_process.wait()
        
        with process_lock:
            if return_code == 0:
                pipeline_status = "success"
                add_log("SYSTEM: PDF, Excel, SQLite, and MS SQL Server database pipeline completed successfully!")
            else:
                pipeline_status = "failed"
                add_log(f"SYSTEM ERROR: Pipeline process exited with code {return_code}")
                
    except Exception as e:
        with process_lock:
            pipeline_status = "failed"
        add_log(f"SYSTEM CRITICAL ERROR: {str(e)}")
    finally:
        # Put EOF marker in the log queue to notify streaming clients
        log_queue.put("__EOF__")
        current_process = None

# -------------------------------------------------------------------------
# Static & SPA Frontend routes
# -------------------------------------------------------------------------
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

def get_tunnel_url():
    try:
        brain_dir = r"C:\Users\Srikar Atluri\.gemini\antigravity-ide\brain\50b0265d-f30c-4884-9281-25d8bd884239\.system_generated\tasks"
        if os.path.exists(brain_dir):
            for f in os.listdir(brain_dir):
                if f.endswith(".log"):
                    path = os.path.join(brain_dir, f)
                    with open(path, 'r', encoding='utf-8', errors='ignore') as file:
                        lines = file.readlines()
                        for line in reversed(lines):
                            if "https://" in line:
                                if "tunneled with tls termination" in line or "your url is:" in line:
                                    parts = line.split("https://")
                                    if len(parts) > 1:
                                        return "https://" + parts[1].split()[0].strip()
    except Exception:
        pass
    return None

@app.route('/api/info')
def api_info():
    tunnel = get_tunnel_url()
    return jsonify({
        "local_ip": LOCAL_IP,
        "local_url": tunnel if tunnel else f"http://{LOCAL_IP}:{PORT}"
    })

@app.route('/api/listings')
def api_listings():
    # If cache is empty (e.g. failed on startup), retry loading it
    if not listings_cache:
        load_listings()
    return jsonify(listings_cache)

@app.route('/api/status')
def api_status():
    reports_dir = "reports"
    compiled_files = []
    
    if os.path.exists(reports_dir):
        compiled_files = [f for f in os.listdir(reports_dir) if f.endswith("_2025.pdf")]
        
    zip_path = "nasdaq100_executive_summaries_2025.zip"
    zip_exists = os.path.exists(zip_path)
    zip_size_str = "N/A"
    zip_modified_str = "N/A"
    
    if zip_exists:
        size_bytes = os.path.getsize(zip_path)
        # Format size bytes nicely
        if size_bytes >= 1024 * 1024:
            zip_size_str = f"{size_bytes / (1024 * 1024):.2f} MB"
        else:
            zip_size_str = f"{size_bytes / 1024:.2f} KB"
            
        mod_time = os.path.getmtime(zip_path)
        zip_modified_str = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(mod_time))
        
    return jsonify({
        "pipeline_status": pipeline_status,
        "compiled_count": len(compiled_files),
        "total_count": len(listings_cache) if listings_cache else 101,
        "compiled_files": compiled_files,
        "zip_exists": zip_exists,
        "zip_size": zip_size_str,
        "zip_modified": zip_modified_str
    })

@app.route('/api/generate', methods=['POST'])
def api_generate():
    global pipeline_status
    if pipeline_status == "running":
        return jsonify({"status": "error", "message": "Pipeline is already running."}), 400
        
    # Start generation thread
    thread = threading.Thread(target=run_pipeline)
    thread.daemon = True
    thread.start()
    
    return jsonify({"status": "started", "message": "Pipeline started successfully."})

@app.route('/api/stream-logs')
def stream_logs():
    def event_stream():
        # Yield already generated logs from history
        for log in log_history:
            yield f"data: {log}\n\n"
            
        # Yield live logs from queue
        while True:
            try:
                log = log_queue.get(timeout=20) # Keep-alive timeout
                yield f"data: {log}\n\n"
                if log == "__EOF__":
                    break
            except queue.Empty:
                # Send empty keepalive comment to prevent socket timeout
                yield ": keepalive\n\n"
                
    return Response(event_stream(), mimetype="text/event-stream")

def resolve_ticker_item(query):
    query_upper = query.upper().strip()
    # 1. Try exact ticker match
    for x in listings_cache:
        if x["ticker"].upper() == query_upper:
            return x
    # 2. Try company name match
    for x in listings_cache:
        if query_upper in x["company"].upper():
            return x
    # 3. Fallback
    return {
        "ticker": query_upper,
        "cleaned_ticker": query_upper.replace('.', '-'),
        "company": query,
        "sector": "Technology"
    }

@app.route('/api/ticker/<symbol>')
def api_ticker_details(symbol):
    item = resolve_ticker_item(symbol)
    try:
        import generate_reports
        import metadata
        raw_data = generate_reports.extract_financial_data(item["ticker"], item["cleaned_ticker"], item["company"], item["sector"])
        qual_meta = metadata.get_metadata(item["ticker"], raw_data["company_name"], raw_data["sector"], raw_data["industry"])
        return jsonify({
            "ticker": item["ticker"],
            "company_name": raw_data["company_name"],
            "sector": raw_data["sector"],
            "industry": raw_data["industry"],
            "employees": raw_data["employees"],
            "total_cash": raw_data["total_cash"],
            "summary": qual_meta.get("summary", ""),
            "years": raw_data["years"],
            "metrics": raw_data["metrics"],
            "risks_by_year": {str(y): metadata.get_metadata(item["ticker"], raw_data["company_name"], raw_data["sector"], raw_data["industry"], year=y).get("risks", []) for y in raw_data["years"]}
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/ticker/<symbol>/pdf')
def download_ticker_pdf(symbol):
    item = resolve_ticker_item(symbol)
    try:
        import generate_reports
        import metadata
        year = request.args.get('year')
        raw_data = generate_reports.extract_financial_data(item["ticker"], item["cleaned_ticker"], item["company"], item["sector"])
        qual_meta = metadata.get_metadata(item["ticker"], raw_data["company_name"], raw_data["sector"], raw_data["industry"], year=year)
        
        os.makedirs("reports", exist_ok=True)
        latest_year = raw_data["years"][0] if raw_data.get("years") else "2025"
        suffix = f"_{year}" if year else f"_{latest_year}"
        pdf_filename = f"{item['ticker']}_Executive_Summary{suffix}.pdf"
        pdf_path = os.path.join("reports", pdf_filename)
        
        generate_reports.generate_pdf(item["ticker"], raw_data, qual_meta, pdf_path, target_year=year)
        
        return send_from_directory('reports', pdf_filename, as_attachment=True)
    except Exception as e:
        abort(500, description=str(e))

@app.route('/api/ticker/<symbol>/excel')
def download_ticker_excel(symbol):
    item = resolve_ticker_item(symbol)
    try:
        import generate_reports
        import generate_excel
        year = request.args.get('year')
        raw_data = generate_reports.extract_financial_data(item["ticker"], item["cleaned_ticker"], item["company"], item["sector"])
        
        os.makedirs("reports", exist_ok=True)
        latest_year = raw_data["years"][0] if raw_data.get("years") else "2025"
        suffix = f"_{year}" if year else f"_{latest_year}"
        excel_filename = f"{item['ticker']}_Financial_History{suffix}.xlsx"
        excel_path = os.path.join("reports", excel_filename)
        
        generate_excel.generate_ticker_excel(item["ticker"], raw_data, excel_path, target_year=year)
        
        return send_from_directory('reports', excel_filename, as_attachment=True)
    except Exception as e:
        abort(500, description=str(e))

@app.route('/reports/<filename>')
def serve_pdf(filename):
    # Security check: ensure only pdf is requested and it has no path traversal
    if ".." in filename or "/" in filename or "\\" in filename:
        abort(400)
    if not filename.endswith(".pdf"):
        abort(400)
    return send_from_directory('reports', filename, as_attachment=True)

@app.route('/download-zip')
def download_zip():
    zip_path = "nasdaq100_executive_summaries_2025.zip"
    if not os.path.exists(zip_path):
        abort(404)
    return send_from_directory('.', zip_path, as_attachment=True)

@app.route('/download-excel')
def download_excel():
    excel_path = "nasdaq100_financials_2025.xlsx"
    if not os.path.exists(excel_path):
        abort(404)
    return send_from_directory('.', excel_path, as_attachment=True)

if __name__ == '__main__':
    # Force output flushing
    sys.stdout.reconfigure(line_buffering=True)
    sys.stderr.reconfigure(line_buffering=True)
    
    # Load listings once on startup
    load_listings()
    
    print(f"==================================================")
    print(f"STARTING CORE WEB SYSTEM DASHBOARD SERVER")
    print(f"  * Local Access: http://127.0.0.1:{PORT}")
    print(f"  * LAN Share Access: http://{LOCAL_IP}:{PORT}")
    print(f"==================================================")
    
    # Listen on all interfaces to make it accessible to co-workers
    app.run(host='0.0.0.0', port=PORT, debug=False)
