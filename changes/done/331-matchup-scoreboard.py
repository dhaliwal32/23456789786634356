# changes/331-matchup-scoreboard.py - Matchup: broadcast scoreboard on top (team names, big scores, Live / Final / Day 3 of 7 in the middle, win chance, projected line in one panel); only live numbers are white, everything else the same grey (rows, totals, week totals)

NEW_CSS = r'''  /* change 331 (install.py): Matchup scoreboard */
  :root { --fs-display: 44px; }
  .gx-sb330w { display: flex; align-items: center; gap: 8px; }
  .gx-sb330 { flex: 1; min-width: 0; display: grid; grid-template-columns: minmax(0,1fr) auto minmax(0,1fr); column-gap: 12px; align-items: center; background: var(--card); border-radius: var(--r-lg); box-shadow: var(--sh-ring), var(--sh-1); padding: 14px 16px 0; }
  .gx-sb330 .tm { display: flex; align-items: center; gap: 8px; min-width: 0; font-size: var(--fs-13); font-weight: 600; color: var(--ink2); }
  .gx-sb330 .tm.r { justify-content: flex-end; }
  .gx-sb330 .tm.me { color: var(--ink); }
  .gx-sb330 .tm .nm { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .gx-sb330 .st { justify-self: center; display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; font-size: var(--fs-11); font-weight: 600; letter-spacing: .08em; text-transform: uppercase; color: var(--mute); }
  .gx-sb330.lv .st { color: var(--ink); }
  .gx-sb330 .st i { width: 6px; height: 6px; border-radius: var(--r-pill); background: var(--bad); animation: gxPulse331 1.6s ease-in-out infinite; }
  .gx-sb330 .sc { font-size: var(--fs-display); font-weight: 600; letter-spacing: -.03em; line-height: 1; color: var(--mute); padding: 12px 0 14px; white-space: nowrap; }
  .gx-sb330 .sc.r { text-align: right; }
  .gx-sb330.lv .sc { color: var(--ink); }
  .gx-sb330 .rg { justify-self: center; padding: 4px 0 8px; }
  .gx-sb330 .ft { grid-column: 1 / -1; border-top: 1px solid var(--line); padding: 10px 0 12px; text-align: center; font-size: var(--fs-12); color: var(--ink2); }
  @media (max-width: 640px) {
    .gx-sb330 { padding: 12px 12px 0; column-gap: 8px; }
    .gx-sb330 .sc { font-size: 36px; }
    .gx-sb330 .rg svg { width: 56px; height: 56px; }
    .gx-sb330w > .gx-arw { width: 24px; height: 24px; font-size: var(--fs-16); }
    .gx-sb330w { gap: 6px; }
  }
  @keyframes gxPulse331 { 0%, 100% { opacity: 1; } 50% { opacity: .35; } }
  @media (prefers-reduced-motion: reduce) { .gx-sb330 .st i { animation: none; } }
  .gx-wt114 b { color: var(--mute); }
  .gx-wt114.lv331 b { color: var(--ink); }
  .gx-h2h.gx-tt147 > div:nth-child(5) { color: var(--mute) !important; }
  .gx-h2h.gx-tt147.gx-on157 > div:nth-child(5) { color: var(--ink) !important; }
</style>'''

HEAD_START = '        <div key={"m105-" + sel} className={"gx-sl105 " + sl105a}'
HEAD_END = '      <div className="gx-dn108" data-gx="138top">'

NEW_HEAD = r'''        <div key={"m105-" + sel} className={"gx-sl105 gx-sb330w " + sl105a}>
          {all.length > 1 ? <button type="button" className="gx-arw" aria-label="Previous matchup" onClick={() => move(-1)}>{"\u2039"}</button> : null}
          <div className={"gx-sb330" + (wkLive135 && !over ? " lv" : "")}>
            <div className={"tm" + (a === s.me ? " me" : "")}><button type="button" className="gx-tp187" aria-label={"Open " + teamName(s, a)} onClick={(e) => { e.stopPropagation(); if (window.__NAV) window.__NAV.team(a); }}><GxFtPic114 id={a} size={22} /></button><span className="nm"><TL s={s} id={a} /></span></div>
            <div className="st">{over ? "Final" : wkLive135 ? <><i></i>Live</> : n ? "Day " + Math.min(n, done + 1) + " of " + n : ""}</div>
            <div className={"tm r" + (b === s.me ? " me" : "")}><span className="nm"><TL s={s} id={b} /></span><button type="button" className="gx-tp187" aria-label={"Open " + teamName(s, b)} onClick={(e) => { e.stopPropagation(); if (window.__NAV) window.__NAV.team(b); }}><GxFtPic114 id={b} size={22} /></button></div>
            <div className="sc gx-num"><GxAnimNum131 v={aA} /></div>
            <div className="rg"><GxRing v={sg316 < 0 ? 1 - winProb(A, B, aA, aB) : winProb(A, B, aA, aB)} plain={!mine} /></div>
            <div className="sc r gx-num" data-gx="138sc"><GxAnimNum131 v={aB} /></div>
            <div className="ft" data-gx="114w">{mine ? (margin * sg316 >= 0 ? "Projected to win by " : "Projected to lose by ") + f1(Math.abs(margin)) : teamName(s, margin >= 0 ? a : b) + " projected to win by " + f1(Math.abs(margin))}</div>
          </div>
          {all.length > 1 ? <button type="button" className="gx-arw" aria-label="Next matchup" onClick={() => move(1)}>{"\u203a"}</button> : null}
        </div>
        {all.length > 1 ? (
          <div style={{ display: "flex", justifyContent: "center", gap: 6, marginTop: 10 }}>
            {all.map((pr, i) => <button key={i} type="button" aria-label={"Matchup " + (i + 1)} onClick={() => setSel(i)} style={{ width: 6, height: 6, borderRadius: 99, background: i === Math.min(sel, all.length - 1) ? "var(--ink)" : "var(--line2)" }}></button>)}
          </div>
        ) : null}
      </div>
'''


def change(t):
    if "gx-sb330w" in t:
        print("  331: header already done")
    else:
        a = t.index(HEAD_START)
        b = t.index(HEAD_END)
        if t.count(HEAD_START) != 1 or t.count(HEAD_END) != 1 or not 0 < b - a < 6000:
            fail("331: Matchup header anchors moved")
        t = t[:a] + NEW_HEAD + t[b:]
    t = lit(t, "331: styles", "</style>", NEW_CSS, "change 331 (install.py)")
    # white only while live: rows and the totals row
    t = lit(t, "331: row numbers", 'className={(right ? "" : "text-right") + (p.st ? " gx-on157" : "")', 'className={(right ? "" : "text-right") + (p.st === "L" ? " gx-on157" : "")', '(p.st === "L" ? " gx-on157" : "")')
    t = lit(t, "331: totals row", '(state !== "projected" ? " gx-on157" : "")', '(state === "live" ? " gx-on157" : "")', '(state === "live" ? " gx-on157" : "")')
    t = lit(t, "331: week totals", '<div className="gx-wt114">{wkLive135 && !over ?', '<div className={"gx-wt114" + (wkLive135 && !over ? " lv331" : "")}>{wkLive135 && !over ?', '" lv331"')
    return t


edit(APP, change)
