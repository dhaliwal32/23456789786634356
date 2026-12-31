# changes/337-phone-page-stays-put.py - phone: the page now scrolls inside the app, so the top menu and the NHL Scores bar can never drift up the screen; Back returns to the same spot

NEW_CSS = r'''  /* change 337 (install.py): on the phone only the middle of the app scrolls; the page itself never moves */
  @media (max-width: 640px) {
    html, body { height: 100%; overflow: hidden; overscroll-behavior: none; }
    body { padding-bottom: 0 !important; }
    #root { height: 100%; }
    #root > .gx-ap337 { height: 100%; min-height: 0; display: flex; flex-direction: column; }
    #root > .gx-ap337 > .sticky { flex: none; }
    #root > .gx-ap337 > .gx-scr337 { flex: 1 1 auto; min-height: 0; overflow-x: hidden; overflow-y: auto; overscroll-behavior-y: contain; }
    #root > .gx-ap337 > .gx-scr337.lk337 { overflow-y: hidden; }
  }
</style>'''

HELPERS = r'''// ---------- change 337: the phone page scrolls inside the app (install.py) ----------
// phone: the part that scrolls is .gx-scr337. laptop: the page itself scrolls, as before (gxScr337 gives null there)
function gxPhone337() { try { return window.matchMedia("(max-width: 640px)").matches; } catch (e) { return false; } }
function gxScr337() { return gxPhone337() ? document.querySelector(".gx-scr337") : null; }
function gxY337() { const el = gxScr337(); return el ? el.scrollTop : window.scrollY || 0; }
function gxTo337(y, smooth) {
  const el = gxScr337() || window;
  if (smooth) { try { el.scrollTo({ top: y, behavior: "smooth" }); return; } catch (e) {} }
  el.scrollTo(0, y);
}
// is a text box in use (so the keyboard is open)?
function gxTyping337() {
  const a = document.activeElement;
  if (!a) return false;
  if (a.tagName === "INPUT") return !/^(checkbox|radio|button|submit|reset|range|color|file|image)$/i.test(a.type || "");
  return a.tagName === "TEXTAREA" || !!a.isContentEditable;
}
// put the keyboard away before a page change: the iPhone can leave the screen pushed up when the box disappears under it
function gxBlur337() { try { if (gxPhone337() && gxTyping337()) document.activeElement.blur(); } catch (e) {} }
(function () {
  if (window.__GX337) return;
  window.__GX337 = 1;
  // the iPhone pushes the whole screen up for the keyboard and sometimes leaves it there; put it back once nothing is being typed
  const home = (always) => {
    if (!gxPhone337() || gxTyping337()) return;
    const v = window.visualViewport;
    if (v && v.scale > 1.01) return; // zoomed in on purpose
    if (always || window.scrollY || document.body.scrollTop || (v && (v.offsetTop > 1 || v.pageTop > 1))) { window.scrollTo(0, 0); if (document.body.scrollTop) document.body.scrollTop = 0; }
  };
  const soon = () => [30, 150, 400, 800].forEach((ms) => setTimeout(() => home(true), ms));
  document.addEventListener("focusout", soon);
  document.addEventListener("visibilitychange", () => { if (!document.hidden) soon(); });
  window.addEventListener("pageshow", soon);
  window.addEventListener("orientationchange", soon);
  window.addEventListener("pagehide", () => { try { window.history.scrollRestoration = "auto"; } catch (e) {} }); // a refresh still keeps your place
  document.addEventListener("touchend", () => setTimeout(() => home(false), 60), { passive: true });
  if (window.visualViewport) window.visualViewport.addEventListener("resize", () => setTimeout(() => home(false), 60));
  soon();
})();
'''


def change(t):
    t = lit(t, "337: styles", "</style>", NEW_CSS, "change 337 (install.py)")
    t = lit(t, "337: helpers", ROOT, HELPERS + ROOT, "change 337: the phone page scrolls inside the app")

    # the frame: menu on top, then the part that scrolls
    t = lit(t, "337: frame", '<div className="min-h-screen bg-slate-100 text-slate-900">', '<div className="min-h-screen bg-slate-100 text-slate-900 gx-ap337">', "text-slate-900 gx-ap337")
    t = lit(t, "337: scroller opens", "      {ageH !== null && ageH > 12 && (\n        <div className=\"bg-red-600", "      <div className=\"gx-scr337\">{/* change 337 */}\n      {ageH !== null && ageH > 12 && (\n        <div className=\"bg-red-600", '<div className="gx-scr337">')
    t = lit(t, "337: scroller closes", "      {player ? <GxPdSafe key={player.id}", "      </div>{/* change 337: end of the part that scrolls */}\n      {player ? <GxPdSafe key={player.id}", "change 337: end of the part that scrolls")

    # everything that reads or moves the page's place
    t = lit(t, "337: same tab goes to the top", 'setPlayer(null); try { window.scrollTo({ top: 0, behavior: "smooth" }); } catch (e) { window.scrollTo(0, 0); } return; }\n    window.__GX213Y[from213] = window.scrollY;', "setPlayer(null); gxTo337(0, true); return; }\n    gxBlur337(); window.__GX213Y[from213] = gxY337(); /* change 337 */", "gxBlur337(); window.__GX213Y[from213] = gxY337();")
    t = lit(t, "337: place on a tab", "const y = window.__GX213GO === key213 ? window.__GX213Y[key213] || 0 : 0;\n    window.__GX213GO = null;\n    window.scrollTo(0, y);", "const y = window.__GX213GO === key213 || window.__GXBK337 ? window.__GX213Y[key213] || 0 : 0;\n    window.__GX213GO = null; window.__GXBK337 = false;\n    gxTo337(y); /* change 337 */", "|| window.__GXBK337 ? window.__GX213Y[key213]")
    t = lit(t, "337: open a team", 'setPrevTab(tab === "teams" ? null : tab); setTeamView(id); setTab("teams"); window.scrollTo(0, 0);', 'gxBlur337(); setPrevTab(tab === "teams" ? null : tab); setTeamView(id); setTab("teams"); gxTo337(0);', 'setTab("teams"); gxTo337(0);')
    t = lit(t, "337: back from a team", "setTeamView(null); if (prevTab) setTab(prevTab); window.scrollTo(0, 0); };", "setTeamView(null); if (prevTab) setTab(prevTab); gxTo337(0); };", "if (prevTab) setTab(prevTab); gxTo337(0); };")
    t = lit(t, "337: Simulate remembers the place", "h: window.location.hash, y: window.scrollY || 0 };", "h: window.location.hash, y: gxY337() };", "h: window.location.hash, y: gxY337() };")
    t = lit(t, "337: Simulate returns to the place", "window.history.back(); setTimeout(() => window.scrollTo(0, b.y), 450); }", "window.history.back(); setTimeout(() => gxTo337(b.y), 450); }", "setTimeout(() => gxTo337(b.y), 450)")

    t = lit(t, "337: apply a trade goes to the top", "setDropSel([]); window.scrollTo(0, 0); }}>Apply here</button>", "setDropSel([]); gxTo337(0); }}>Apply here</button>", "setDropSel([]); gxTo337(0); }}>Apply here")

    # Back and Forward: return to the same spot on that page (it went to the top)
    t = lit(t, "337: Back keeps the place", '    apply();\n    window.addEventListener("popstate", apply);\n    return () => window.removeEventListener("popstate", apply);', '    apply();\n    const back337 = () => { window.__GXBK337 = true; setTimeout(() => { window.__GXBK337 = false; }, 1500); apply(); }; /* change 337 */\n    window.addEventListener("popstate", back337);\n    return () => window.removeEventListener("popstate", back337);', "const back337 = () =>")
    # laptop: the browser went to the top itself right after Back; the app knows the right place
    t = lit(t, "337: Back on the laptop", 'if (!window.location.hash) window.history.replaceState(null, "", h); else window.history.pushState(null, "", h); } catch (e) {}', 'if (!window.location.hash) window.history.replaceState(null, "", h); else { window.history.scrollRestoration = "manual"; window.history.pushState(null, "", h); } } catch (e) {} /* change 337 */', 'window.history.scrollRestoration = "manual"; window.history.pushState')

    # the page behind a pop-up: phones only stop the scrolling part (149 took the whole page out and put it back each time)
    t = lit(t, "337: lock", 'if (on) { y = window.scrollY || 0; b.style.position = "fixed"; b.style.top = -y + "px"; b.style.left = "0"; b.style.right = "0"; b.style.width = "100%"; b.style.overflow = "hidden"; }\n    else { b.style.position = "";', 'const sc337 = on ? gxScr337() : null;\n    if (sc337) { y = sc337.scrollTop; sc337.classList.add("lk337"); return; } /* change 337 */\n    const lk337 = on ? null : document.querySelector(".gx-scr337.lk337");\n    if (lk337) { lk337.classList.remove("lk337"); if (Math.abs(lk337.scrollTop - y) > 1) lk337.scrollTop = y; return; }\n    if (on) { y = window.scrollY || 0; b.style.position = "fixed"; b.style.top = -y + "px"; b.style.left = "0"; b.style.right = "0"; b.style.width = "100%"; b.style.overflow = "hidden"; }\n    else { b.style.position = "";', 'sc337.classList.add("lk337")')

    # long lists load more before the end is reached
    t = lit(t, "337: long lists", '{ rootMargin: "800px 0px" });', '{ root: gxScr337(), rootMargin: "800px 0px" }); /* change 337 */', "root: gxScr337(), rootMargin")
    return t


edit(APP, change)
