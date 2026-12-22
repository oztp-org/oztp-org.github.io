/* Agent Zeta chat widget — calls the Agent Zeta Cloud Run API */

(function () {
  "use strict";

  const API_URL = "https://oztp-zeta-651946913194.us-east1.run.app/v1/chat";
  const MAX_HISTORY = 10;

  let sessionId = null;
  let history = []; // { role, content }
  let isOpen = false;

  // ── DOM ──────────────────────────────────────────────────────────────────

  function buildWidget() {
    if (document.getElementById("az-fab")) return;

    // FAB button
    const fab = document.createElement("button");
    fab.id = "az-fab";
    fab.title = "Ask Agent Zeta";
    fab.innerHTML = "⚡";
    fab.addEventListener("click", togglePanel);
    document.body.appendChild(fab);

    // Panel
    const panel = document.createElement("div");
    panel.id = "az-panel";
    panel.innerHTML = `
      <div id="az-header">
        <div>
          <h3>Agent Zeta</h3>
          <p>AI Zero Trust Advisor · OZTP</p>
        </div>
        <button id="az-popout" title="Open in new window">↗</button>
        <button id="az-close" title="Close">✕</button>
      </div>
      <div id="az-messages">
        <div class="az-msg assistant">
          Hi! I'm Agent Zeta. Ask me anything about Zero Trust security —
          maturity assessments, NIST, CISA frameworks, or where to start for your organization.
        </div>
      </div>
      <div id="az-input-row">
        <textarea id="az-input" placeholder="Ask a Zero Trust question…" rows="1"></textarea>
        <button id="az-send">Send</button>
      </div>
      <p id="az-disclaimer">Powered by OZTP · For informational use · Not a substitute for a security audit</p>
    `;
    document.body.appendChild(panel);

    document.getElementById("az-close").addEventListener("click", togglePanel);
    document.getElementById("az-popout").addEventListener("click", function () {
      window.open("/chat/", "_blank");
    });
    document.getElementById("az-send").addEventListener("click", sendMessage);
    document.getElementById("az-input").addEventListener("keydown", function (e) {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
      }
    });
    // Auto-resize textarea
    document.getElementById("az-input").addEventListener("input", function () {
      this.style.height = "auto";
      this.style.height = Math.min(this.scrollHeight, 120) + "px";
    });
  }

  function togglePanel() {
    isOpen = !isOpen;
    const panel = document.getElementById("az-panel");
    panel.classList.toggle("open", isOpen);
    if (isOpen) {
      document.getElementById("az-input").focus();
    }
  }

  function appendMessage(role, content) {
    const msgs = document.getElementById("az-messages");
    const div = document.createElement("div");
    div.className = "az-msg " + role;
    div.textContent = content;
    msgs.appendChild(div);
    msgs.scrollTop = msgs.scrollHeight;
    return div;
  }

  async function sendMessage() {
    const input = document.getElementById("az-input");
    const send = document.getElementById("az-send");
    const text = input.value.trim();
    if (!text || send.disabled) return;

    input.value = "";
    input.style.height = "auto";
    appendMessage("user", text);

    history.push({ role: "user", content: text });
    if (history.length > MAX_HISTORY) history = history.slice(-MAX_HISTORY);

    send.disabled = true;
    const thinking = appendMessage("assistant", "…");
    thinking.classList.add("typing");

    try {
      const resp = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ messages: history, session_id: sessionId }),
      });

      if (!resp.ok) {
        const err = await resp.json().catch(() => ({}));
        throw new Error(err.detail || "Request failed (" + resp.status + ")");
      }

      const data = await resp.json();
      sessionId = data.session_id;

      thinking.classList.remove("typing");
      thinking.textContent = data.reply;
      history.push({ role: "assistant", content: data.reply });
      if (history.length > MAX_HISTORY) history = history.slice(-MAX_HISTORY);

    } catch (err) {
      thinking.classList.remove("typing");
      thinking.textContent = "Sorry, I couldn't reach the advisor right now. Please try again.";
      // Roll back the failed user message from history
      history.pop();
      console.error("Agent Zeta error:", err);
    }

    send.disabled = false;
    document.getElementById("az-messages").scrollTop = 9999;
    input.focus();
  }

  // ── Init ─────────────────────────────────────────────────────────────────
  // document$ is MkDocs Material's observable that fires on every instant navigation.
  // Without this, navigation.instant replaces the body and destroys the widget.
  if (typeof document$ !== "undefined") {
    document$.subscribe(buildWidget);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", buildWidget);
  } else {
    buildWidget();
  }
})();

/* ── OZTP Cascading Path Ladder (CompTIA-Style Zero Trust Mountain) ──────── */
(function () {
  "use strict";

  const STEP_CONFIGS = {
    "1": {
      name: "Step 1: EZ Start (Base Camp)",
      badgeName: "Base Camp · Amber Gold",
      statusText: "<strong>Base Camp Posture Active:</strong> You have established the universal technical on-ramp (Top 10 Controls + No Root baseline). Phishing-resistant MFA, inventory, admin segregation, and full-disk encryption eliminate 90% of opportunistic threats. Legacy Step 0 perimeter trust is discarded.",
      coveredSteps: ["1"],
      targetStep: "1",
      defaultBadge: "Base Camp · Top 10 Hygiene",
      targetBadge: "🎯 Selected Target (Base Camp)",
      coveredBadge: "✓ Prerequisite Covered (Step 1)",
    },
    "1A": {
      name: "Step 1A: SOC 2 Bridge (Optional Spur)",
      badgeName: "Optional Spur · Business Trust",
      statusText: "<strong>Optional Spur Active (Business Trust):</strong> Commercial audit readiness achieved by aligning EZ Start hygiene to Trust Services Criteria. <em>Foundational prerequisite Step 1 is verified and covered.</em> Notice: Step 1A is a commercial side-bridge, NOT a shortcut or prerequisite to Absolute Zero (AZ).",
      coveredSteps: ["1"],
      targetStep: "1A",
      defaultBadge: "Optional Spur · Business Trust",
      targetBadge: "🎯 Selected Spur (Business Trust)",
      coveredBadge: "✓ Foundation Satisfied (EZ Start)",
    },
    "2": {
      name: "Step 2: CISA ZTMM & NIST 800-207 (Mid-Mountain)",
      badgeName: "Mid-Mountain · Cooling Down (Teal)",
      statusText: "<strong>Mid-Mountain Maturity Active:</strong> Five-pillar Zero Trust maturity and NIST SP 800-207 policy architecture established. Cascades down to fully satisfy and verify <strong>Step 1 (EZ Start Base Camp)</strong>. Step 0 perimeter trust is abandoned.",
      coveredSteps: ["1"],
      targetStep: "2",
      defaultBadge: "Federal Maturity · Five Pillars",
      targetBadge: "🎯 Selected Target (CISA & NIST)",
      coveredBadge: "✓ Prerequisite Covered by Step 2",
    },
    "3": {
      name: "Step 3: NRZT & Privilege Austerity (High Altitude)",
      badgeName: "High Altitude · Sub-Zero Cobalt",
      statusText: "<strong>High Altitude Engineering Active:</strong> Zero Standing Privilege (ZSP) enforced; production superusers eliminated; real-time drift detection with Privilege Monitor active. Cascades down to verify <strong>Step 2 (Formal Maturity)</strong> and <strong>Step 1 (EZ Start Base Camp)</strong>.",
      coveredSteps: ["1", "2"],
      targetStep: "3",
      defaultBadge: "Engineering Core · ZSP",
      targetBadge: "🎯 Selected Target (NRZT)",
      coveredBadge: "✓ Prerequisite Covered by Step 3",
    },
    "4": {
      name: "Step 4: Absolute Zero (AZ Summit — Cool Blue)",
      badgeName: "Summit Milestone · Cool Blue (0 Kelvin)",
      statusText: "<strong>Cool Blue Summit Achieved:</strong> Verifiable, continuous Zero Trust with cryptographic attestation, immutable WORM logging, and cross-pillar policy validation. Cascades down to comprehensively satisfy and verify <strong>Step 3 (NRZT)</strong>, <strong>Step 2 (CISA & NIST)</strong>, and <strong>Step 1 (EZ Start)</strong>. Step 0 legacy perimeter trust is permanently discarded.",
      coveredSteps: ["1", "2", "3"],
      targetStep: "4",
      defaultBadge: "Summit Milestone · 0 K",
      targetBadge: "🎯 Selected Target (Cool Blue Summit)",
      coveredBadge: "✓ Prerequisite Covered by Step 4",
    }
  };

  let currentTarget = null;

  function initZtPathLadder() {
    const container = document.getElementById("zt-mountain-ladder");
    if (!container) return;

    const cards = container.querySelectorAll(".zt-tier-card");
    const controlButtons = container.querySelectorAll(".zt-control-btn");
    const statusBadge = document.getElementById("zt-status-badge");
    const statusText = document.getElementById("zt-status-text");

    function updateBadge(card, text) {
      const badge = card.querySelector(".zt-tier-badge");
      if (badge) {
        badge.textContent = text;
      }
    }

    function applySelection(targetStep) {
      if (!targetStep || targetStep === "reset" || !STEP_CONFIGS[targetStep]) {
        currentTarget = null;

        if (statusBadge) statusBadge.textContent = "Target: All Milestones (Overview)";
        if (statusText) {
          statusText.innerHTML = "Select any milestone card (Steps 1–4, or Spur 1A) or use the toolbar buttons to preview how higher tiers cascade downward to satisfy lower foundational prerequisites.";
        }

        controlButtons.forEach((btn) => {
          btn.classList.toggle("is-active", btn.getAttribute("data-target-step") === "reset");
        });

        cards.forEach((card) => {
          card.classList.remove("is-target", "is-covered", "is-aspirational", "is-optional-spur");
          const step = card.getAttribute("data-step");
          if (step && STEP_CONFIGS[step]) {
            updateBadge(card, STEP_CONFIGS[step].defaultBadge);
          } else if (step === "0") {
            updateBadge(card, "Legacy Baseline · Abandoned");
          }
          if (card.getAttribute("role") === "button") {
            card.setAttribute("aria-pressed", "false");
          }
        });
        return;
      }

      currentTarget = targetStep;
      const cfg = STEP_CONFIGS[targetStep];

      // Update control buttons
      controlButtons.forEach((btn) => {
        btn.classList.toggle("is-active", btn.getAttribute("data-target-step") === targetStep);
      });

      // Update status banner
      if (statusBadge) statusBadge.textContent = `Target: ${cfg.name}`;
      if (statusText) statusText.innerHTML = cfg.statusText;

      // Update cards
      cards.forEach((card) => {
        const step = card.getAttribute("data-step");
        card.classList.remove("is-target", "is-covered", "is-aspirational", "is-optional-spur");

        if (step === targetStep) {
          card.classList.add("is-target");
          if (card.getAttribute("role") === "button") card.setAttribute("aria-pressed", "true");
          updateBadge(card, cfg.targetBadge);
        } else if (cfg.coveredSteps.includes(step)) {
          card.classList.add("is-covered");
          if (card.getAttribute("role") === "button") card.setAttribute("aria-pressed", "false");
          updateBadge(card, cfg.coveredBadge);
        } else if (step === "1A") {
          card.classList.add("is-optional-spur");
          if (card.getAttribute("role") === "button") card.setAttribute("aria-pressed", "false");
          updateBadge(card, "🔀 Optional Spur (Not for AZ)");
        } else if (step === "0") {
          // Step 0 never gets covered
          if (card.getAttribute("role") === "button") card.setAttribute("aria-pressed", "false");
          updateBadge(card, "⚠️ Legacy Baseline (Abandoned)");
        } else {
          card.classList.add("is-aspirational");
          if (card.getAttribute("role") === "button") card.setAttribute("aria-pressed", "false");
          updateBadge(card, "▲ Higher Milestone");
        }
      });
    }

    // Bind cards
    cards.forEach((card) => {
      if (card.getAttribute("role") === "button") {
        card.addEventListener("click", function (e) {
          if (e.target.closest("a")) return;
          const step = card.getAttribute("data-step");
          if (currentTarget === step) {
            applySelection("reset");
          } else {
            applySelection(step);
          }
        });

        card.addEventListener("keydown", function (e) {
          if (e.key === "Enter" || e.key === " ") {
            if (e.target.closest("a")) return;
            e.preventDefault();
            const step = card.getAttribute("data-step");
            if (currentTarget === step) {
              applySelection("reset");
            } else {
              applySelection(step);
            }
          }
        });
      }
    });

    // Bind toolbar buttons
    controlButtons.forEach((btn) => {
      btn.addEventListener("click", function () {
        const targetStep = btn.getAttribute("data-target-step");
        applySelection(targetStep);
      });
    });

    // Bind Step 0 CTA
    const step0Cta = container.querySelector(".zt-step0-cta-btn");
    if (step0Cta) {
      step0Cta.addEventListener("click", function (e) {
        e.preventDefault();
        applySelection("1");
        const step1Card = container.querySelector('.zt-tier-card[data-step="1"]');
        if (step1Card) {
          step1Card.scrollIntoView({ behavior: "smooth", block: "center" });
          step1Card.focus();
        }
      });
    }

    // Default to Step 4 Summit selected to showcase full CompTIA cascade
    applySelection("4");
  }

  // Hook into MkDocs Material instant navigation lifecycle
  if (typeof document$ !== "undefined") {
    document$.subscribe(initZtPathLadder);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initZtPathLadder);
  } else {
    initZtPathLadder();
  }
})();
