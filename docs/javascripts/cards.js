/**
 * OZTP Card-to-Article Layout Interactive Controller
 *
 * Provides progressive enhancement for docs/advisories/index.md:
 * - Accessible disclosure management with aria-expanded synchronization
 * - Escape key support for collapsing open cards and returning focus
 * - Lazy-mounting of interactive step-through iframes (zero upfront network requests)
 * - Safe compatibility with MkDocs Material instant navigation (no double-binding)
 */

(function () {
  "use strict";

  /**
   * Initializes all c2a-card details disclosure components and controls
   */
  function initCards() {
    const cards = document.querySelectorAll("details.c2a-card");

    cards.forEach((card, idx) => {
      if (card.dataset.c2aInit) return;
      card.dataset.c2aInit = "true";

      const summary = card.querySelector(".c2a-card__summary") || card.querySelector("summary");
      const body = card.querySelector(".c2a-card__body");

      if (summary) {
        summary.setAttribute("role", "button");
        summary.setAttribute("aria-expanded", card.open ? "true" : "false");

        if (body) {
          if (!body.id) {
            body.id = card.id ? `${card.id}-body` : `c2a-card-body-${idx}`;
          }
          summary.setAttribute("aria-controls", body.id);
        }

        // Keep aria-expanded in sync with native details open state
        card.addEventListener("toggle", function () {
          summary.setAttribute("aria-expanded", card.open ? "true" : "false");
        });

        // Ensure clicking links inside summary (e.g. tier tags) doesn't hijack toggle
        const innerLinks = summary.querySelectorAll("a");
        innerLinks.forEach((link) => {
          link.addEventListener("click", function (e) {
            e.stopPropagation();
          });
        });
      }
    });

    // Initialize step-through lazy-mount buttons
    const stepthroughBtns = document.querySelectorAll('[data-c2a-action="mount-stepthrough"]');
    stepthroughBtns.forEach((btn) => {
      if (btn.dataset.c2aInit) return;
      btn.dataset.c2aInit = "true";

      btn.setAttribute("aria-expanded", "false");

      btn.addEventListener("click", function (e) {
        e.preventDefault();
        e.stopPropagation();

        const container = btn.closest(".c2a-stepthrough");
        if (!container) return;

        const src = container.dataset.stepthroughSrc;
        const title = container.dataset.stepthroughTitle || "Interactive Step-Through";
        const stage = container.querySelector(".c2a-stepthrough__stage");
        if (!stage || !src) return;

        let iframe = stage.querySelector("iframe");
        const textLabel = btn.querySelector(".c2a-btn__text") || btn;
        const iconLabel = btn.querySelector(".c2a-btn__icon");

        if (!iframe) {
          // Lazy mount iframe ONLY when user clicks the toggle
          iframe = document.createElement("iframe");
          iframe.className = "c2a-stepthrough__iframe";
          iframe.src = src;
          iframe.title = title;
          iframe.setAttribute("loading", "lazy");
          iframe.setAttribute("allowfullscreen", "true");
          stage.appendChild(iframe);

          stage.hidden = false;
          btn.setAttribute("aria-expanded", "true");
          textLabel.textContent = "Close Interactive Step-Through";
          if (iconLabel) iconLabel.textContent = "✕";
        } else if (stage.hidden) {
          stage.hidden = false;
          btn.setAttribute("aria-expanded", "true");
          textLabel.textContent = "Close Interactive Step-Through";
          if (iconLabel) iconLabel.textContent = "✕";
        } else {
          stage.hidden = true;
          btn.setAttribute("aria-expanded", "false");
          textLabel.textContent = "Open Interactive Step-Through";
          if (iconLabel) iconLabel.textContent = "▶";
        }
      });
    });
  }

  /**
   * Global keyboard shortcut listener for Escape key
   * Collapses the active/focused open card and returns focus to summary
   */
  if (!window.__c2aEscapeBound) {
    window.__c2aEscapeBound = true;

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" || e.keyCode === 27) {
        const activeEl = document.activeElement;
        const activeCard = activeEl ? activeEl.closest("details.c2a-card[open]") : null;

        if (activeCard) {
          activeCard.open = false;
          const summary = activeCard.querySelector("summary");
          if (summary) {
            summary.focus();
          }
          e.preventDefault();
          return;
        }

        // If no active element inside card, close top open card
        const openCard = document.querySelector("details.c2a-card[open]");
        if (openCard) {
          openCard.open = false;
          const summary = openCard.querySelector("summary");
          if (summary) {
            summary.focus();
          }
          e.preventDefault();
        }
      }
    });
  }

  /**
   * Anchor link listener for auto-expanding cards targeted by hash (e.g. from Active Advisories table)
   */
  if (!window.__c2aHashBound) {
    window.__c2aHashBound = true;

    function expandTargetCard(targetId) {
      if (!targetId) return;
      const card = document.getElementById(targetId);
      if (card && card.tagName === "DETAILS" && card.classList.contains("c2a-card")) {
        card.open = true;
        const summary = card.querySelector(".c2a-card__summary") || card.querySelector("summary");
        if (summary) {
          summary.setAttribute("aria-expanded", "true");
        }
      }
    }

    document.addEventListener("click", function (e) {
      const link = e.target.closest("a[href^='#card-']");
      if (link) {
        const href = link.getAttribute("href");
        const targetId = href ? href.slice(1) : "";
        expandTargetCard(targetId);
      }
    });

    window.addEventListener("hashchange", function () {
      if (window.location.hash && window.location.hash.startsWith("#card-")) {
        expandTargetCard(window.location.hash.slice(1));
      }
    });

    if (window.location.hash && window.location.hash.startsWith("#card-")) {
      setTimeout(function () {
        expandTargetCard(window.location.hash.slice(1));
      }, 50);
    }
  }

  // ── MkDocs Material Navigation Hook ──────────────────────────────────────
  // document$ emits on initial load and every instant navigation transition
  if (typeof document$ !== "undefined") {
    document$.subscribe(initCards);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initCards);
  } else {
    initCards();
  }
})();
