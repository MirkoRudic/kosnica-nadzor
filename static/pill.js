// VAJB pill.js 1.0 - the highlight of the chosen tab / mode slides to the new one (RULES_UI.md UI33, UI36).
// The app keeps setting .on on its buttons as before; the pill follows (MutationObserver). Leading edge moves first,
// trailing arrives. Edges animate left/right (not transform) so the radius stays round; it is one small element.
// Look: --pill (fill, default --border) and --pill-border (1 px edge, default none) on the host.
// Use: vpill(navEl)   - navEl holds the buttons; optional second argument: selector of the active one (default ".on")
(function () {
  const st = document.createElement("style");
  st.textContent = `.vpill-host{position:relative;isolation:isolate}
.vpill-host>.on{background:transparent!important;border-color:transparent!important;box-shadow:none!important}
.vpill{position:absolute;top:0;bottom:0;left:0;right:100%;z-index:-1;pointer-events:none;opacity:0;border-radius:6px;
background:var(--pill,var(--border));box-shadow:inset 0 0 0 1px var(--pill-border,transparent);transition:left var(--t,220ms) var(--ease-out,ease-out),right var(--t,220ms) var(--ease-out,ease-out),opacity var(--t-fast,150ms)}`;
  document.head.appendChild(st);

  window.vpill = function (host, sel = ".on") {
    host.classList.add("vpill-host");
    const p = document.createElement("span"); p.className = "vpill"; host.prepend(p);
    let last = null;
    const place = (anim) => {
      const b = host.querySelector(":scope > " + sel);
      if (!b || b.offsetWidth === 0) { p.style.opacity = "0"; last = null; return; }
      const L = b.offsetLeft, R = host.clientWidth - L - b.offsetWidth;
      if (!anim || last === null) {
        p.style.transition = "none"; p.style.left = L + "px"; p.style.right = R + "px"; void p.offsetWidth; p.style.transition = "";
      } else {
        const fwd = L > last;                         // to the right: right edge leads
        p.style.transitionDelay = fwd ? "60ms, 0ms, 0ms" : "0ms, 60ms, 0ms";
        p.style.left = L + "px"; p.style.right = R + "px";
      }
      p.style.top = b.offsetTop + "px"; p.style.bottom = host.clientHeight - b.offsetTop - b.offsetHeight + "px";   // hosts with padding
      p.style.borderRadius = getComputedStyle(b).borderRadius;
      p.style.opacity = "1"; last = L;
    };
    new MutationObserver(() => place(true)).observe(host, { subtree: true, attributes: true, attributeFilter: ["class"] });
    new ResizeObserver(() => place(false)).observe(host);
    place(false);
  };
})();
