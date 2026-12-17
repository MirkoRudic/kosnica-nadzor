// VAJB hold.js 1.0 - irreversible action by holding the button ~1 s instead of a confirm dialog (RULES_UI.md UI33).
// The button fills while held; release early = it empties and nothing happens. Mouse, touch, Enter and Space.
// Use: vhold(button, () => doIt())   (optional third argument: ms, default 1000)
// Fill colour: --hold-fill on the button (default --danger; use #fff on a red button).
(function () {
  const st = document.createElement("style");
  st.textContent = `.vhold{position:relative;overflow:hidden;isolation:isolate;touch-action:none}
.vhold::before{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:var(--hold-fill,var(--danger,#e5484d));opacity:.2;
transform:scaleX(0);transform-origin:left;transition:transform var(--t,220ms) var(--ease-out,ease-out)}
.vhold.holding::before{transform:scaleX(1);transition:transform var(--hold,1000ms) linear}`;
  document.head.appendChild(st);

  window.vhold = function (el, done, ms = 1000) {
    el.classList.add("vhold"); el.style.setProperty("--hold", ms + "ms");
    let t = 0;
    const stop = () => { clearTimeout(t); t = 0; el.classList.remove("holding"); };
    const start = () => {
      if (t || el.disabled) return;
      el.classList.add("holding");
      t = setTimeout(() => { stop(); done(); }, ms);
    };
    el.addEventListener("pointerdown", (e) => { if (e.button) return; el.setPointerCapture?.(e.pointerId); start(); });
    for (const ev of ["pointerup", "pointercancel", "lostpointercapture"]) el.addEventListener(ev, stop);
    el.addEventListener("keydown", (e) => { if ((e.key === "Enter" || e.key === " ") && !e.repeat) { e.preventDefault(); start(); } });
    el.addEventListener("keyup", (e) => { if (e.key === "Enter" || e.key === " ") stop(); });
    el.addEventListener("blur", stop);
    return el;
  };
})();
