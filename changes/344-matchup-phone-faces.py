# changes/344-matchup-phone-faces.py - phone: every player on Matchup gets his photo with the team badge, at the outer edge of his side; the game line keeps the full width of the side and the stat line runs on under the score, so nothing is cut; every row is one height. The week view gets the same rows. The laptop looks the same

# the same rules for the day rows (.gx-dr106) and the week rows (.gx-ws209); R stands for one player row
ROWS = (".gx-dr106 > .gx-h2h:not(.gx-tt147)", ".gx-ws209 > .gx-h2h:not(.gx-tt147)")
RULES = [
    ("R", "align-items: center;"),
    ("R > .gx-pc", "display: grid; grid-template-columns: 30px minmax(0,1fr); column-gap: 4px; row-gap: 0; align-items: center; align-content: center; min-height: 48px;"),
    ("R > .gx-pc:last-child", "grid-template-columns: minmax(0,1fr) 30px;"),
    ("R > .gx-pc > div", "display: contents;"),
    ("R > .gx-pc > .gx-fw", "display: block !important; position: relative; grid-row: 1; grid-column: 1; width: 30px; height: 30px; line-height: 0;"),
    ("R > .gx-pc:last-child > .gx-fw", "grid-column: 2;"),
    ("R .gx-face", "width: 30px !important; height: 30px !important;"),
    ("R .gx-face > .bd", "display: flex; width: 15px !important; height: 15px !important; right: -3px; bottom: 0;"),
    ("R > .gx-pc:first-child .gx-face > .bd", "right: auto; left: -3px;"),
    ("R .gx-face > .bd img", "width: 11px !important; height: 11px !important;"),
    ("R .gx-fw > .gd291", "display: block; position: absolute; top: -3px; right: -3px; margin: 0; box-shadow: 0 0 0 2px var(--card);"),
    ("R > .gx-pc:last-child .gx-fw > .gd291", "right: auto; left: -3px;"),
    ("R .gx-nm > .gd291", "display: none;"),
    ("R .gx-tl98", "display: none;"),
    ("R > .gx-pc > div > .gx-nm", "grid-row: 1; grid-column: 2; display: flex; align-items: center; min-width: 0; line-height: 20px;"),
    ("R > .gx-pc:last-child > div > .gx-nm", "grid-column: 1; justify-content: flex-end;"),
    ("R > .gx-pc > div > .gx-nm > button", "display: block; flex: 0 1 auto; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;"),
    ("R > .gx-pc > div > .gx-nm > span", "flex: none;"),
    ("R > .gx-pc > div > .text-xs", "grid-row: 2; grid-column: 1 / -1; min-width: 0; height: 16px; line-height: 16px; margin-top: 2px;"),
    ("R > .gx-pc > div > .gx-sl98", "grid-row: 3; grid-column: 1 / -1; justify-self: start; width: calc(100% + 40px); margin-top: 2px; text-wrap: balance;"),
    ("R > .gx-pc:last-child > div > .gx-sl98", "justify-self: end;"),
    ("R > :nth-child(2)", "min-height: 48px; line-height: 30px;"),
    ("R > :nth-child(3)", "min-height: 48px; line-height: 30px;"),
    ("R > :nth-child(4)", "min-height: 48px; line-height: 30px;"),
    ("R > .text-sm", "min-height: 48px; line-height: 30px;"),
    ("R > :nth-child(2) > div", "line-height: 16px; margin-top: 2px;"),
    ("R > :nth-child(4) > div", "line-height: 16px; margin-top: 2px;"),
    ("R:has(.gx-sl98)", "align-items: start;"),
    ("R:has(.gx-sl98) > .gx-pc", "align-content: start;"),
]
PHONE = "".join("    " + ", ".join(r + sel[1:] for r in ROWS) + " { " + body + " }\n" for sel, body in RULES)

NEW_CSS = ('''  /* change 344 (install.py): phone Matchup rows: photo with team badge at the outer edge, name beside it, the game line below at the full width of the side, the stat line under the score too; every row one height. Day rows and week rows share the rules. Phones under 360 px wide keep the old rows (no room for the photo) */
  .gx-fw > .gd291, .gx-dp344 { display: none; }
  @media (min-width: 360px) and (max-width: 640px) {
''' + PHONE + '''    /* rows are tall once a game has started (a stat line somewhere in the list), compact before */
    .gx-dr106:has(> .gx-h2h .gx-sl98) > .gx-h2h:not(.gx-tt147) > .gx-pc { min-height: 78px; }
    .gx-ws209 > .gx-h2h:not(.gx-tt147) > .gx-pc { min-height: 48px !important; }
    /* week rows: "dropped" sits on the line under the name */
    .gx-ws209 > .gx-h2h .gx-nm > .gx-dr209 { display: none; }
    .gx-ws209 > .gx-h2h .gx-sub209 > .gx-dp344 { display: inline; }
  }
</style>''')

HELP = r'''// change 344: each stat of a phone stat line stays together ("2 SOG" never splits over two lines) (install.py)
const gxNb344 = (t) => String(t || "").split(", ").map((x) => x.replace(/ /g, "\u00a0")).join(", ");
'''

OLD_FACE = 'onClick={() => setBx118(bx118 === p.id + "|" + p.dt ? "" : p.id + "|" + p.dt)}><span className="gx-fw" style={{ display: "inline-flex" }}><GxFace p={p} size={30} /></span>'
NEW_FACE = 'onClick={() => setBx118(bx118 === p.id + "|" + p.dt ? "" : p.id + "|" + p.dt)}><span className="gx-fw" style={{ display: "inline-flex" }}><GxFace p={p} size={30} />{st ? <i className={"gd291 " + gxGd291(st)} title={st} data-gx="344d"></i> : null}</span>'


def change(t):
    t = lit(t, "344: styles", "</style>", NEW_CSS, "change 344 (install.py)")
    t = lit(t, "344: helper", ROOT, HELP + ROOT, "const gxNb344")
    t = lit(t, "344: goalie dot on the photo", OLD_FACE, NEW_FACE, 'data-gx="344d"')
    t = lit(t, "344: week view, dropped under the name", '<div className="text-xs text-slate-500 gx-sub209">{sub}</div>',
            '<div className="text-xs text-slate-500 gx-sub209">{sub}{gone ? <span className="gx-dr209 gx-dp344">dropped</span> : null}</div>', "gx-dr209 gx-dp344")
    t = lit(t, "344: stats stay together", '{p.st && line ? <div className="gx-sl98">{line}</div> : null}',
            '{p.st && line ? <div className="gx-sl98">{gxNb344(line)}</div> : null}', "{gxNb344(line)}")
    return t


edit(APP, change)
