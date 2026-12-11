# changes/334-loading-motion.py - smooth loading and pop-ups: a placeholder of the app (top bar, scoreboard, rows) shows the moment the page starts loading instead of a black screen, and disappears as soon as the app is ready; a matched backup font so text does not nudge when Inter arrives; Simulate is a sheet on the phone (dark strip on top to tap closed) and closing it takes you back to the page and spot you opened it from

NEW_CSS = r'''  /* change 334 (install.py): loading placeholder, backup font, Simulate sheet */
  @font-face { font-family: "Inter Fallback"; src: local("Arial"), local("Helvetica"); size-adjust: 107.06%; ascent-override: 90.49%; descent-override: 22.56%; line-gap-override: 0%; }
  body { font-family: Inter, "Inter Fallback", ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif; }
  #gx-shell334 { max-width: 72rem; margin: 0 auto; padding: 0 12px; }
  body:has(#root > *) #gx-shell334, body:has(#gx-lock156) #gx-shell334 { display: none; }
  #gx-shell334 .tb { height: 56px; display: flex; align-items: center; gap: 16px; border-bottom: 1px solid var(--line); margin: 0 -12px 16px; padding: 0 16px; }
  #gx-shell334 .tb i:first-child { width: 28px; height: 28px; border-radius: var(--r-pill); }
  #gx-shell334 .tb i { height: 12px; width: 56px; }
  #gx-shell334 .tb i:last-child { margin-left: auto; width: 22px; height: 22px; border-radius: var(--r-pill); }
  #gx-shell334 .pn { background: var(--card); border-radius: var(--r-lg); box-shadow: var(--sh-ring); padding: 16px; margin-bottom: 12px; }
  #gx-shell334 .sc { display: grid; grid-template-columns: 1fr 64px 1fr; gap: 12px; align-items: center; }
  #gx-shell334 .sc i { height: 40px; }
  #gx-shell334 .sc i:nth-child(2) { height: 64px; border-radius: var(--r-pill); }
  #gx-shell334 .rw { display: grid; grid-template-columns: 30px 1fr 48px; gap: 12px; align-items: center; height: 56px; border-top: 1px solid var(--line); }
  #gx-shell334 .rw:first-child { border-top: 0; }
  #gx-shell334 .rw i:first-child { width: 30px; height: 30px; border-radius: var(--r-pill); }
  #gx-shell334 .rw i { height: 12px; }
  #gx-shell334 i { display: block; border-radius: var(--r-xs); background: linear-gradient(90deg, var(--card3, #1b1c20) 0%, var(--line2, #34363b) 50%, var(--card3, #1b1c20) 100%); background-size: 200% 100%; animation: gxSh334 1.4s ease-in-out infinite; }
  @keyframes gxSh334 { 0% { background-position: 100% 0; } 100% { background-position: -100% 0; } }
  @media (prefers-reduced-motion: reduce) { #gx-shell334 i { animation: none; } }
  @media (max-width: 640px) {
    .gx-so107 { background: rgba(0,0,0,.6); }
    .gx-sim107 { margin: 48px 0 0; border-radius: var(--r-lg) var(--r-lg) 0 0; min-height: calc(100% - 48px); }
    .gx-so107 > .gx-sim107.gx-pk113 { height: calc(100% - 48px); min-height: calc(100% - 48px); }
  }
</style>'''

SHELL = '''<body>
<div id="gx-shell334" aria-hidden="true"><div class="tb"><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="pn"><div class="sc"><i></i><i></i><i></i></div></div><div class="pn"><div class="rw"><i></i><i></i><i></i></div><div class="rw"><i></i><i></i><i></i></div><div class="rw"><i></i><i></i><i></i></div><div class="rw"><i></i><i></i><i></i></div><div class="rw"><i></i><i></i><i></i></div><div class="rw"><i></i><i></i><i></i></div></div></div>
'''


def change(t):
    t = lit(t, "334: styles", "</style>", NEW_CSS, "change 334 (install.py)")
    t = lit(t, "334: placeholder", "<body>\n", SHELL, '<div id="gx-shell334"')
    # remember where Simulate was opened from, so closing it goes back there
    t = lit(t, "334: remember origin",
            'sim: (p) => { if (p.ft !== "fa" && p.ft !== s.me) { window.__QA.trade(p); return; } window.__PICK_SIM',
            'sim: (p) => { if (p.ft !== "fa" && p.ft !== s.me) { window.__QA.trade(p); return; } window.__SIMBACK334 = { h: window.location.hash, y: window.scrollY || 0 }; window.__PICK_SIM',
            "window.__SIMBACK334 = { h: window.location.hash")
    t = lit(t, "334: go back on close",
            'const close = () => { if (out) return; setOut(true); setTimeout(onClose, 170); };',
            'const close = () => { if (out) return; setOut(true); setTimeout(() => { onClose(); const b = window.__SIMBACK334; window.__SIMBACK334 = null; if (b && b.h && window.location.hash !== b.h) { window.history.back(); setTimeout(() => window.scrollTo(0, b.y), 450); } }, 170); }; /* 334 */',
            "const b = window.__SIMBACK334;")
    return t


edit(APP, change)
