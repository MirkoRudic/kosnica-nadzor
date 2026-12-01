// VAJB settingsnav.js 1.1 - Podešavanja u dve kolone: levo oblasti, desno opcije izabrane oblasti (RULES.md UI12).
// Referenca izgleda: Košnica 3D (01.12.2026). Nosi svoj CSS (R14): radi sa bilo kojom paletom app
// (base.css: --border/--text/--muted/--accent; Košnica Print: --ivica/--tekst/--prigusen/--naglasak).
//
//   vsn.layout(body)            // body = telo Podešavanja; poziva se pri svakom otvaranju (osvežava sakrivene oblasti)
//   vsn.show(body, "Dnevnik")   // otvori oblast po nazivu
//
// Oblasti: deca sa data-sn="Naziv" (preporučeno), ili, ako ih nema, svaki <h4> počinje oblast do sledećeg <h4>.
// Postojeći elementi se samo premeste (id-jevi i događaji ostaju). Sakrivena oblast (hidden) nema dugme levo.
// Telo ima stalnu visinu, pa se prozor ne pomera pri promeni oblasti. Ispod 640 px oblasti su kartice gore.
(function () {
  const CSS = `
.vsn.vsn { display: grid; grid-template-columns: 200px 1fr; height: min(560px, calc(100dvh - 160px)); min-height: 0;
  padding: 0; gap: 0; overflow: hidden; flex: 0 1 auto; }  /* flex: the app's flex:1 would ignore the fixed height */  /* double class: wins over the app's own rules for the body */
.vsn-nav { border-right: 1px solid var(--border, var(--ivica, #8884)); padding: 12px; display: flex; flex-direction: column; gap: 4px; overflow-y: auto; }
.vsn-nav button { font: inherit; border: 0; border-radius: 8px; padding: 8px 12px; background: transparent; color: var(--muted, var(--prigusen, #888));
  text-align: left; cursor: pointer; line-height: 1.3; }
.vsn-nav button:hover { color: var(--text, var(--tekst, inherit)); }
.vsn-nav button.on { background: var(--bg, var(--papir, #0002)); color: var(--text, var(--tekst, inherit)); }
.vsn-pane { padding: 16px; overflow-y: auto; overflow-x: hidden; min-height: 0; min-width: 0; }
.vsn-pane > * { min-width: 0; }
.vsn-pane > .vsn-sec { display: flex; flex-direction: column; gap: 12px; }
.vsn-sec[data-vsn-off] { display: none !important; }
.vsn-sec > h4:first-child, .vsn-sec > [data-vsn-title] { display: none; }
@media (max-width: 640px) {
  .vsn.vsn { grid-template-columns: 1fr; grid-template-rows: auto 1fr; height: min(620px, calc(100dvh - 120px)); }
  .vsn-nav { flex-direction: row; border-right: 0; border-bottom: 1px solid var(--border, var(--ivica, #8884)); overflow-x: auto; }
  .vsn-nav button { white-space: nowrap; }
}`;
  if (!document.getElementById("vsn-css")) {
    const st = document.createElement("style"); st.id = "vsn-css"; st.textContent = CSS; document.head.prepend(st);
  }
  const state = new WeakMap();

  function build(body) {
    let secs = [...body.children].filter((e) => e.dataset && e.dataset.sn);
    if (!secs.length) {  // split by <h4>
      secs = [];
      let cur = null;
      for (const el of [...body.children]) {
        if (el.tagName === "H4") {
          cur = document.createElement("div");
          cur.dataset.sn = el.textContent.trim();
          body.insertBefore(cur, el);
          secs.push(cur);
        }
        if (cur) cur.append(el);
      }
    }
    const nav = document.createElement("nav"); nav.className = "vsn-nav";
    const pane = document.createElement("div"); pane.className = "vsn-pane";
    for (const s of secs) {
      s.classList.add("vsn-sec");
      const b = document.createElement("button"); b.type = "button"; b.textContent = s.dataset.sn;
      b.onclick = () => show(body, s.dataset.sn);
      nav.append(b); pane.append(s);
    }
    body.classList.add("vsn"); body.textContent = ""; body.append(nav, pane);
    const st = { nav, pane, secs, cur: secs[0] && secs[0].dataset.sn };
    state.set(body, st);
    return st;
  }

  function layout(body) {
    const st = state.get(body) || build(body);
    st.secs.forEach((s, i) => {  // a section (or its <h4>) that is hidden has no button
      const h = s.firstElementChild;
      st.nav.children[i].hidden = !!(s.hidden || (h && h.tagName === "H4" && h.hidden));
    });
    const vis = st.secs.filter((s, i) => !st.nav.children[i].hidden);
    if (!vis.some((s) => s.dataset.sn === st.cur)) st.cur = vis[0] && vis[0].dataset.sn;
    show(body, st.cur);
  }

  function show(body, name) {
    const st = state.get(body); if (!st) return;
    st.cur = name;
    st.secs.forEach((s, i) => {
      const on = s.dataset.sn === name;
      if (on) s.removeAttribute("data-vsn-off"); else s.setAttribute("data-vsn-off", "");
      st.nav.children[i].classList.toggle("on", on);
    });
    st.pane.scrollTop = 0;
  }

  window.vsn = { layout, show };
})();
