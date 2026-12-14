const state = {
  page: 1,
  perPage: 50,
  totalPages: 1,
  totalItems: 0,
  selectedTicker: null,
  currentBundle: null,
  activeTab: "financials",
  countryInitialized: false,
  debounceTimer: null,
};

const el = (id) => document.getElementById(id);

function showToast(msg, duration = 3200) {
  const t = el("toast");
  t.textContent = msg;
  t.classList.remove("hidden");
  clearTimeout(showToast._timer);
  showToast._timer = setTimeout(() => t.classList.add("hidden"), duration);
}

function fmtMoney(val, currency = "$") {
  if (val === null || val === undefined || Number.isNaN(val)) return "—";
  const sign = val < 0 ? "-" : "";
  const abs = Math.abs(val);
  if (abs >= 1e12) return `${sign}${currency}${(abs / 1e12).toFixed(2)}T`;
  if (abs >= 1e9) return `${sign}${currency}${(abs / 1e9).toFixed(2)}B`;
  if (abs >= 1e6) return `${sign}${currency}${(abs / 1e6).toFixed(2)}M`;
  if (abs >= 1e3) return `${sign}${currency}${(abs / 1e3).toFixed(1)}K`;
  return `${sign}${currency}${abs.toLocaleString(undefined, { maximumFractionDigits: 2 })}`;
}

function fmtNum(val, decimals = 0) {
  if (val === null || val === undefined || Number.isNaN(val)) return "—";
  return Number(val).toLocaleString(undefined, {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals,
  });
}

function fmtPct(val) {
  if (val === null || val === undefined || Number.isNaN(val)) return "—";
  return `${Number(val).toFixed(1)}%`;
}

function esc(str) {
  return String(str ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function triggerExcelDownload(ticker, year = "") {
  const clean = encodeURIComponent(ticker.trim().toUpperCase());
  const params = year ? `?year=${encodeURIComponent(year)}` : "";
  const url = `/api/ticker/${clean}/excel${params}`;
  showToast(`Generating SEC Excel workbook for ${ticker.toUpperCase()}...`);
  const a = document.createElement("a");
  a.href = url;
  a.download = "";
  document.body.appendChild(a);
  a.click();
  a.remove();
}

async function loadInfo() {
  try {
    const res = await fetch("/api/info");
    const info = await res.json();
    el("pillUniverse").textContent = `${fmtNum(info.universe_total)} Zacks CP Tickers`;
    if (info.sec_cik_ready) {
      el("pillSecMap").textContent = `${fmtNum(info.sec_mapped_total)} SEC CIK Matched`;
    } else {
      el("pillSecMap").textContent = "SEC CIK Map: On-Demand / Offline";
    }
    el("uaInput").value = info.user_agent || "";

    const exSel = el("exchangeSelect");
    const currentEx = exSel.value;
    exSel.innerHTML = `<option value="">All Exchanges</option>` +
      (info.exchanges || []).map((x) => `<option value="${esc(x)}">${esc(x)}</option>`).join("");
    exSel.value = currentEx;

    const ccSel = el("countrySelect");
    const countries = info.countries || [];
    const currentCc = ccSel.value;
    const orderedCountries = countries.includes("US")
      ? ["US", ...countries.filter((c) => c !== "US")]
      : countries;
    ccSel.innerHTML = `<option value="">All Countries</option>` +
      orderedCountries
        .map((c) => `<option value="${esc(c)}">${c === "US" ? "US (USA)" : esc(c)}</option>`)
        .join("");

    if (!state.countryInitialized) {
      ccSel.value = countries.includes("US") ? "US" : "";
      state.countryInitialized = true;
    } else {
      ccSel.value = currentCc;
    }
  } catch (err) {
    console.error(err);
  }
}

async function loadListings(page = 1) {
  state.page = page;
  const params = new URLSearchParams({
    q: el("searchInput").value.trim(),
    exchange: el("exchangeSelect").value,
    country: el("countrySelect").value,
    sec_only: el("secOnlyToggle").checked ? "true" : "false",
    page: String(state.page),
    per_page: String(state.perPage),
  });

  try {
    const res = await fetch(`/api/listings?${params.toString()}`);
    const data = await res.json();
    state.totalItems = data.total;
    state.totalPages = data.total_pages;
    state.page = data.page;

    el("resultsMeta").textContent = `Showing ${data.items.length} of ${fmtNum(data.total)} tickers`;
    el("pageIndicator").textContent = `Page ${data.page} / ${data.total_pages}`;
    el("btnPrevPage").disabled = data.page <= 1;
    el("btnNextPage").disabled = data.page >= data.total_pages;

    const tbody = el("listingsBody");
    if (!data.items.length) {
      tbody.innerHTML = `<tr><td colspan="6" class="empty-cell">No matching tickers in Zacks CP. You can still type any ticker above and click Inspect / Download Excel.</td></tr>`;
      return;
    }

    tbody.innerHTML = data.items
      .map((item) => {
        const selected = state.selectedTicker === item.ticker ? "selected-row" : "";
        const isIdx = item.ticker.endsWith(".X") || /index|indices|gids|nasd_ind/i.test(item.exchange || "");
        const secBadge = item.has_sec
          ? `<span class="pill pill-accent">CIK ${esc(item.cik)}</span>`
          : `<span class="pill pill-muted">${isIdx ? "Market Index" : "OTC / Non-SEC"}</span>`;
        return `
          <tr class="${selected}" data-ticker="${esc(item.ticker)}">
            <td><span class="ticker-tag">${esc(item.ticker)}</span></td>
            <td>${esc(item.company)}</td>
            <td>${esc(item.exchange || "—")}</td>
            <td>${esc(item.country_code || "—")}</td>
            <td>${secBadge}</td>
            <td class="actions-col">
              <div class="row-actions">
                <button class="btn btn-sm btn-primary btn-inspect" data-ticker="${esc(item.ticker)}" type="button">Inspect</button>
                <button class="btn btn-sm btn-excel btn-dl" data-ticker="${esc(item.ticker)}" type="button">Excel</button>
              </div>
            </td>
          </tr>`;
      })
      .join("");
  } catch (err) {
    el("listingsBody").innerHTML = `<tr><td colspan="6" class="empty-cell">Error loading directory: ${esc(err.message)}</td></tr>`;
  }
}

async function inspectTicker(symbol) {
  const ticker = (symbol || "").trim().toUpperCase();
  if (!ticker) return;
  state.selectedTicker = ticker;

  document.querySelectorAll("#listingsBody tr").forEach((tr) => {
    tr.classList.toggle("selected-row", tr.dataset.ticker === ticker);
  });

  el("inspectorEmpty").classList.add("hidden");
  el("inspectorContent").classList.remove("hidden");
  el("insTicker").textContent = ticker;
  el("insCompany").textContent = "Loading live SEC EDGAR data...";
  el("insCik").textContent = "Fetching...";
  el("insMetaLine").textContent = "Querying SEC submissions, XBRL facts, buybacks, and Form 4 filings...";
  el("kpiStrip").innerHTML = "";
  el("tabBody").innerHTML = `<p class="muted">Fetching live SEC filings and financials...</p>`;

  try {
    const res = await fetch(`/api/ticker/${encodeURIComponent(ticker)}`);
    if (!res.ok) {
      throw new Error(`HTTP ${res.status}`);
    }
    const bundle = await res.json();
    state.currentBundle = bundle;
    renderInspector(bundle);
  } catch (err) {
    el("insCompany").textContent = ticker;
    el("insMetaLine").textContent = `Error fetching SEC data: ${err.message}`;
    el("tabBody").innerHTML = `<p class="muted">Could not fetch SEC data (${esc(err.message)}).</p>`;
  }
}

function renderInspector(b) {
  const p = b.profile || {};
  el("insTicker").textContent = b.ticker;
  el("insCompany").textContent = b.company;
  el("insCik").textContent = p.cik ? `CIK ${p.cik}` : (p.is_index ? "Market Index (No SEC)" : "Non-SEC / OTC");
  el("insMetaLine").textContent = [
    p.exchange || "No Exchange",
    p.sector || "",
    p.industry || "",
    p.sic ? `SIC ${p.sic}` : "",
    p.fiscal_year_end ? `FY End ${p.fiscal_year_end}` : "",
  ]
    .filter(Boolean)
    .join("  •  ");
  el("btnOpenEdgar").href = p.edgar_url || "#";

  const hist = b.financial_history || [];
  const yrSel = el("excelYearSelect");
  yrSel.innerHTML = `<option value="">All Years (Multi-Year)</option>` +
    hist.map((r) => `<option value="${r.year}">${r.year}</option>`).join("");

  const latest = hist[0] || {};
  const latestBb = (b.buybacks || [])[0] || {};
  const kpis = [
    { label: `Revenue (${latest.year || "Latest"})`, val: fmtMoney(latest.revenue) },
    { label: "Net Income", val: fmtMoney(latest.net_income) },
    { label: "Gross Margin", val: fmtPct(latest.gross_margin) },
    { label: "Cash on Hand", val: fmtMoney(latest.cash) },
    { label: "Share Buybacks", val: fmtMoney(latestBb.buybacks_usd) },
    { label: "Free Cash Flow", val: fmtMoney(latest.free_cash_flow) },
  ];
  el("kpiStrip").innerHTML = kpis
    .map((k) => `<div class="kpi-card"><div class="kpi-label">${esc(k.label)}</div><div class="kpi-value">${esc(k.val)}</div></div>`)
    .join("");

  if (!b.has_sec) {
    state.activeTab = "profile";
    document.querySelectorAll("#inspectorTabs .tab").forEach((t) =>
      t.classList.toggle("active", t.dataset.tab === "profile")
    );
  }
  renderActiveTab();
}

function renderActiveTab() {
  const b = state.currentBundle;
  if (!b) return;
  const body = el("tabBody");
  const tab = state.activeTab;

  if (tab === "financials") {
    const rows = b.financial_history || [];
    if (!rows.length) {
      const msg = (b.sec_errors && b.sec_errors[0]) || `No annual SEC XBRL financial facts found for ${b.ticker}.`;
      body.innerHTML = `<p class="muted">${esc(msg)}</p>`;
      return;
    }
    body.innerHTML = `
      <table class="data-table">
        <thead>
          <tr>
            <th>Year</th><th>Period End</th><th>Form</th>
            <th class="num">Revenue</th><th class="num">Net Income</th>
            <th class="num">Gross Margin</th><th class="num">Cash</th>
            <th class="num">Op Cash Flow</th><th class="num">Free Cash Flow</th>
          </tr>
        </thead>
        <tbody>
          ${rows
            .map(
              (r) => `
            <tr>
              <td><strong>${r.year}</strong></td>
              <td>${esc(r.period_end)}</td>
              <td>${esc(r.form)}</td>
              <td class="num">${fmtMoney(r.revenue)}</td>
              <td class="num">${fmtMoney(r.net_income)}</td>
              <td class="num">${fmtPct(r.gross_margin)}</td>
              <td class="num">${fmtMoney(r.cash)}</td>
              <td class="num">${fmtMoney(r.operating_cash_flow)}</td>
              <td class="num">${fmtMoney(r.free_cash_flow)}</td>
            </tr>`
            )
            .join("")}
        </tbody>
      </table>`;
    return;
  }

  if (tab === "buybacks") {
    const rows = b.buybacks || [];
    if (!rows.length) {
      body.innerHTML = `<p class="muted">No SEC XBRL buyback or capital return facts found for ${esc(b.ticker)}.</p>`;
      return;
    }
    body.innerHTML = `
      <table class="data-table">
        <thead>
          <tr>
            <th>Year</th><th>Form</th><th class="num">Buybacks ($)</th>
            <th class="num">Shares Repurchased</th><th class="num">Dividends ($)</th>
            <th class="num">CapEx ($)</th><th class="num">Total Capital Returned</th>
          </tr>
        </thead>
        <tbody>
          ${rows
            .map(
              (r) => `
            <tr>
              <td><strong>${r.year}</strong></td>
              <td>${esc(r.form)}</td>
              <td class="num">${fmtMoney(r.buybacks_usd)}</td>
              <td class="num">${fmtNum(r.buybacks_shares)}</td>
              <td class="num">${fmtMoney(r.dividends_usd)}</td>
              <td class="num">${fmtMoney(r.capex)}</td>
              <td class="num">${fmtMoney(r.total_capital_returned)}</td>
            </tr>`
            )
            .join("")}
        </tbody>
      </table>`;
    return;
  }

  if (tab === "filings") {
    const rows = b.filings || [];
    if (!rows.length) {
      body.innerHTML = `<p class="muted">No recent SEC filings available.</p>`;
      return;
    }
    body.innerHTML = `
      <table class="data-table">
        <thead>
          <tr><th>Filing Date</th><th>Form</th><th>8-K Items</th><th>Event / Description</th><th>Link</th></tr>
        </thead>
        <tbody>
          ${rows
            .map(
              (f) => `
            <tr>
              <td>${esc(f.filing_date)}</td>
              <td><strong>${esc(f.form)}</strong></td>
              <td>${esc(f.items || "—")}</td>
              <td>${esc(f.summary)}</td>
              <td><a class="btn btn-sm btn-ghost" href="${esc(f.sec_url)}" target="_blank" rel="noopener noreferrer">Open</a></td>
            </tr>`
            )
            .join("")}
        </tbody>
      </table>`;
    return;
  }

  if (tab === "insiders") {
    const insiders = b.insiders || [];
    const holders = b.major_holders || [];
    let html = "";
    if (insiders.length) {
      html += `
        <h4>Recent Form 4 Insider Transactions</h4>
        <table class="data-table">
          <thead>
            <tr>
              <th>Date</th><th>Insider</th><th>Role</th><th>Type</th>
              <th class="num">Shares</th><th class="num">Price</th>
              <th class="num">Value</th><th>10b5-1</th><th>SEC</th>
            </tr>
          </thead>
          <tbody>
            ${insiders
              .map(
                (t) => `
              <tr>
                <td>${esc(t.tx_date)}</td>
                <td>${esc(t.owner)}</td>
                <td>${esc(t.role)}</td>
                <td>${esc(t.type)} (${esc(t.code)})</td>
                <td class="num">${fmtNum(t.shares)}</td>
                <td class="num">${t.price != null ? fmtMoney(t.price) : "—"}</td>
                <td class="num">${fmtMoney(t.value)}</td>
                <td>${esc(t.is_10b5_1)}</td>
                <td><a class="btn btn-sm btn-ghost" href="${esc(t.sec_url)}" target="_blank" rel="noopener noreferrer">XML</a></td>
              </tr>`
              )
              .join("")}
          </tbody>
        </table>`;
    } else {
      html += `<p class="muted">No recent Form 4 XML insider transactions parsed.</p>`;
    }

    if (holders.length) {
      html += `
        <h4 style="margin-top:16px">Schedule 13D / 13G &amp; Form 144 Filings</h4>
        <table class="data-table">
          <thead><tr><th>Date</th><th>Form</th><th>Category</th><th>Link</th></tr></thead>
          <tbody>
            ${holders
              .map(
                (h) => `
              <tr>
                <td>${esc(h.filing_date)}</td>
                <td><strong>${esc(h.form)}</strong></td>
                <td>${esc(h.category)}</td>
                <td><a class="btn btn-sm btn-ghost" href="${esc(h.sec_url)}" target="_blank" rel="noopener noreferrer">Open</a></td>
              </tr>`
              )
              .join("")}
          </tbody>
        </table>`;
    }
    body.innerHTML = html;
    return;
  }

  if (tab === "risks") {
    const ms = b.milestones || [];
    const rks = b.risks || [];
    body.innerHTML = `
      <h4>SEC Risks (8-K Alerts &amp; 10-K Item 1A)</h4>
      <div class="list-stack">
        ${rks
          .map(
            (r, i) => `
          <div class="list-item">
            <small>#${i + 1} • ${esc(r.source)} • ${esc(r.year || "")}</small><br/>
            ${esc(r.risk)}
          </div>`
          )
          .join("")}
      </div>
      <h4 style="margin-top:16px">SEC Milestone Timeline</h4>
      <div class="list-stack">
        ${ms
          .map(
            (m) => `
          <div class="list-item">
            <small>${esc(m.date || m.year)} • ${esc(m.form)}</small><br/>
            ${esc(m.event)}
          </div>`
          )
          .join("")}
      </div>`;
    return;
  }

  if (tab === "profile") {
    const p = b.profile || {};
    const pairs = [
      ["Ticker", p.ticker],
      ["SEC Name", p.company],
      ["Zacks Name", p.zacks_name],
      ["Exchange", p.exchange],
      ["Currency", p.currency],
      ["SEC CIK", p.cik || "Not Mapped"],
      ["SIC Code", p.sic],
      ["SIC Industry", p.sic_description],
      ["Entity Type", p.entity_type],
      ["Filer Category", p.filer_category],
      ["Fiscal Year End", p.fiscal_year_end],
      ["HQ Address", p.address],
      ["Website", p.website],
      ["Phone", p.phone],
    ];
    body.innerHTML = `
      <div class="profile-grid">
        ${pairs
          .map(
            ([k, v]) =>
              `<div class="kv-item"><div class="k">${esc(k)}</div><div class="v">${esc(v || "—")}</div></div>`
          )
          .join("")}
      </div>
      ${p.description ? `<div class="desc-box"><strong>Zacks Business Profile:</strong><br/>${esc(p.description)}</div>` : ""}`;
  }
}

function wireEvents() {
  el("searchInput").addEventListener("input", () => {
    clearTimeout(state.debounceTimer);
    state.debounceTimer = setTimeout(() => loadListings(1), 220);
  });

  el("searchInput").addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
      const val = el("searchInput").value.trim().toUpperCase();
      if (val && /^[A-Z0-9.\-]{1,10}$/.test(val)) {
        inspectTicker(val);
      } else {
        loadListings(1);
      }
    }
  });

  el("exchangeSelect").addEventListener("change", () => loadListings(1));
  el("countrySelect").addEventListener("change", () => loadListings(1));
  el("secOnlyToggle").addEventListener("change", () => loadListings(1));

  el("btnPrevPage").addEventListener("click", () => {
    if (state.page > 1) loadListings(state.page - 1);
  });
  el("btnNextPage").addEventListener("click", () => {
    if (state.page < state.totalPages) loadListings(state.page + 1);
  });

  el("btnDirectInspect").addEventListener("click", () => {
    const val = el("searchInput").value.trim() || state.selectedTicker;
    if (val) inspectTicker(val);
  });

  el("btnDirectExcel").addEventListener("click", () => {
    const val = el("searchInput").value.trim() || state.selectedTicker;
    if (!val) {
      showToast("Enter or select a ticker first.");
      return;
    }
    triggerExcelDownload(val);
  });

  el("listingsBody").addEventListener("click", (e) => {
    const inspectBtn = e.target.closest(".btn-inspect");
    if (inspectBtn) {
      inspectTicker(inspectBtn.dataset.ticker);
      return;
    }
    const dlBtn = e.target.closest(".btn-dl");
    if (dlBtn) {
      triggerExcelDownload(dlBtn.dataset.ticker);
      return;
    }
  });

  el("inspectorTabs").addEventListener("click", (e) => {
    const btn = e.target.closest(".tab");
    if (!btn) return;
    state.activeTab = btn.dataset.tab;
    document.querySelectorAll("#inspectorTabs .tab").forEach((t) => t.classList.toggle("active", t === btn));
    renderActiveTab();
  });

  el("btnDownloadInspectorExcel").addEventListener("click", () => {
    if (!state.selectedTicker) return;
    const yr = el("excelYearSelect").value;
    triggerExcelDownload(state.selectedTicker, yr);
  });

  el("btnSettings").addEventListener("click", () => el("settingsModal").classList.remove("hidden"));
  el("btnCloseModal").addEventListener("click", () => el("settingsModal").classList.add("hidden"));
  el("btnSaveUa").addEventListener("click", async () => {
    const ua = el("uaInput").value.trim();
    const res = await fetch("/api/settings/user-agent", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ user_agent: ua }),
    });
    const data = await res.json();
    if (!res.ok) {
      showToast(data.error || "Invalid User-Agent");
      return;
    }
    el("settingsModal").classList.add("hidden");
    showToast(`SEC User-Agent updated: ${data.user_agent}`);
  });

  el("zacksUploadInput").addEventListener("change", async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    const fd = new FormData();
    fd.append("file", file);
    showToast("Loading uploaded Zacks CP file into memory...");
    const res = await fetch("/api/upload-zacks", { method: "POST", body: fd });
    const data = await res.json();
    if (!res.ok) {
      showToast(`Upload error: ${data.error || "failed"}`);
      return;
    }
    showToast(`Loaded ${fmtNum(data.loaded)} tickers into memory.`);
    await loadInfo();
    await loadListings(1);
    e.target.value = "";
  });
}

document.addEventListener("DOMContentLoaded", async () => {
  wireEvents();
  await loadInfo();
  await loadListings(1);
});
