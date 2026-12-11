# changes/333-even-lists.py - Players, League and rankings tidy: your own rows in Player rankings are one even band (no patchy cells), wide tables fade at the right edge on the phone so you can tell they slide, League playoff bars and this week's matchups in plain colours (no green / red), Playoff schedule row on one line each on the phone

NEW_CSS = r'''  /* change 333 (install.py): even lists */
  .gx-sc99.gx-rk106 > .gx-rk { padding-top: 0; padding-bottom: 0; }
  .gx-sc99.gx-rk106 > .gx-rk > * { padding-top: 8px; padding-bottom: 8px; }
  .gx-sc99.gx-rk106 > .gx-rk > .gx-face { padding-top: 0; padding-bottom: 0; }
  .gx-sc99.gx-rk106 > .gx-rk.me { background: var(--card3, var(--card)); }
  @media (max-width: 640px) {
    .gx-sc99 { -webkit-mask-image: linear-gradient(to right, #000 calc(100% - 24px), transparent); mask-image: linear-gradient(to right, #000 calc(100% - 24px), transparent); }
  }
  .gx-lk333 { display: flex; flex-direction: column; gap: 2px; min-width: 0; text-align: left; }
  .gx-lk333 > span { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  @media (min-width: 641px) { .gx-lk333 { flex-direction: row; align-items: baseline; gap: 8px; } }
</style>'''


def change(t):
    t = lit(t, "333: styles", "</style>", NEW_CSS, "change 333 (install.py)")
    t = lit(t, "333: playoff bars plain",
            'background: od >= 0.5 ? "var(--good)" : "var(--bad)" }}></span></span>{wpTxt(od)}',
            'background: od >= 0.5 ? "var(--ink2)" : "var(--line2)" /* 333: plain */ }}></span></span>{wpTxt(od)}', "/* 333: plain */")
    t = lit(t, "333: matchup % left",
            '<span className="n" style={{ color: la ? "var(--good)" : "var(--bad)" }}>{wpTxt(g.p)}</span>',
            '<span className="n" style={{ color: la ? "var(--ink)" : "var(--mute)" }}>{wpTxt(g.p)}</span>', 'color: la ? "var(--ink)" : "var(--mute)" }}>{wpTxt(g.p)}')
    t = lit(t, "333: matchup bar",
            'background: la ? "var(--good)" : "var(--bad)" }}></i><i style={{ display: "block", flex: 1, background: la ? "var(--bad)" : "var(--good)" }}></i></span>',
            'background: la ? "var(--ink2)" : "var(--line2)" }}></i><i style={{ display: "block", flex: 1, background: la ? "var(--line2)" : "var(--ink2)" }}></i></span>', 'background: la ? "var(--line2)" : "var(--ink2)"')
    t = lit(t, "333: matchup % right",
            '<span style={{ color: la ? "var(--bad)" : "var(--good)" }}>{wpTxt(1 - g.p)}</span>',
            '<span style={{ color: la ? "var(--mute)" : "var(--ink)" }}>{wpTxt(1 - g.p)}</span>', 'color: la ? "var(--mute)" : "var(--ink)" }}>{wpTxt(1 - g.p)}')
    t = lit(t, "333: playoff schedule row",
            '<span>Playoff schedule</span><span className="text-sm text-slate-500" style={{ marginLeft: 8 }}>who has the most games in the playoff weeks</span>',
            '<span className="gx-lk333"><span>Playoff schedule</span><span className="text-sm text-slate-500">who has the most games in the playoff weeks</span></span>', '<span className="gx-lk333">')
    return t


edit(APP, change)
