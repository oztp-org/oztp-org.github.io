/**
 * Open Zero Trust Project (OZTP) - Absolute Zero Academy
 * Interactive Cloud Run Lab Launcher & Grade Verification Client
 *
 * Connects to live Cloud Run orchestrator:
 * https://oztp-lab-orchestrator-hctvfawurq-uc.a.run.app
 */

(function () {
  "use strict";

  const ORCHESTRATOR_BASE_URL = "https://oztp-lab-orchestrator-hctvfawurq-uc.a.run.app";
  const DEFAULT_DURATION_MINUTES = 45;
  const TIMER_INTERVAL_MS = 1000;

  // Track active countdown timers per lab
  const activeTimers = {};

  // ── Helper: Local Storage ───────────────────────────────────────────────

  function getStoredStudentId() {
    return localStorage.getItem("oztp_student_id") || "student-user";
  }

  function setStoredStudentId(studentId) {
    if (studentId) {
      localStorage.setItem("oztp_student_id", studentId.trim());
    }
  }

  function getActiveLab(labId) {
    try {
      const raw = localStorage.getItem("oztp_active_lab_" + labId);
      return raw ? JSON.parse(raw) : null;
    } catch (e) {
      return null;
    }
  }

  function setActiveLab(labId, labData) {
    if (labData) {
      localStorage.setItem("oztp_active_lab_" + labId, JSON.stringify(labData));
    } else {
      localStorage.removeItem("oztp_active_lab_" + labId);
    }
  }

  // ── API Calls ────────────────────────────────────────────────────────────

  async function checkOrchestratorHealth() {
    try {
      const resp = await fetch(`${ORCHESTRATOR_BASE_URL}/health`, {
        method: "GET",
        headers: { "Accept": "application/json" },
      });
      if (!resp.ok) return { healthy: false, status: resp.status };
      const data = await resp.json();
      return { healthy: true, data };
    } catch (err) {
      return { healthy: false, error: err.message };
    }
  }

  async function startLab(studentId, labId, sshPubkey) {
    const payload = {
      student_id: studentId,
      lab_id: labId,
      duration_minutes: DEFAULT_DURATION_MINUTES,
    };
    if (sshPubkey) {
      payload.student_ssh_pubkey = sshPubkey;
    }

    const resp = await fetch(`${ORCHESTRATOR_BASE_URL}/start-lab`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!resp.ok) {
      const err = await resp.json().catch(() => ({}));
      throw new Error(err.detail || `Server error (${resp.status})`);
    }

    return await resp.json();
  }

  async function destroyLab(instanceName, zone, studentId) {
    const payload = {
      instance_name: instanceName,
      zone: zone || "us-central1-a",
      student_id: studentId,
      reason: "manual_student_request",
    };

    const resp = await fetch(`${ORCHESTRATOR_BASE_URL}/destroy-lab`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!resp.ok) {
      const err = await resp.json().catch(() => ({}));
      throw new Error(err.detail || `Server error (${resp.status})`);
    }

    return await resp.json();
  }

  async function fetchStudentGrades(studentId) {
    const resp = await fetch(`${ORCHESTRATOR_BASE_URL}/students/${encodeURIComponent(studentId)}/grades`, {
      method: "GET",
      headers: { "Accept": "application/json" },
    });

    if (!resp.ok) {
      const err = await resp.json().catch(() => ({}));
      throw new Error(err.detail || `Failed to fetch student grades (${resp.status})`);
    }

    return await resp.json();
  }

  // ── Countdown Timer ──────────────────────────────────────────────────────

  function startCountdown(labId, expiresAtISO, displayEl, onExpire) {
    if (activeTimers[labId]) {
      clearInterval(activeTimers[labId]);
    }

    const targetTime = new Date(expiresAtISO).getTime();

    function update() {
      const now = Date.now();
      const diff = targetTime - now;

      if (diff <= 0) {
        clearInterval(activeTimers[labId]);
        delete activeTimers[labId];
        displayEl.innerHTML = `<span class="oztp-badge--expired">EXPIRED</span> Lab VM decommissioned.`;
        if (typeof onExpire === "function") onExpire();
        return;
      }

      const totalSeconds = Math.floor(diff / 1000);
      const minutes = Math.floor(totalSeconds / 60);
      const seconds = totalSeconds % 60;
      const formatted = `${String(minutes).padStart(2, "0")}:${String(seconds).padStart(2, "0")}`;

      displayEl.innerHTML = `<span class="oztp-timer-clock">⏱ ${formatted} remaining</span> (Auto-destruct failsafe)`;
    }

    update();
    activeTimers[labId] = setInterval(update, TIMER_INTERVAL_MS);
  }

  // ── Lab Console UI Builder ───────────────────────────────────────────────

  function buildLabLauncher(container) {
    const labId = container.dataset.labId;
    if (!labId) return;

    const labTitle = container.dataset.labTitle || labId;
    const currentStudentId = getStoredStudentId();
    const activeLab = getActiveLab(labId);
    const isWindows = labId.startsWith("az-win-");
    const osName = isWindows ? "Windows Server Core 2022" : "Ubuntu 24.04 LTS";
    const shutdownCmd = isWindows ? "& shutdown.exe /s /t 2700" : "shutdown -h +45";

    container.innerHTML = `
      <div class="oztp-lab-panel">
        <div class="oztp-lab-panel__header">
          <div class="oztp-lab-panel__title-box">
            <span class="oztp-lab-panel__pill">LIVE HANDS-ON LAB</span>
            <h3 class="oztp-lab-panel__title">${labTitle}</h3>
            <span class="oztp-lab-panel__sub">${labId} &bull; Spot VM (${osName}) &bull; 45m Session</span>
          </div>
          <div class="oztp-lab-panel__health" id="health-${labId}">
            <span class="oztp-pulse oztp-pulse--checking"></span>
            <span class="health-label">Checking orchestrator...</span>
          </div>
        </div>

        <div class="oztp-lab-panel__body">
          <div class="oztp-lab-controls">
            <div class="oztp-form-group">
              <label for="student-id-${labId}">Student ID or Alias:</label>
              <input type="text" id="student-id-${labId}" class="oztp-input" value="${currentStudentId}" placeholder="e.g. student-alice">
              <span class="oztp-input-hint">Used to record grades, generate completion receipts, and tag spot instances.</span>
            </div>

            <div class="oztp-btn-row">
              <button class="oztp-btn oztp-btn--primary" id="btn-start-${labId}">
                🚀 Launch Lab VM
              </button>
              <button class="oztp-btn oztp-btn--secondary" id="btn-grade-${labId}">
                📊 Check Grades &amp; Receipts
              </button>
              <button class="oztp-btn oztp-btn--danger" id="btn-destroy-${labId}" style="display: none;">
                🛑 Destroy Lab Early
              </button>
            </div>
          </div>

          <!-- Live VM Status Container -->
          <div class="oztp-lab-status" id="status-${labId}" style="display: none;"></div>

          <!-- Grade Inspection Output Container -->
          <div class="oztp-lab-grade-results" id="grades-${labId}" style="display: none;"></div>
        </div>

        <div class="oztp-lab-panel__footer">
          <span>Cloud Run Orchestrator: <code>${ORCHESTRATOR_BASE_URL}</code></span>
          <span>Failsafe auto-shutdown: <code>${shutdownCmd}</code></span>
        </div>
      </div>
    `;

    // DOM Elements
    const studentInput = container.querySelector(`#student-id-${labId}`);
    const startBtn = container.querySelector(`#btn-start-${labId}`);
    const gradeBtn = container.querySelector(`#btn-grade-${labId}`);
    const destroyBtn = container.querySelector(`#btn-destroy-${labId}`);
    const statusBox = container.querySelector(`#status-${labId}`);
    const gradesBox = container.querySelector(`#grades-${labId}`);
    const healthBox = container.querySelector(`#health-${labId}`);

    // Update stored student ID on change
    studentInput.addEventListener("input", () => {
      setStoredStudentId(studentInput.value);
    });

    // Check orchestrator health
    checkOrchestratorHealth().then((res) => {
      if (res.healthy) {
        healthBox.innerHTML = `
          <span class="oztp-pulse oztp-pulse--green"></span>
          <span class="health-label">Orchestrator Live (${res.data.zone || 'us-central1-a'})</span>
        `;
      } else {
        healthBox.innerHTML = `
          <span class="oztp-pulse oztp-pulse--red"></span>
          <span class="health-label">Orchestrator Offline / Degraded</span>
        `;
      }
    });

    // Render active VM if session stored
    if (activeLab && new Date(activeLab.expires_at).getTime() > Date.now()) {
      renderActiveLabView(activeLab);
    } else if (activeLab) {
      setActiveLab(labId, null);
    }

    function renderActiveLabView(labData) {
      destroyBtn.style.display = "inline-flex";
      startBtn.disabled = true;
      startBtn.textContent = "⚡ Lab VM Running";
      statusBox.style.display = "block";

      const isWin = (labData.lab_id && labData.lab_id.startsWith("az-win-")) || labId.startsWith("az-win-");
      const defaultSshCmd = isWin
        ? `gcloud compute ssh lab-admin@${labData.instance_name} --zone ${labData.zone || 'us-central1-a'} --tunnel-through-iap`
        : `gcloud compute ssh student@${labData.instance_name} --zone ${labData.zone || 'us-central1-a'}`;
      const credsHtml = isWin
        ? `<span>Default credentials: User: <code>lab-admin</code> &bull; Elevated Session: PowerShell as Administrator</span><br/><span>Terminal In-VM verification: <code>powershell.exe -File C:\\oztp\\verify.ps1 -Submit</code></span>`
        : `<span>Default credentials: User: <code>student</code> &bull; Password: <code>absolutezero</code> &bull; Full Sudo: <code>sudo -i</code></span><br/><span>Terminal In-VM verification: <code>python3 /home/student/verify.py --submit</code></span>`;

      statusBox.innerHTML = `
        <div class="oztp-vm-banner oztp-vm-banner--active">
          <div class="oztp-vm-banner__top">
            <div>
              <strong>Spot VM Active:</strong> <code>${labData.instance_name}</code>
              <span class="oztp-badge--zone">${labData.zone || 'us-central1-a'}</span>
            </div>
            <div id="timer-${labId}" class="oztp-timer-box"></div>
          </div>

          <div class="oztp-vm-banner__message">${labData.message || 'Lab VM is staged and ready for practice.'}</div>

          <div class="oztp-ssh-box">
            <div class="oztp-ssh-box__header">
              <span>Google Cloud SDK Connection:</span>
              <button class="oztp-copy-btn" id="copy-ssh-${labId}" title="Copy SSH command">Copy Command</button>
            </div>
            <pre class="oztp-code-block"><code>${labData.ssh_connect_command || defaultSshCmd}</code></pre>
            <div class="oztp-ssh-box__hints">
              ${credsHtml}
            </div>
          </div>
        </div>
      `;

      const timerEl = statusBox.querySelector(`#timer-${labId}`);
      startCountdown(labId, labData.expires_at, timerEl, () => {
        setActiveLab(labId, null);
        destroyBtn.style.display = "none";
        startBtn.disabled = false;
        startBtn.textContent = "🚀 Launch Lab VM";
      });

      const copyBtn = statusBox.querySelector(`#copy-ssh-${labId}`);
      if (copyBtn) {
        copyBtn.addEventListener("click", () => {
          const cmd = labData.ssh_connect_command || defaultSshCmd;
          navigator.clipboard.writeText(cmd).then(() => {
            copyBtn.textContent = "Copied!";
            setTimeout(() => { copyBtn.textContent = "Copy Command"; }, 2000);
          });
        });
      }
    }

    // ── Start Lab Handler ──
    startBtn.addEventListener("click", async () => {
      const studentId = (studentInput.value || "student-user").trim();
      setStoredStudentId(studentId);

      const isWin = labId.startsWith("az-win-");
      const stagingDesc = isWin
        ? "Staging Windows Server Core 2022 and OpenSSH/RDP baselines (~90-120 seconds)."
        : "Staging Ubuntu 24.04 LTS and security baselines (~60-90 seconds).";

      startBtn.disabled = true;
      startBtn.innerHTML = `<span class="oztp-spinner"></span> Provisioning Spot VM...`;
      statusBox.style.display = "block";
      statusBox.innerHTML = `
        <div class="oztp-vm-banner oztp-vm-banner--provisioning">
          <div class="oztp-loading-row">
            <span class="oztp-spinner"></span>
            <div>
              <strong>Dispatching request to Cloud Run Orchestrator...</strong>
              <p>Allocating preemptible Spot VM in GCP zone <code>us-central1-a</code>. ${stagingDesc}</p>
            </div>
          </div>
        </div>
      `;

      try {
        const result = await startLab(studentId, labId);
        setActiveLab(labId, result);
        renderActiveLabView(result);
      } catch (err) {
        startBtn.disabled = false;
        startBtn.textContent = "🚀 Launch Lab VM";
        statusBox.innerHTML = `
          <div class="oztp-vm-banner oztp-vm-banner--error">
            <strong>Provisioning Failed:</strong> ${err.message}
            <br><small>If you recently launched a lab, wait a moment or check if another lab is running.</small>
          </div>
        `;
      }
    });

    // ── Destroy Lab Handler ──
    destroyBtn.addEventListener("click", async () => {
      const active = getActiveLab(labId);
      if (!active) return;

      if (!confirm(`Are you sure you want to tear down instance ${active.instance_name} early? Any unsaved changes in the VM will be deleted.`)) {
        return;
      }

      destroyBtn.disabled = true;
      destroyBtn.textContent = "Destroying...";

      try {
        await destroyLab(active.instance_name, active.zone, active.student_id);
        if (activeTimers[labId]) {
          clearInterval(activeTimers[labId]);
          delete activeTimers[labId];
        }
        setActiveLab(labId, null);
        statusBox.innerHTML = `
          <div class="oztp-vm-banner oztp-vm-banner--success">
            <strong>Lab VM Successfully Destroyed:</strong> Instance <code>${active.instance_name}</code> has been terminated and removed from GCP.
          </div>
        `;
        destroyBtn.style.display = "none";
        startBtn.disabled = false;
        startBtn.textContent = "🚀 Launch Lab VM";
      } catch (err) {
        destroyBtn.disabled = false;
        destroyBtn.textContent = "🛑 Destroy Lab Early";
        alert(`Failed to destroy lab: ${err.message}`);
      }
    });

    // ── Check Grade Handler ──
    gradeBtn.addEventListener("click", async () => {
      const studentId = (studentInput.value || "student-user").trim();
      setStoredStudentId(studentId);

      gradeBtn.disabled = true;
      gradeBtn.innerHTML = `<span class="oztp-spinner"></span> Querying...`;
      gradesBox.style.display = "block";
      gradesBox.innerHTML = `<div class="oztp-grade-loading"><span class="oztp-spinner"></span> Fetching verified submission records for <code>${studentId}</code>...</div>`;

      try {
        const gradeData = await fetchStudentGrades(studentId);
        const grades = gradeData.grades || [];
        // Find grades matching this lab
        const matching = grades.filter((g) => g.lab_id === labId);

        const isWin = labId.startsWith("az-win-");
        const verifyCmd = isWin ? "powershell.exe -File C:\\oztp\\verify.ps1 -Submit" : "python3 /home/student/verify.py --submit";
        const verifyRetryCmd = isWin ? "powershell.exe -File C:\\oztp\\verify.ps1 -Submit" : "python3 verify.py --submit";

        if (matching.length === 0) {
          gradesBox.innerHTML = `
            <div class="oztp-grade-card oztp-grade-card--empty">
              <h4>No Submissions Found for ${labId}</h4>
              <p>No verified grade record has been received yet for student <code>${studentId}</code> on this lab.</p>
              <div class="oztp-grade-instructions">
                <strong>How to complete verification:</strong>
                <ol>
                  <li>Log into your Spot VM via SSH.</li>
                  <li>Follow the student guide instructions below to implement the Zero Trust controls.</li>
                  <li>In your VM terminal, execute:
                    <pre><code>${verifyCmd}</code></pre>
                  </li>
                  <li>Once executed, click <em>Check Grades &amp; Receipts</em> again to view your cryptographic token.</li>
                </ol>
              </div>
            </div>
          `;
        } else {
          // Display newest grade first
          const latest = matching[matching.length - 1];
          const isPassed = latest.passed;
          const score = latest.score;
          const token = latest.verification_token || "OZTP-PENDING";

          let checksHtml = "";
          if (latest.checks && Array.isArray(latest.checks)) {
            checksHtml = `
              <div class="oztp-checks-list">
                <h5>Verification Checks Breakdown:</h5>
                <ul>
                  ${latest.checks.map((c) => `
                    <li class="${c.status === 'PASS' ? 'check-pass' : 'check-fail'}">
                      <span class="check-badge">${c.status}</span>
                      <strong>${c.name}</strong>
                      <span class="check-details">${c.details}</span>
                    </li>
                  `).join("")}
                </ul>
              </div>
            `;
          }

          gradesBox.innerHTML = `
            <div class="oztp-grade-card ${isPassed ? 'oztp-grade-card--pass' : 'oztp-grade-card--fail'}">
              <div class="oztp-grade-card__header">
                <div>
                  <span class="oztp-grade-status ${isPassed ? 'status-pass' : 'status-fail'}">
                    ${isPassed ? 'PASSED &amp; CERTIFIED' : 'ACTION REQUIRED'}
                  </span>
                  <h4>${latest.lab_title || labTitle}</h4>
                  <span class="oztp-grade-meta">Student: <code>${latest.student_id}</code> &bull; Timestamp: ${new Date(latest.timestamp).toLocaleString()}</span>
                </div>
                <div class="oztp-grade-score-circle">
                  <span class="score-num">${score}%</span>
                  <span class="score-label">Score</span>
                </div>
              </div>

              ${isPassed ? `
                <div class="oztp-token-box">
                  <span class="token-label">Absolute Zero Academy Verification Token:</span>
                  <code class="token-val">${token}</code>
                  <button class="oztp-copy-btn" id="copy-token-${labId}">Copy Token</button>
                </div>
              ` : `
                <div class="oztp-token-box oztp-token-box--fail">
                  <span>Score below 100%. Review the failed checks below and run <code>${verifyRetryCmd}</code> to retry.</span>
                </div>
              `}

              ${checksHtml}
            </div>
          `;

          const copyTokenBtn = gradesBox.querySelector(`#copy-token-${labId}`);
          if (copyTokenBtn) {
            copyTokenBtn.addEventListener("click", () => {
              navigator.clipboard.writeText(token).then(() => {
                copyTokenBtn.textContent = "Copied!";
                setTimeout(() => { copyTokenBtn.textContent = "Copy Token"; }, 2000);
              });
            });
          }
        }
      } catch (err) {
        gradesBox.innerHTML = `
          <div class="oztp-grade-card oztp-grade-card--fail">
            <h4>Error Fetching Grades</h4>
            <p>${err.message}</p>
          </div>
        `;
      } finally {
        gradeBtn.disabled = false;
        gradeBtn.textContent = "📊 Check Grades & Receipts";
      }
    });
  }

  // ── Global Student Transcript Dashboard Builder ─────────────────────────

  const ALL_LABS = [
    { id: "az-lin-01-mfa", title: "Control #1: Multi-Factor Authentication", pillar: "Identity", path: "az-lin-01-mfa/", os: "Linux" },
    { id: "az-win-01-mfa", title: "Control #1: MFA & Remote Access", pillar: "Identity", path: "az-win-01-mfa/", os: "Windows Core" },
    { id: "az-lin-02-inventory", title: "Control #2: Asset & Cryptographic Inventory", pillar: "Devices", path: "az-lin-02-inventory/", os: "Linux" },
    { id: "az-lin-03-leastpriv", title: "Control #3: Least Privilege & Admin Hygiene", pillar: "Identity", path: "az-lin-03-leastpriv/", os: "Linux" },
    { id: "az-lin-04-encrypt", title: "Control #4: Data Encryption & Hybrid PQ-TLS", pillar: "Data", path: "az-lin-04-encrypt/", os: "Linux" },
    { id: "az-lin-05-appcontrol", title: "Control #5: OS-Native AppArmor Lockdown", pillar: "Devices + Apps", path: "az-lin-05-appcontrol/", os: "Linux" },
    { id: "az-lin-06-patch", title: "Control #6: Automated Unattended Upgrades", pillar: "Devices", path: "az-lin-06-patch/", os: "Linux" },
    { id: "az-lin-07-access", title: "Control #7: Immediate Access Revocation", pillar: "Identity", path: "az-lin-07-access/", os: "Linux" },
    { id: "az-lin-08-segment", title: "Control #8: OS-Native UFW Microsegmentation", pillar: "Networks", path: "az-lin-08-segment/", os: "Linux" },
    { id: "az-lin-09-audit", title: "Control #9: Auditd & Tamper-Resistant Logging", pillar: "Visibility", path: "az-lin-09-audit/", os: "Linux" },
    { id: "az-lin-10-backup", title: "Control #10: Immutable Backups & Recovery Drill", pillar: "Data", path: "az-lin-10-backup/", os: "Linux" },
    { id: "az-lin-11-staging", title: "Special Edition: Staging Under Siege (AI Testbeds)", pillar: "Cloud / Staging", path: "az-lin-11-staging/", os: "Linux" },
  ];

  function buildStudentDashboard(container) {
    const defaultStudent = getStoredStudentId();

    container.innerHTML = `
      <div class="oztp-dashboard-box">
        <div class="oztp-dashboard-box__header">
          <div>
            <h3>🎓 Absolute Zero Academy Transcript &amp; Lab Grades</h3>
            <p>Enter your Student ID to query live completion tokens and certification receipts from the Cloud Run Orchestrator.</p>
          </div>
          <div id="dash-health" class="oztp-lab-panel__health">
            <span class="oztp-pulse oztp-pulse--checking"></span>
            <span class="health-label">Checking orchestrator...</span>
          </div>
        </div>

        <div class="oztp-dashboard-input-row">
          <input type="text" id="dash-student-id" class="oztp-input" value="${defaultStudent}" placeholder="Enter Student ID (e.g. student-alice)">
          <button id="dash-fetch-btn" class="oztp-btn oztp-btn--primary">Fetch Transcript</button>
        </div>

        <div id="dash-results" class="oztp-dashboard-results">
          <div class="oztp-dashboard-placeholder">
            Click <strong>Fetch Transcript</strong> to view your progress across all 10 Linux Zero Trust labs.
          </div>
        </div>
      </div>
    `;

    const studentInput = container.querySelector("#dash-student-id");
    const fetchBtn = container.querySelector("#dash-fetch-btn");
    const resultsBox = container.querySelector("#dash-results");
    const healthEl = container.querySelector("#dash-health");

    // Check health
    checkOrchestratorHealth().then((res) => {
      if (res.healthy) {
        healthEl.innerHTML = `
          <span class="oztp-pulse oztp-pulse--green"></span>
          <span class="health-label">Orchestrator Online</span>
        `;
      } else {
        healthEl.innerHTML = `
          <span class="oztp-pulse oztp-pulse--red"></span>
          <span class="health-label">Offline</span>
        `;
      }
    });

    studentInput.addEventListener("input", () => {
      setStoredStudentId(studentInput.value);
    });

    fetchBtn.addEventListener("click", async () => {
      const studentId = (studentInput.value || "student-user").trim();
      setStoredStudentId(studentId);

      fetchBtn.disabled = true;
      fetchBtn.innerHTML = `<span class="oztp-spinner"></span> Loading...`;
      resultsBox.innerHTML = `<div class="oztp-grade-loading"><span class="oztp-spinner"></span> Querying orchestrator records for <code>${studentId}</code>...</div>`;

      try {
        const data = await fetchStudentGrades(studentId);
        const grades = data.grades || [];
        const completedMap = {};

        grades.forEach((g) => {
          if (g.passed) {
            completedMap[g.lab_id] = g;
          }
        });

        const totalPassed = Object.keys(completedMap).length;
        const percent = Math.round((totalPassed / ALL_LABS.length) * 100);

        resultsBox.innerHTML = `
          <div class="oztp-transcript-summary">
            <div class="summary-left">
              <h4>Transcript for: <code>${studentId}</code></h4>
              <p>Completion: <strong>${totalPassed} of ${ALL_LABS.length} Labs Passed</strong> (${percent}%)</p>
            </div>
            <div class="progress-bar-container">
              <div class="progress-bar" style="width: ${percent}%;"></div>
            </div>
          </div>

          <div class="oztp-transcript-table-wrap">
            <table class="oztp-transcript-table">
              <thead>
                <tr>
                  <th>Lab Module</th>
                  <th>CISA Pillar</th>
                  <th>Status</th>
                  <th>Score</th>
                  <th>Verification Token</th>
                  <th>Action</th>
                </tr>
              </thead>
              <tbody>
                ${ALL_LABS.map((lab) => {
                  const passData = completedMap[lab.id];
                  const isDone = !!passData;
                  const osLabel = lab.os === 'Windows Core' ? '🪟 Windows Core' : '🐧 Linux';
                  return `
                    <tr class="${isDone ? 'row-passed' : 'row-pending'}">
                      <td>
                        <strong>${lab.title}</strong>
                        <div class="oztp-dim-id"><code>${lab.id}</code> &bull; <span class="oztp-badge--zone" style="margin-left:0;">${osLabel}</span></div>
                      </td>
                      <td><span class="oztp-badge--pillar">${lab.pillar}</span></td>
                      <td>
                        ${isDone
                          ? '<span class="oztp-badge--pass">PASSED</span>'
                          : '<span class="oztp-badge--pending">NOT COMPLETED</span>'}
                      </td>
                      <td>${isDone ? passData.score + '%' : '—'}</td>
                      <td>
                        ${isDone
                          ? `<code class="oztp-token-code">${passData.verification_token}</code>`
                          : '<span class="dim">—</span>'}
                      </td>
                      <td>
                        <a href="${lab.path}" class="oztp-btn oztp-btn--sm">
                          ${isDone ? 'Review Lab' : 'Launch Lab →'}
                        </a>
                      </td>
                    </tr>
                  `;
                }).join("")}
              </tbody>
            </table>
          </div>
        `;
      } catch (err) {
        resultsBox.innerHTML = `
          <div class="oztp-vm-banner oztp-vm-banner--error">
            Failed to retrieve transcript: ${err.message}
          </div>
        `;
      } finally {
        fetchBtn.disabled = false;
        fetchBtn.textContent = "Fetch Transcript";
      }
    });
  }

  // ── Global Status Bar Indicator ──────────────────────────────────────────

  function buildStatusBadge(container) {
    checkOrchestratorHealth().then((res) => {
      if (res.healthy) {
        container.innerHTML = `
          <div class="oztp-global-orch-status oztp-global-orch-status--online">
            <span class="oztp-pulse oztp-pulse--green"></span>
            <span>Cloud Run Orchestrator: <strong>Online</strong> (us-central1-a) &bull; Ephemeral Spot VMs Ready</span>
          </div>
        `;
      } else {
        container.innerHTML = `
          <div class="oztp-global-orch-status oztp-global-orch-status--offline">
            <span class="oztp-pulse oztp-pulse--red"></span>
            <span>Cloud Run Orchestrator: <strong>Offline</strong></span>
          </div>
        `;
      }
    });
  }

  // ── Initialization Hook ──────────────────────────────────────────────────

  function init() {
    // Mount lab launchers
    const launchers = document.querySelectorAll(".oztp-lab-launcher");
    launchers.forEach((el) => {
      if (!el.dataset.initialized) {
        el.dataset.initialized = "true";
        buildLabLauncher(el);
      }
    });

    // Mount dashboard
    const dashboards = document.querySelectorAll(".oztp-student-dashboard");
    dashboards.forEach((el) => {
      if (!el.dataset.initialized) {
        el.dataset.initialized = "true";
        buildStudentDashboard(el);
      }
    });

    // Mount status badges
    const badges = document.querySelectorAll(".oztp-orchestrator-status");
    badges.forEach((el) => {
      if (!el.dataset.initialized) {
        el.dataset.initialized = "true";
        buildStatusBadge(el);
      }
    });
  }

  // MkDocs Material instant navigation subscription
  if (typeof document$ !== "undefined") {
    document$.subscribe(init);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
