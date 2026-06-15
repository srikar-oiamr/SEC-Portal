// Application State
let allListings = [];
let activeSector = 'All';
let searchKeyword = '';
let statusPollingInterval = null;
let logEventSource = null;
let currentTickerRisks = {};

// DOM Elements
const networkUrlEl = document.getElementById('network-url');
const totalListingsEl = document.getElementById('stat-total-listings');
const compiledReportsEl = document.getElementById('stat-compiled-reports');
const compiledPercentEl = document.getElementById('stat-compiled-percent');
const zipSizeEl = document.getElementById('stat-zip-size');
const zipDescEl = document.getElementById('stat-zip-desc');
const pipelineIndicatorEl = document.getElementById('stat-pipeline-indicator');
const pipelineDescEl = document.getElementById('stat-pipeline-desc');

const btnGenerate = document.getElementById('btn-generate');
const btnDownloadZip = document.getElementById('btn-download-zip');

const terminalSection = document.getElementById('terminal-section');
const terminalLog = document.getElementById('terminal-log');

const searchBox = document.getElementById('search-box');
const filterContainer = document.getElementById('filter-container');
const listingsTableBody = document.getElementById('listings-table-body');

// On load
document.addEventListener('DOMContentLoaded', () => {
    initDashboard();
    setupEventListeners();
});

function setupEventListeners() {
    // Search Box Input Listener
    searchBox.addEventListener('input', (e) => {
        searchKeyword = e.target.value.toLowerCase().trim();
        renderTable();
    });

    // Generate Button Listener
    btnGenerate.addEventListener('click', startReportGeneration);

    // Top Search Elements
    const btnTopSearch = document.getElementById('btn-top-search');
    const topSearchInput = document.getElementById('top-search-input');
    const btnCloseResult = document.getElementById('btn-close-result');
    const tickerResultSection = document.getElementById('ticker-result-section');

    // Tab buttons and content elements
    const tabBtnDownloads = document.getElementById('tab-btn-downloads');
    const tabBtnRisks = document.getElementById('tab-btn-risks');
    const tabContentDownloads = document.getElementById('tab-content-downloads');
    const tabContentRisks = document.getElementById('tab-content-risks');

    const activateTab = (tabName) => {
        if (tabName === 'downloads') {
            tabBtnDownloads.classList.add('active');
            tabBtnRisks.classList.remove('active');
            tabContentDownloads.classList.add('active');
            tabContentRisks.classList.remove('active');
        } else if (tabName === 'risks') {
            tabBtnRisks.classList.add('active');
            tabBtnDownloads.classList.remove('active');
            tabContentRisks.classList.add('active');
            tabContentDownloads.classList.remove('active');
        }
    };

    tabBtnDownloads.addEventListener('click', () => activateTab('downloads'));
    tabBtnRisks.addEventListener('click', () => activateTab('risks'));

    // Dropdown risk year change listener
    const riskYearSelect = document.getElementById('res-risk-year-select');
    riskYearSelect.addEventListener('change', (e) => {
        renderRisksForYear(e.target.value);
    });

    btnTopSearch.addEventListener('click', () => {
        const symbol = topSearchInput.value.trim();
        if (symbol) {
            searchTickerDirectly(symbol);
        }
    });

    topSearchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            const symbol = topSearchInput.value.trim();
            if (symbol) {
                searchTickerDirectly(symbol);
            }
        }
    });

    btnCloseResult.addEventListener('click', () => {
        tickerResultSection.style.display = 'none';
        activateTab('downloads');
    });

    // Brand Logo Click listener (Go to Home)
    const brandLogo = document.getElementById('brand-logo');
    const btnResultHome = document.getElementById('btn-result-home');
    
    const goHome = () => {
        topSearchInput.value = '';
        searchBox.value = '';
        searchKeyword = '';
        activeSector = 'All';
        renderSectorTags();
        tickerResultSection.style.display = 'none';
        activateTab('downloads');
        renderTable();
    };

    if (brandLogo) {
        brandLogo.addEventListener('click', goHome);
    }
    if (btnResultHome) {
        btnResultHome.addEventListener('click', goHome);
    }
}

async function searchTickerDirectly(symbol) {
    const tickerResultSection = document.getElementById('ticker-result-section');
    const topSearchError = document.getElementById('top-search-error');
    const btnTopSearch = document.getElementById('btn-top-search');
    
    topSearchError.style.display = 'none';
    
    try {
        btnTopSearch.setAttribute('disabled', 'true');
        btnTopSearch.innerHTML = 'Searching...';
        
        const res = await fetch(`/api/ticker/${symbol}`);
        if (!res.ok) {
            throw new Error(`Ticker "${symbol.toUpperCase()}" not found or data retrieval failed.`);
        }
        
        const data = await res.json();
        if (data.error) {
            throw new Error(data.error);
        }
        
        // Populate Ticker Result Card
        document.getElementById('res-ticker-title').textContent = `${data.ticker} — ${data.company_name}`;
        document.getElementById('res-ticker-subtitle').textContent = `Sector: ${data.sector} | Industry: ${data.industry}`;
        document.getElementById('res-ticker-summary').textContent = data.summary;
        
        // Formatted cash
        let cashStr = 'N/A';
        if (data.total_cash && data.total_cash !== 'N/A') {
            const val = parseFloat(data.total_cash);
            if (!isNaN(val)) {
                if (val >= 1e9) cashStr = `$${(val/1e9).toFixed(2)} Billion`;
                else if (val >= 1e6) cashStr = `$${(val/1e6).toFixed(2)} Million`;
                else cashStr = `$${val.toLocaleString()}`;
            } else {
                cashStr = data.total_cash;
            }
        }
        
        // Formatted employees
        let empStr = 'N/A';
        if (data.employees && data.employees !== 'N/A') {
            const val = parseInt(data.employees);
            empStr = !isNaN(val) ? val.toLocaleString() : data.employees;
        }
        
        document.getElementById('res-employees').textContent = empStr;
        document.getElementById('res-cash').textContent = cashStr;
        
        // Set Download Links
        const latestYear = data.years && data.years.length ? Math.max(...data.years.map(y => parseInt(y))) : 2025;
        const earliestYear = data.years && data.years.length ? Math.min(...data.years.map(y => parseInt(y))) : 2001;
        
        const lnkPdf = document.getElementById('lnk-download-pdf');
        lnkPdf.href = `/api/ticker/${data.ticker}/pdf`;
        lnkPdf.setAttribute('download', `${data.ticker}_Executive_Summary_${earliestYear}-${latestYear}.pdf`);
        lnkPdf.innerHTML = `
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 6px; vertical-align: middle;">
                <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path>
                <polyline points="7 10 12 15 17 10"></polyline>
                <line x1="12" y1="15" x2="12" y2="3"></line>
            </svg>
            Download PDF (${earliestYear}–${latestYear} History)
        `;
        
        const lnkExcel = document.getElementById('lnk-download-excel');
        lnkExcel.href = `/api/ticker/${data.ticker}/excel`;
        lnkExcel.setAttribute('download', `${data.ticker}_Financial_History_${earliestYear}-${latestYear}.xlsx`);
        lnkExcel.innerHTML = `
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 6px; vertical-align: middle;">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                <polyline points="14 2 14 8 20 8"></polyline>
                <line x1="16" y1="13" x2="8" y2="13"></line>
                <line x1="16" y1="17" x2="8" y2="17"></line>
            </svg>
            Download Excel (${earliestYear}–${latestYear} History)
        `;
        
        // Populate Yearly Grid
        const yearsGrid = document.getElementById('res-years-grid');
        yearsGrid.innerHTML = '';
        
        // Sort years descending
        const sortedYears = [...data.years].sort((a, b) => parseInt(b) - parseInt(a));
        
        sortedYears.forEach(year => {
            const yearRow = document.createElement('div');
            yearRow.className = 'year-download-row';
            yearRow.innerHTML = `
                <span class="year-label">${year}</span>
                <div class="year-actions">
                    <a href="/api/ticker/${data.ticker}/pdf?year=${year}" class="btn-small-icon btn-small-pdf" title="Download ${year} PDF Summary" download="${data.ticker}_Executive_Summary_${year}.pdf">
                        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path>
                            <polyline points="7 10 12 15 17 10"></polyline>
                            <line x1="12" y1="15" x2="12" y2="3"></line>
                        </svg>
                    </a>
                    <a href="/api/ticker/${data.ticker}/excel?year=${year}" class="btn-small-icon btn-small-excel" title="Download ${year} Excel Sheet" download="${data.ticker}_Financial_History_${year}.xlsx">
                        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                            <polyline points="14 2 14 8 20 8"></polyline>
                            <line x1="16" y1="13" x2="8" y2="13"></line>
                            <line x1="16" y1="17" x2="8" y2="17"></line>
                        </svg>
                    </a>
                </div>
            `;
            yearsGrid.appendChild(yearRow);
        });

        // Store risks to global state
        currentTickerRisks = data.risks_by_year || {};

        // Populate risks year select dropdown
        const riskYearSelect = document.getElementById('res-risk-year-select');
        riskYearSelect.innerHTML = '';
        if (sortedYears && sortedYears.length > 0) {
            sortedYears.forEach(year => {
                const opt = document.createElement('option');
                opt.value = year;
                opt.textContent = year;
                riskYearSelect.appendChild(opt);
            });
            // Initially load risks for the latest year
            renderRisksForYear(sortedYears[0]);
        } else {
            const risksList = document.getElementById('res-risks-list');
            risksList.innerHTML = `<li class="risk-item" style="color: var(--text-secondary);">No risk metadata available.</li>`;
        }
        
        tickerResultSection.style.display = 'block';
        
    } catch (err) {
        console.error(err);
        topSearchError.textContent = err.message || 'Error searching ticker.';
        topSearchError.style.display = 'block';
        tickerResultSection.style.display = 'none';
    } finally {
        btnTopSearch.removeAttribute('disabled');
        btnTopSearch.innerHTML = `
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 6px; vertical-align: middle;">
                <circle cx="11" cy="11" r="8"></circle>
                <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
            </svg>
            Search Ticker
        `;
    }
}

async function initDashboard() {
    try {
        // Fetch host network details
        const infoRes = await fetch('/api/info');
        const info = await infoRes.json();
        if (networkUrlEl) {
            networkUrlEl.textContent = info.local_url;
        }

        // Fetch initial status and listings
        await refreshStatus();
        await fetchListings();

        // If generation is already running, reconnect to logs
        if (pipelineIndicatorEl.classList.contains('status-running')) {
            connectToLogStream();
            startPollingStatus();
        }
    } catch (err) {
        console.error('Failed to initialize dashboard:', err);
        addLogLine('SYSTEM ERROR: Could not connect to the backend server.', 'error');
    }
}

async function fetchListings() {
    try {
        const res = await fetch('/api/listings');
        allListings = await res.json();
        totalListingsEl.textContent = allListings.length;
        
        // Render sector tags and listings table
        renderSectorTags();
        renderTable();
    } catch (err) {
        console.error('Failed to fetch listings:', err);
        listingsTableBody.innerHTML = `
            <tr>
                <td colspan="4" style="text-align: center; color: var(--accent-rose); padding: 3rem; font-weight: bold;">
                    Error loading listings database. Please restart server.
                </td>
            </tr>
        `;
    }
}

async function refreshStatus() {
    try {
        const res = await fetch('/api/status');
        const status = await res.json();
        
        // Update stats
        const compiledCount = status.compiled_count;
        const totalCount = status.total_count || 101;
        const percentage = Math.round((compiledCount / totalCount) * 100);
        
        compiledReportsEl.textContent = `${compiledCount} / ${totalCount}`;
        compiledPercentEl.textContent = `${percentage}% complete`;

        // Update ZIP info
        if (status.zip_exists) {
            zipSizeEl.textContent = status.zip_size;
            zipDescEl.textContent = `Last generated: ${status.zip_modified}`;
            btnDownloadZip.removeAttribute('disabled');
            btnDownloadZip.classList.remove('btn-secondary');
            btnDownloadZip.classList.add('btn-primary');
            // Give it a glow
            btnDownloadZip.style.boxShadow = '0 4px 20px rgba(6, 182, 212, 0.3)';
        } else {
            zipSizeEl.textContent = 'Not Found';
            zipDescEl.textContent = 'Compile PDFs to bundle archive';
            btnDownloadZip.setAttribute('disabled', 'true');
            btnDownloadZip.classList.remove('btn-primary');
            btnDownloadZip.classList.add('btn-secondary');
            btnDownloadZip.style.boxShadow = 'none';
        }

        // Update Pipeline Indicator
        updatePipelineStatusIndicator(status.pipeline_status);

        // Stop polling if pipeline is no longer running
        if (status.pipeline_status !== 'running') {
            stopPollingStatus();
        }

        // Update Table Rows locally if listings already exist
        if (allListings.length > 0) {
            allListings.forEach(item => {
                item.compiled = status.compiled_files.includes(`${item.ticker}_Executive_Summary_2025.pdf`);
            });
            renderTable();
        }
    } catch (err) {
        console.error('Error fetching status:', err);
    }
}

function updatePipelineStatusIndicator(status) {
    // Reset indicators
    pipelineIndicatorEl.className = 'status-indicator';
    
    if (status === 'running') {
        pipelineIndicatorEl.classList.add('status-running');
        pipelineIndicatorEl.textContent = 'Running';
        pipelineDescEl.textContent = 'Financial database extraction in progress...';
        btnGenerate.setAttribute('disabled', 'true');
        btnGenerate.innerHTML = `
            <svg class="spinner" width="18" height="18" viewBox="0 0 50 50" style="animation: spin 1s linear infinite; margin-right: 0.5rem;">
                <circle cx="25" cy="25" r="20" fill="none" stroke="currentColor" stroke-width="5" stroke-dasharray="80, 200"></circle>
            </svg>
            Compiling Reports...
        `;
    } else if (status === 'success') {
        pipelineIndicatorEl.classList.add('status-success');
        pipelineIndicatorEl.textContent = 'Success';
        pipelineDescEl.textContent = 'All summaries successfully compiled!';
        btnGenerate.removeAttribute('disabled');
        btnGenerate.innerHTML = `
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                <polygon points="5 3 19 12 5 21 5 3"></polygon>
            </svg>
            Generate Reports
        `;
    } else if (status === 'failed') {
        pipelineIndicatorEl.classList.add('status-failed');
        pipelineIndicatorEl.textContent = 'Failed';
        pipelineDescEl.textContent = 'Pipeline execution encountered errors.';
        btnGenerate.removeAttribute('disabled');
        btnGenerate.innerHTML = `
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                <polygon points="5 3 19 12 5 21 5 3"></polygon>
            </svg>
            Generate Reports
        `;
    } else {
        pipelineIndicatorEl.classList.add('status-idle');
        pipelineIndicatorEl.textContent = 'Idle';
        pipelineDescEl.textContent = 'Ready to launch execution pipeline';
        btnGenerate.removeAttribute('disabled');
        btnGenerate.innerHTML = `
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                <polygon points="5 3 19 12 5 21 5 3"></polygon>
            </svg>
            Generate Reports
        `;
    }
}

function renderSectorTags() {
    // Extract unique sectors
    const sectors = new Set();
    allListings.forEach(item => {
        if (item.sector) sectors.add(item.sector);
    });

    // Create sorted sector list
    const sortedSectors = Array.from(sectors).sort();

    filterContainer.innerHTML = '';
    
    // Add "All" tag
    const allTag = document.createElement('div');
    allTag.className = `tag ${activeSector === 'All' ? 'active' : ''}`;
    allTag.textContent = 'All Sectors';
    allTag.dataset.sector = 'All';
    allTag.onclick = () => selectSector('All');
    filterContainer.appendChild(allTag);

    // Add dynamic tags
    sortedSectors.forEach(sector => {
        const tag = document.createElement('div');
        tag.className = `tag ${activeSector === sector ? 'active' : ''}`;
        tag.textContent = sector;
        tag.dataset.sector = sector;
        tag.onclick = () => selectSector(sector);
        filterContainer.appendChild(tag);
    });
}

function selectSector(sector) {
    activeSector = sector;
    
    // Toggle active state in UI
    const tags = filterContainer.querySelectorAll('.tag');
    tags.forEach(tag => {
        if (tag.dataset.sector === sector) {
            tag.classList.add('active');
        } else {
            tag.classList.remove('active');
        }
    });

    renderTable();
}

function renderTable() {
    // Filter listings based on active filters
    const filtered = allListings.filter(item => {
        const matchesSector = (activeSector === 'All') || (item.sector === activeSector);
        const matchesSearch = 
            item.ticker.toLowerCase().includes(searchKeyword) ||
            item.company.toLowerCase().includes(searchKeyword) ||
            (item.sector && item.sector.toLowerCase().includes(searchKeyword));
        return matchesSector && matchesSearch;
    });

    listingsTableBody.innerHTML = '';

    if (filtered.length === 0) {
        listingsTableBody.innerHTML = `
            <tr>
                <td colspan="4" style="text-align: center; color: var(--text-secondary); padding: 3rem;">
                    No listings match the current search filters.
                </td>
            </tr>
        `;
        return;
    }

    filtered.forEach(item => {
        const tr = document.createElement('tr');
        
        // Ticker column
        const tdTicker = document.createElement('td');
        tdTicker.className = 'ticker-col';
        tdTicker.textContent = item.ticker;
        tr.appendChild(tdTicker);

        // Name column
        const tdName = document.createElement('td');
        tdName.className = 'company-name';
        tdName.textContent = item.company;
        tr.appendChild(tdName);

        // Sector column
        const tdSector = document.createElement('td');
        const spanSector = document.createElement('span');
        spanSector.className = 'sector-tag';
        spanSector.textContent = item.sector || 'N/A';
        tdSector.appendChild(spanSector);
        tr.appendChild(tdSector);

        // Report Action column
        const tdAction = document.createElement('td');
        tdAction.style.textAlign = 'center';
        
        if (item.compiled) {
            tdAction.innerHTML = `
                <a href="/reports/${item.ticker}_Executive_Summary_2025.pdf" class="btn-icon" title="Download Executive Brief (PDF)" download>
                    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path>
                        <polyline points="7 10 12 15 17 10"></polyline>
                        <line x1="12" y1="15" x2="12" y2="3"></line>
                    </svg>
                </a>
            `;
        } else {
            tdAction.innerHTML = `
                <button class="btn-icon disabled" title="PDF Report Not Generated" disabled>
                    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="opacity: 0.5;">
                        <circle cx="12" cy="12" r="10"></circle>
                        <line x1="15" y1="9" x2="9" y2="15"></line>
                        <line x1="9" y1="9" x2="15" y2="15"></line>
                    </svg>
                </button>
            `;
        }
        
        tr.appendChild(tdAction);
        listingsTableBody.appendChild(tr);
    });
}

// Actions
async function startReportGeneration() {
    try {
        btnGenerate.setAttribute('disabled', 'true');
        terminalSection.style.display = 'block';
        terminalLog.innerHTML = '<div class="log-line log-system">SYSTEM: Commencing pipeline execution. Setting up worker threads...</div>';
        
        const res = await fetch('/api/generate', { method: 'POST' });
        const data = await res.json();
        
        if (data.status === 'started') {
            connectToLogStream();
            startPollingStatus();
        } else {
            addLogLine(`SYSTEM ERROR: ${data.message}`, 'error');
            btnGenerate.removeAttribute('disabled');
        }
    } catch (err) {
        console.error('Failed to trigger generation:', err);
        addLogLine('SYSTEM ERROR: Failed to communicate with generation engine.', 'error');
        btnGenerate.removeAttribute('disabled');
    }
}

function connectToLogStream() {
    if (logEventSource) {
        logEventSource.close();
    }
    
    terminalSection.style.display = 'block';
    logEventSource = new EventSource('/api/stream-logs');
    
    logEventSource.onmessage = (e) => {
        if (e.data === '__EOF__') {
            logEventSource.close();
            stopPollingStatus();
            refreshStatus(); // Final refresh
            addLogLine('SYSTEM: Build pipeline complete. Server is now idle.', 'system');
            return;
        }

        // Determine log level and style accordingly
        let line = e.data;
        let type = 'info';
        
        if (line.includes('[+]')) {
            type = 'success';
        } else if (line.includes('[-]') || line.includes('WARNING')) {
            type = 'warning';
        } else if (line.includes('CRITICAL') || line.includes('Failed') || line.includes('Error')) {
            type = 'error';
        } else if (line.includes('===') || line.includes('PIPELINE') || line.includes('SYSTEM')) {
            type = 'system';
        }

        addLogLine(line, type);
    };

    logEventSource.onerror = (err) => {
        console.error('Log stream error:', err);
        logEventSource.close();
        refreshStatus();
    };
}

function addLogLine(text, type = 'info') {
    const lineEl = document.createElement('div');
    lineEl.className = `log-line log-${type}`;
    lineEl.textContent = text;
    terminalLog.appendChild(lineEl);
    
    // Auto scroll to bottom
    terminalLog.scrollTop = terminalLog.scrollHeight;
}

function startPollingStatus() {
    if (statusPollingInterval) clearInterval(statusPollingInterval);
    
    statusPollingInterval = setInterval(() => {
        refreshStatus();
    }, 2000);
}

function stopPollingStatus() {
    if (statusPollingInterval) {
        clearInterval(statusPollingInterval);
        statusPollingInterval = null;
    }
}

// Helper CSS Spin transition injection
const style = document.createElement('style');
style.textContent = `
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
`;
document.head.appendChild(style);

function renderRisksForYear(year) {
    const risksList = document.getElementById('res-risks-list');
    risksList.innerHTML = '';
    
    const risks = currentTickerRisks[year] || [];
    if (risks.length === 0) {
        risksList.innerHTML = `<li class="risk-item" style="color: var(--text-secondary); text-align: center; width: 100%; padding: 2rem 0; font-weight: 500;">No risk details available for the year ${year}.</li>`;
        return;
    }
    
    risks.forEach(risk => {
        const li = document.createElement('li');
        li.className = 'risk-item';
        li.innerHTML = `
            <span class="risk-item-icon">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                    <path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/>
                    <line x1="12" y1="9" x2="12" y2="13"/>
                    <line x1="12" y1="17" x2="12.01" y2="17"/>
                </svg>
            </span>
            <span class="risk-text">${risk}</span>
        `;
        risksList.appendChild(li);
    });
}
