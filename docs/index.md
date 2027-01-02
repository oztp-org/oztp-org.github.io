---
title: Open Zero Trust Project — Free, Open Source Zero Trust Security
description: Free, open source Zero Trust security tools, architectural doctrine, and hands-on guidance for organizations of every size.
hide:
  - navigation
  - toc
page_type: home
---

<!-- Hero Section Band -->
<section class="oztp-band oztp-band--hero">
  <div class="oztp-container">
    <div class="hero">
      <h1>Zero Trust.<br>For Every Organization.</h1>
      <p class="tagline">
        OZTP builds free, open source tools and architectural doctrine that help organizations pursue Zero Trust security — practical controls, clear guidance, no vendor lock-in.
      </p>

      <div class="framework-strip">
        <span class="framework-strip__label">Framework Alignment:</span>
        <a class="framework-badge" href="frameworks/#nist-sp-800-207">NIST SP 800-207</a>
        <a class="framework-badge" href="frameworks/#cisa-ztmm-v2">CISA ZTMM v2</a>
        <a class="framework-badge" href="frameworks/#cis-controls-v8">CIS Controls v8</a>
        <a class="framework-badge" href="frameworks/#iso-27001">ISO/IEC 27001</a>
      </div>

      <div class="hero-secondary-links">
        <a href="https://github.com/oztp-org" target="_blank" rel="noopener">View on GitHub &nearr;</a>
        <span class="hero-link-sep">&bull;</span>
        <a href="#cyber-news-journal">Cyber News Journal &darr;</a>
      </div>
    </div>
  </div>
</section>

<!-- Band: Core Architecture & Guidance -->
<section class="oztp-band oztp-band--alt">
  <div class="oztp-container">
    <div class="oztp-section-header">
      <span class="oztp-section-eyebrow">PRACTITIONER RESOURCES &amp; SPECIFICATIONS</span>
      <h2 class="oztp-section-title">Core Architecture &amp; Guidance</h2>
      <p class="oztp-section-desc">
        Actionable Zero Trust primers, OS-native enforcement controls, containerized control platforms, and hands-on training curricula.
      </p>
    </div>

    <div class="oztp-card-grid">
      <!-- Primer 1: No Root Zero Trust -->
      <a href="no-root-zero-trust/" class="oztp-card">
        <div class="oztp-card__meta">
          <span class="oztp-badge oztp-badge--doctrine">Doctrine</span>
          <span class="oztp-card__read-time">&#9201; 6 min read</span>
        </div>
        <h3 class="oztp-card__title">No Root Zero Trust (NRZT)</h3>
        <p class="oztp-card__desc">
          Why standing superuser rights and unchecked administrative privilege represent the single greatest SPOF in modern enterprise computing—and how to enforce Zero Standing Privilege.
        </p>
        <div class="oztp-card__footer">
          <span class="oztp-card__action">Read NRZT Doctrine &rarr;</span>
        </div>
      </a>

      <!-- Primer 2: EZ Start & Top 10 Controls -->
      <a href="ez-start/" class="oztp-card">
        <div class="oztp-card__meta">
          <span class="oztp-badge oztp-badge--guide">Guide</span>
          <span class="oztp-card__read-time">&#9201; 8 min read</span>
        </div>
        <h3 class="oztp-card__title">EZ Start &amp; Top 10 Controls</h3>
        <p class="oztp-card__desc">
          A low-friction 3-phase &times; 4-step rollout guide, interactive 12-step baseline temperature assessment, native OS tooling catalog, and operational SOC 2 sidecar bridge.
        </p>
        <div class="oztp-card__footer">
          <span class="oztp-card__action">Launch EZ Start Guide &rarr;</span>
        </div>
      </a>

      <!-- Primer 3: Stop the SPOF -->
      <a href="blog/2026/05/09/stop-the-spof/" class="oztp-card">
        <div class="oztp-card__meta">
          <span class="oztp-badge oztp-badge--advisory">Advisory</span>
          <span class="oztp-card__read-time">&#9201; 7 min read</span>
        </div>
        <h3 class="oztp-card__title">Stop the SPOF: Incident Post-Mortems</h3>
        <p class="oztp-card__desc">
          Real-world breach autopsies (WannaCry, SolarWinds, LastPass) demonstrating how implicit trust creates single points of failure—with a self-audit checklist to eliminate them.
        </p>
        <div class="oztp-card__footer">
          <span class="oztp-card__action">Read Incident Analysis &rarr;</span>
        </div>
      </a>

      <!-- Deep Card 1: Device Agent & OS Controls -->
      <a href="products/device-agent/" class="oztp-card">
        <div class="oztp-card__meta">
          <span class="oztp-badge oztp-badge--tools">Tools</span>
          <span class="oztp-card__read-time">&#9201; 10 min read</span>
        </div>
        <h3 class="oztp-card__title">Device Agent &amp; OS-Native Controls</h3>
        <p class="oztp-card__desc">
          Deploy kernel-enforced application control (WDAC / App Control for Business on Windows, AppArmor on Linux), verify cryptographic hardware health (TPM 2.0), and detect configuration drift.
        </p>
        <div class="oztp-card__footer">
          <span class="oztp-card__action">Inspect Agent Telemetry &rarr;</span>
        </div>
      </a>

      <!-- Deep Card 2: Control Platform Architecture -->
      <a href="products/control-platform/" class="oztp-card">
        <div class="oztp-card__meta">
          <span class="oztp-badge oztp-badge--tools">Tools</span>
          <span class="oztp-card__read-time">&#9201; 8 min read</span>
        </div>
        <h3 class="oztp-card__title">Control Platform Architecture</h3>
        <p class="oztp-card__desc">
          Deploy a containerized Python/FastAPI control plane on GCP Cloud Run with PostgreSQL, multi-tenant per-device API authentication, and centralized WDAC posture ingestion.
        </p>
        <div class="oztp-card__footer">
          <span class="oztp-card__action">Review Architecture &rarr;</span>
        </div>
      </a>

      <!-- Deep Card 3: Absolute Zero Academy -->
      <a href="absolute-zero-academy/" class="oztp-card">
        <div class="oztp-card__meta">
          <span class="oztp-badge oztp-badge--curriculum">Curriculum</span>
          <span class="oztp-card__read-time">&#9201; 12 min read</span>
        </div>
        <h3 class="oztp-card__title">Absolute Zero Academy Curriculum</h3>
        <p class="oztp-card__desc">
          A decoupled 3-tier engineering spine (Foundations, Practitioner + SOC 2 Bridge, Architect with NRZT &amp; Pipeline sibling tracks) anchored to NIST SP 800-207 and CISA ZTMM v2.
        </p>
        <div class="oztp-card__footer">
          <span class="oztp-card__action">Explore Academy Objectives &rarr;</span>
        </div>
      </a>

      <!-- Deep Card 4: Hands-On Linux Labs -->
      <a href="labs/" class="oztp-card">
        <div class="oztp-card__meta">
          <span class="oztp-badge oztp-badge--labs">Labs</span>
          <span class="oztp-card__read-time">&#9201; 10 Labs &bull; Cloud Run</span>
        </div>
        <h3 class="oztp-card__title">10 Hands-On Linux Labs</h3>
        <p class="oztp-card__desc">
          Spin up isolated Ubuntu 24.04 Spot VMs on Google Cloud to enforce MFA, AppArmor, LUKS2, UFW microsegmentation, auditd, and immutable backups with automated grading.
        </p>
        <div class="oztp-card__footer">
          <span class="oztp-card__action">Launch Lab Catalog &rarr;</span>
        </div>
      </a>
    </div>
  </div>
</section>

<!-- Band: Cyber News Journal Widget -->
<section class="oztp-band" id="cyber-news-journal">
  <div class="oztp-container">
    <div class="oztp-section-header">
      <span class="oztp-section-eyebrow">CYBER INCIDENT JOURNAL</span>
      <h2 class="oztp-section-title">Emerging Incidents &amp; Zero Trust Lessons Learned</h2>
      <p class="oztp-section-desc">
        Defensive, anti-hype incident briefs synthesized from authoritative advisories by <strong>Agent Zeta</strong> and vetted with practitioner commentary (<strong>HI + AI</strong>).
      </p>
    </div>

    <div id="oztp-journal-container" class="journal-feed-wrap">
      <div id="oztp-journal-entries">
        <p style="font-style: italic; color: #64748b;">Loading latest Zero Trust incident briefs...</p>
      </div>
    </div>
  </div>
</section>

<style>
  .journal-feed-wrap {
    margin: 20px 0 32px 0;
  }
  .journal-widget-list {
    display: flex;
    flex-direction: column;
    gap: 12px;
  }
  .journal-widget-item {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    padding: 14px 18px;
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
  }
  .journal-widget-item:hover {
    border-color: #0284c7;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06);
  }
  .journal-widget-date {
    font-size: 0.82rem;
    color: #64748b;
    white-space: nowrap;
    font-weight: 500;
    min-width: 90px;
  }
  .journal-widget-title {
    flex: 1;
    font-size: 0.98rem;
    font-weight: 600;
    color: #0f172a;
    text-decoration: none;
    line-height: 1.4;
  }
  .journal-widget-title:hover {
    color: #0284c7;
    text-decoration: underline;
  }
  .journal-widget-tag {
    display: inline-block;
    padding: 2px 10px;
    background: #dcfce7;
    color: #166534;
    border: 1px solid #bbf7d0;
    border-radius: 9999px;
    font-size: 0.72rem;
    font-weight: 600;
    white-space: nowrap;
  }

  /* Adaptive dark mode support for MkDocs Material slate theme */
  [data-md-color-scheme="slate"] .journal-widget-item {
    background: #1e293b;
    border-color: #334155;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.2);
  }
  [data-md-color-scheme="slate"] .journal-widget-item:hover {
    border-color: #38bdf8;
  }
  [data-md-color-scheme="slate"] .journal-widget-date {
    color: #94a3b8;
  }
  [data-md-color-scheme="slate"] .journal-widget-title {
    color: #f8fafc;
  }
  [data-md-color-scheme="slate"] .journal-widget-title:hover {
    color: #38bdf8;
  }
  [data-md-color-scheme="slate"] .journal-widget-tag {
    background: rgba(20, 83, 45, 0.3);
    color: #86efac;
    border-color: rgba(34, 197, 94, 0.3);
  }

  @media (max-width: 768px) {
    .journal-widget-item {
      flex-direction: column;
      align-items: flex-start;
      gap: 8px;
    }
    .journal-widget-date {
      min-width: auto;
    }
  }
</style>

<script>
  (function() {
    const PUBLIC_FEED_URL = "https://oztp-control-platform-651946913194.us-east1.run.app/api/v1/journal/public?limit=5";

    async function loadPublicJournal() {
      const container = document.getElementById("oztp-journal-entries");
      if (!container) return;

      try {
        const resp = await fetch(PUBLIC_FEED_URL);
        if (!resp.ok) {
          throw new Error("HTTP " + resp.status);
        }
        const entries = await resp.json();
        renderJournalEntries(entries, container);
      } catch (err) {
        container.textContent = "";
        const errMsg = document.createElement("p");
        errMsg.style.cssText = "color:#64748b; font-style:italic;";
        errMsg.textContent = "Live journal feed temporarily unavailable. Please check back shortly.";
        container.appendChild(errMsg);
      }
    }

    function createSafeLink(rawUrl, text) {
      if (!rawUrl || typeof rawUrl !== "string") return null;
      try {
        const parsed = new URL(rawUrl);
        if (parsed.protocol === "https:" || parsed.protocol === "http:") {
          const a = document.createElement("a");
          a.href = parsed.href;
          a.target = "_blank";
          a.rel = "noopener noreferrer";
          a.textContent = text;
          return a;
        }
      } catch (_) {}
      return null;
    }

    function renderJournalEntries(entries, container) {
      container.textContent = "";

      if (!entries || !Array.isArray(entries) || entries.length === 0) {
        const emptyMsg = document.createElement("p");
        emptyMsg.style.cssText = "color:#64748b; font-style:italic;";
        emptyMsg.textContent = "No published incidents at this time. Harvesters scan periodically.";
        container.appendChild(emptyMsg);
        return;
      }

      const list = document.createElement("div");
      list.className = "journal-widget-list";

      for (const entry of entries) {
        if (!entry || typeof entry !== "object") continue;

        const item = document.createElement("div");
        item.className = "journal-widget-item";

        // Date
        if (entry.published_at) {
          const dateSpan = document.createElement("span");
          dateSpan.className = "journal-widget-date";
          try {
            dateSpan.textContent = new Date(entry.published_at).toLocaleDateString(undefined, {
              year: "numeric", month: "short", day: "numeric"
            });
          } catch (_) {
            dateSpan.textContent = String(entry.published_at).slice(0, 10);
          }
          item.appendChild(dateSpan);
        }

        // Linked Title
        const linkUrl = entry.zt_advisory_url || "advisories/";
        const a = createSafeLink(linkUrl, entry.headline || "Untitled Brief") || document.createElement("a");
        if (!a.href) {
          a.href = linkUrl;
          a.textContent = entry.headline || "Untitled Brief";
        }
        a.className = "journal-widget-title";
        item.appendChild(a);

        // Optional HI + AI tag
        const tagText = entry.attribution || "HI + AI";
        if (tagText) {
          const tag = document.createElement("span");
          tag.className = "journal-widget-tag";
          tag.textContent = tagText;
          item.appendChild(tag);
        }

        list.appendChild(item);
      }
      container.appendChild(list);
    }

    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", loadPublicJournal);
    } else {
      loadPublicJournal();
    }
  })();
</script>
