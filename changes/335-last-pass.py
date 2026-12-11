# changes/335-last-pass.py - last tidy pass at phone size: player screen Stats table has even columns, Player rankings logos sit level with the names, Roster box Day side totals grey unless live, Simulate box in plain colours (no green tags or green / red numbers)

NEW_CSS = r'''  /* change 335 (install.py): last pass */
  .gx-pd-t.gx-st335 { table-layout: fixed; }
  .gx-pd-t.gx-st335 th:first-child { width: 28%; }
  .gx-sc99.gx-rk106 > .gx-rk > .gx-face { align-self: center; box-shadow: 0 0 0 10px var(--card); }
  .gx-sc99.gx-rk106 > .gx-rk.me > .gx-face { box-shadow: 0 0 0 10px var(--card3, var(--card)); }
  .gx-bx226 .tot b { color: var(--mute); }
  .gx-bx226:has(.sbd.lv332) .tot b { color: var(--ink); }
  .gx-sim107 .dc i, .gx-sim107 .dy.best::after { background: var(--ink); color: var(--bg); }
  .gx-sim107 [style*="var(--good)"] { color: var(--ink) !important; }
  .gx-sim107 [style*="var(--bad)"] { color: var(--mute) !important; }
</style>'''


def change(t):
    t = lit(t, "335: styles", "</style>", NEW_CSS, "change 335 (install.py)")
    t = lit(t, "335: even stats columns",
            '<table className="gx-pd-t"><thead><tr><th></th>{SH.map((h) => <th key={h}>{h}</th>)}</tr></thead>',
            '<table className="gx-pd-t gx-st335"><thead><tr><th></th>{SH.map((h) => <th key={h}>{h}</th>)}</tr></thead>',
            '<table className="gx-pd-t gx-st335">')
    return t


edit(APP, change)
