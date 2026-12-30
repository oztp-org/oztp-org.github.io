# Step-Through Standard (`oztp.org`)

Standardize every future incident step-through in `oztp-org/oztp-org.github.io` under `docs/step-throughs/<slug>/index.html` (served at `/step-throughs/<slug>/`).

## 1. Artifact & Build Contract
- **Self-contained single file:** Inline CSS, SVG, and JS; zero external runtime dependencies.
- **Standalone passthrough:** `mkdocs build --strict` must copy it verbatim to `site/step-throughs/<slug>/index.html` without wrapping it in Material theme chrome.
- **No per-breach VMs:** Do not scaffold custom VMs per incident; reference existing EZ Start / Top 10 guidance and the 12+12 lab matrix where relevant.

## 2. UI & Content Structure
- **Shell parity:** 5-step flow strip, **Attack Path** vs. **With Zero Trust Principles** toggle, light/dark theme toggle, `←`/`→` keyboard support, and **Carousel Slides** / print view.
- **Vendor-neutral framing:** Keep step titles, diagrams, and mitigations vendor-neutral.
- **Posture Tier mapping:** Tag each step's mitigation panel with its standardized posture tier:
  - Tier 0: Legacy (unmitigated attack state / perimeter trust)
  - Tier 1: Foundations (`/ez-start/#phase-1-identity-device-gate`)
  - Tier 2: Enforced (`/ez-start/#phase-2-access-blast-radius`)
  - Tier 3: Continuous (`/ez-start/#phase-3-visibility-recovery`)
- **Footer slots:** Compact grounded timeline (dates, scope, attribution) plus a **Related EZ Start Controls** bar linking Tier 1–3 and `/top10/`.

## 3. Integration & QA
- In `docs/blog/posts/top-10-breaches-2026.md`, add `*(See our [<Title>](/step-throughs/<slug>/) interactive step-through.)*` at the end of **What Happened:**.
- Confirm `head -n 5 site/step-throughs/<slug>/index.html` starts with `<!DOCTYPE html>`.
- Confirm `mkdocs build --strict` passes with no new regressions on the route.
