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

      <div class="cta-row">
        <a href="#basics" class="md-button btn-wintergreen">Start with the Basics &darr;</a>
        <a href="#deep-study" class="md-button md-button--primary">Deep Technical Study &darr;</a>
      </div>

      <div class="hero-secondary-links">
        <a href="https://github.com/oztp-org" target="_blank" rel="noopener">View on GitHub &nearr;</a>
        <span class="hero-link-sep">&bull;</span>
        <a href="#cyber-news-journal">Cyber News Journal &darr;</a>
      </div>
    </div>
  </div>
</section>

<!-- Band 1: Two-Track Path Selector -->
<section class="oztp-band oztp-band--compact">
  <div class="oztp-container">
    <div class="oztp-section-header oztp-section-header--center">
      <span class="oztp-section-eyebrow">CHOOSE YOUR PATHWAY</span>
      <h2 class="oztp-section-title">Dual-Track Zero Trust Architecture</h2>
      <p class="oztp-section-desc">
        Whether you are establishing an initial baseline or engineering kernel-enforced application controls across your fleet, select the track suited for your current mission.
      </p>
    </div>

    <div class="oztp-track-grid">
      <!-- Track 01 Card -->
      <a href="#basics" class="oztp-track-card">
        <div class="oztp-track-card__eyebrow">
          <span class="oztp-badge--basics">Track 01 &bull; Foundations</span>
          <span class="oztp-track-card__number">Track 01</span>
        </div>
        <h3 class="oztp-track-card__title">Start with the Basics</h3>
        <p class="oztp-track-card__desc">
          Pragmatic, low-friction entry points designed for IT leaders, security engineers, and teams building a defensible Zero Trust baseline without vendor lock-in.
        </p>
        <ul class="oztp-track-card__features">
          <li><span class="icon-check">&#10003;</span> Eliminate standing root and superuser privilege (NRZT)</li>
          <li><span class="icon-check">&#10003;</span> 3-Phase rollout &amp; interactive temperature check (EZ Start)</li>
          <li><span class="icon-check">&#10003;</span> Real-world incident autopsies &amp; SPOF defense checklist</li>
        </ul>
        <div class="oztp-track-card__footer">
          <span class="oztp-btn oztp-btn--primary">Explore Foundations Track &darr;</span>
        </div>
      </a>

      <!-- Track 02 Card -->
      <a href="#deep-study" class="oztp-track-card">
        <div class="oztp-track-card__eyebrow">
          <span class="oztp-badge--deep">Track 02 &bull; Engineering &amp; Labs</span>
          <span class="oztp-track-card__number">Track 02</span>
        </div>
        <h3 class="oztp-track-card__title">Deep Technical Study</h3>
        <p class="oztp-track-card__desc">
          Architectural deep dives, OS-native policy enforcement, self-hostable control planes, and practitioner training mapped to NIST and CISA standards.
        </p>
        <ul class="oztp-track-card__features">
          <li><span class="icon-check">&#10003;</span> Kernel-enforced application control (WDAC &amp; AppArmor)</li>
          <li><span class="icon-check">&#10003;</span> Multi-tenant FastAPI control plane on GCP Cloud Run</li>
          <li><span class="icon-check">&#10003;</span> 10 browser-launched Spot VM Linux security labs with auto-grading</li>
          <li><span class="icon-check">&#10003;</span> Absolute Zero Academy certification curriculum &amp; blueprints</li>
        </ul>
        <div class="oztp-track-card__footer">
          <span class="oztp-btn oztp-btn--secondary">Explore Deep Study Track &darr;</span>
        </div>
      </a>
    </div>
  </div>
</section>

<!-- Band 2: Track 01 • Foundations: Start with the Basics (Alternating Surface) -->
<section class="oztp-band oztp-band--alt" id="basics-track">
  <span id="basics" class="oztp-anchor-target"></span>
  <div class="oztp-container">
    <div class="oztp-section-header">
      <span class="oztp-section-eyebrow">Track 01 &bull; Foundational Primers</span>
      <h2 class="oztp-section-title">Start with the Basics</h2>
      <p class="oztp-section-desc">
        Essential primers that demystify Zero Trust and replace vendor theater with actionable, high-leverage controls.
      </p>
    </div>

    <div class="oztp-card-grid">
      <!-- Primer 1: No Root Zero Trust -->
      <a href="no-root-zero-trust/" class="oztp-card">
        <div class="oztp-card__meta">
          <span class="oztp-badge--basics">Basics</span>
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
          <span class="oztp-badge--basics">Basics</span>
          <span class="oztp-card__read-time">&#9201; 8 min read</span>
        </div>
        <h3 class="oztp-card__title">EZ Start &amp; Top 10 Controls</h3>
        <p class="oztp-card__desc">
          A low-friction 3-phase rollout guide, interactive 4-tier baseline temperature assessment, native OS tooling catalog, and direct bridge to SOC 2 Type 2 compliance.
        </p>
        <div class="oztp-card__footer">
          <span class="oztp-card__action">Launch EZ Start Guide &rarr;</span>
        </div>
      </a>

      <!-- Primer 3: Stop the SPOF -->
      <a href="blog/2026/05/09/stop-the-spof/" class="oztp-card">
        <div class="oztp-card__meta">
          <span class="oztp-badge--basics">Basics</span>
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
    </div>
  </div>
</section>

<!-- Band 3: Track 02 • Engineering & Labs: Deep Technical Study (Base Surface) -->
<section class="oztp-band" id="deep-study-track">
  <span id="deep-study" class="oztp-anchor-target"></span>
  <div class="oztp-container">
    <div class="oztp-section-header">
      <span class="oztp-section-eyebrow">Track 02 &bull; Architecture &amp; Labs</span>
      <h2 class="oztp-section-title">Deep Technical Study</h2>
      <p class="oztp-section-desc">
        Rigorous architectural specifications, OS-native policy enforcement mechanisms, and practitioner certification curricula.
      </p>
    </div>

    <div class="oztp-card-grid">
      <!-- Deep Card 1: Device Agent & OS Controls -->
      <a href="products/device-agent/" class="oztp-card">
        <div class="oztp-card__meta">
          <span class="oztp-badge--deep">Deep Study</span>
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
          <span class="oztp-badge--deep">Deep Study</span>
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
          <span class="oztp-badge--deep">Deep Study</span>
          <span class="oztp-card__read-time">&#9201; 12 min read</span>
        </div>
        <h3 class="oztp-card__title">Absolute Zero Academy Curriculum</h3>
        <p class="oztp-card__desc">
          Master the formal body of knowledge across NIST SP 800-207, CISA ZTMM v2 (Optimal), CIS Controls v8 (IG3), and download printable blueprints for the AZ Foundations exam.
        </p>
        <div class="oztp-card__footer">
          <span class="oztp-card__action">Explore Academy Objectives &rarr;</span>
        </div>
      </a>

      <!-- Deep Card 4: Hands-On Linux Labs -->
      <a href="labs/" class="oztp-card">
        <div class="oztp-card__meta">
          <span class="oztp-badge--deep">Hands-On Labs</span>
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

<!-- Band 4: Core Principles & Long Haul (Alternating Surface) -->
<section class="oztp-band oztp-band--alt">
  <div class="oztp-container">
    <div class="oztp-section-header">
      <span class="oztp-section-eyebrow">PHILOSOPHY &amp; GOVERNANCE</span>
      <h2 class="oztp-section-title">Core Principles</h2>
      <p class="oztp-section-desc">
        Zero Trust is an ongoing operational commitment, not a product SKU. Everything we produce adheres to four open engineering standards.
      </p>
    </div>

    <div class="principle-grid">
      <div class="principle-card">
        <div class="icon">🛡️</div>
        <h3>Positive Focus</h3>
        <p>Zero Trust is a journey, not a destination. Every improvement — a new control deployed, a gap identified, a team better informed — is a step in the right direction. OZTP builds tools to support that pursuit at every stage.</p>
      </div>
      <div class="principle-card">
        <div class="icon">🔓</div>
        <h3>Open Source</h3>
        <p>All apps are free to download and open source. Run them on your own infrastructure, or use OZTP-hosted services.</p>
      </div>
      <div class="principle-card">
        <div class="icon">🔗</div>
        <h3>No Vendor Lock-in</h3>
        <p>Products are designed to be infrastructure-agnostic. Organizations choose their own cloud, AI provider, and tooling. OZTP works with what you have.</p>
      </div>
      <div class="principle-card">
        <div class="icon">📐</div>
        <h3>Framework Aligned</h3>
        <p>Every control and recommendation maps to a recognized Zero Trust framework — NIST, CISA, CIS, or ISO. No proprietary maturity models.</p>
      </div>
    </div>

    <div style="margin-top: 3rem; padding: 2rem; border-radius: 12px; background: var(--oztp-surface-card); border: 1px solid var(--oztp-surface-border); text-align: center;">
      <h3 style="margin: 0 0 0.5rem; font-size: 1.3rem;">Built for the Long Haul</h3>
      <p style="max-width: 680px; margin: 0 auto 1.5rem; color: var(--oztp-text-muted); line-height: 1.6;">
        Zero Trust is not a product you buy — it's a security posture you build over time. OZTP exists to support that journey for all organizations, no matter the size of their cybersecurity budget or number of devices.
      </p>
      <div style="display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap;">
        <a href="products/device-agent/" class="oztp-btn oztp-btn--primary">Get Started with Device Agent &rarr;</a>
        <a href="products/" class="oztp-btn oztp-btn--secondary">Explore All Products &rarr;</a>
      </div>
    </div>
  </div>
</section>

<!-- Band 5: Emerging Incidents & Zero Trust Lessons Learned (Base Surface) -->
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
    margin: 24px 0 36px 0;
  }
  .journal-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 20px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.04);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
  }
  .journal-card:hover {
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
  }
  .journal-badge-row {
    display: flex;
    gap: 8px;
    align-items: center;
    margin-bottom: 10px;
    flex-wrap: wrap;
  }
  .badge-pill {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 9999px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.02em;
  }
  .badge-pill-hi-ai {
    background: #dcfce7;
    color: #166534;
    border: 1px solid #bbf7d0;
  }
  .badge-pill-comb {
    background: #f3e8ff;
    color: #6b21a8;
    border: 1px solid #e9d5ff;
  }
  .journal-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 16px;
    margin-bottom: 12px;
  }
  .journal-headline {
    margin: 0;
    font-size: 1.25rem;
    font-weight: 700;
    color: #0f172a;
    line-height: 1.35;
  }
  .journal-date {
    font-size: 0.82rem;
    color: #64748b;
    white-space: nowrap;
  }
  .journal-summary {
    font-size: 0.95rem;
    line-height: 1.6;
    color: #334155;
    background: #f8fafc;
    border-left: 3px solid #0284c7;
    border-radius: 6px;
    padding: 12px 16px;
    margin: 14px 0;
  }
  .journal-dan-box {
    background: #f0fdf4;
    border: 1px solid #bbf7d0;
    border-radius: 8px;
    padding: 14px 16px;
    margin: 14px 0;
  }
  .journal-dan-title {
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    font-weight: 700;
    color: #15803d;
    margin-bottom: 6px;
  }
  .journal-dan-text {
    font-size: 0.92rem;
    line-height: 1.55;
    color: #14532d;
    font-style: italic;
    margin: 0;
  }
  .journal-citations {
    margin-top: 14px;
    padding-top: 12px;
    border-top: 1px solid #f1f5f9;
    font-size: 0.82rem;
    color: #64748b;
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
  }
  .journal-citations strong {
    color: #475569;
  }
  .journal-citations a {
    color: #0284c7;
    text-decoration: underline;
    margin-right: 8px;
  }

  /* Adaptive dark mode support for MkDocs Material slate theme */
  [data-md-color-scheme="slate"] .journal-card {
    background: #1e293b;
    border-color: #334155;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.25);
  }
  [data-md-color-scheme="slate"] .journal-headline {
    color: #f8fafc;
  }
  [data-md-color-scheme="slate"] .journal-summary {
    background: #0f172a;
    color: #cbd5e1;
    border-left-color: #38bdf8;
  }
  [data-md-color-scheme="slate"] .journal-dan-box {
    background: rgba(20, 83, 45, 0.2);
    border-color: rgba(34, 197, 94, 0.3);
  }
  [data-md-color-scheme="slate"] .journal-dan-title {
    color: #86efac;
  }
  [data-md-color-scheme="slate"] .journal-dan-text {
    color: #dcfce7;
  }
  [data-md-color-scheme="slate"] .journal-citations {
    border-top-color: #334155;
    color: #94a3b8;
  }
  [data-md-color-scheme="slate"] .journal-citations strong {
    color: #cbd5e1;
  }
  [data-md-color-scheme="slate"] .journal-citations a {
    color: #38bdf8;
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

      for (const entry of entries) {
        if (!entry || typeof entry !== "object") continue;

        const card = document.createElement("article");
        card.className = "journal-card";

        // 1. Badge Row
        const badgeRow = document.createElement("div");
        badgeRow.className = "journal-badge-row";

        const attrBadge = document.createElement("span");
        attrBadge.className = "badge-pill badge-pill-hi-ai";
        attrBadge.textContent = entry.attribution || "HI + AI";
        badgeRow.appendChild(attrBadge);

        if (entry.is_comb) {
          const combBadge = document.createElement("span");
          combBadge.className = "badge-pill badge-pill-comb";
          combBadge.textContent = "⚡ Multi-Source Comb";
          badgeRow.appendChild(combBadge);
        }
        card.appendChild(badgeRow);

        // 2. Header: Headline & Date
        const header = document.createElement("div");
        header.className = "journal-header";

        const headline = document.createElement("h3");
        headline.className = "journal-headline";
        headline.textContent = entry.headline || "Untitled Brief";
        header.appendChild(headline);

        if (entry.published_at) {
          const dateSpan = document.createElement("span");
          dateSpan.className = "journal-date";
          try {
            dateSpan.textContent = new Date(entry.published_at).toLocaleDateString(undefined, {
              year: "numeric", month: "short", day: "numeric"
            });
          } catch (_) {
            dateSpan.textContent = String(entry.published_at).slice(0, 10);
          }
          header.appendChild(dateSpan);
        }
        card.appendChild(header);

        // 3. Executive Summary (Concise Brief)
        if (entry.executive_summary) {
          const summary = document.createElement("div");
          summary.className = "journal-summary";
          summary.textContent = entry.executive_summary;
          card.appendChild(summary);
        }

        // 4. Dan's Take (Practitioner Note)
        const dansTake = entry.human_note || entry.dans_take;
        if (dansTake) {
          const danBox = document.createElement("div");
          danBox.className = "journal-dan-box";

          const danTitle = document.createElement("div");
          danTitle.className = "journal-dan-title";
          danTitle.textContent = "Dan's Take — Practitioner Note";
          danBox.appendChild(danTitle);

          const danText = document.createElement("p");
          danText.className = "journal-dan-text";
          danText.textContent = `“${dansTake}”`;
          danBox.appendChild(danText);

          card.appendChild(danBox);
        }

        // 5. Corroborating Source Link(s) & Advisory Link
        const citationsBox = document.createElement("div");
        citationsBox.className = "journal-citations";

        const label = document.createElement("strong");
        label.textContent = "Sources:";
        citationsBox.appendChild(label);

        let hasLinks = false;
        if (Array.isArray(entry.citations)) {
          for (const c of entry.citations) {
            if (c && c.url) {
              const srcName = c.source || "Advisory";
              const titleText = c.title ? `${srcName}: ${c.title} ↗` : `${srcName} ↗`;
              const a = createSafeLink(c.url, titleText);
              if (a) {
                citationsBox.appendChild(a);
                hasLinks = true;
              }
            }
          }
        }

        if (entry.zt_advisory_url) {
          const advLink = createSafeLink(entry.zt_advisory_url, "OZTP Advisory Reference →");
          if (advLink) {
            citationsBox.appendChild(advLink);
            hasLinks = true;
          }
        }

        if (hasLinks) {
          card.appendChild(citationsBox);
        }

        container.appendChild(card);
      }
    }

    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", loadPublicJournal);
    } else {
      loadPublicJournal();
    }
  })();
</script>
