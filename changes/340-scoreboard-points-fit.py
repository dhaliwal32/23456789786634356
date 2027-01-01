# changes/340-scoreboard-points-fit.py - laptop and portrait monitor: the NHL Scoreboard on Matchup shows each team's points and player counts in full (they were cut off, on the portrait monitor nothing was left of them); the season graph says Opponents instead of this week's opponent

NEW_CSS = r'''  /* change 340 (install.py): laptop NHL Scoreboard: points and player counts get a set width that fits, team names the rest; every row keeps one height, also on a power play and between periods */
  .gx-sd141 .gm { min-height: 79px; }
  .gx-sd141 .gm .tms { flex: 1 1 0; width: auto; min-width: 0; }
  .gx-sd141 .gm .st.w181 { line-height: 1.15; }
  .gx-sd141 .gm .st.w181:has(.gx-ppg182) { gap: 3px; }
  .gx-sd141 .gm .fp { flex: none; width: 122px; }
  /* smaller laptops and the portrait monitor: a narrower status column, "2nd INT" and its clock on two lines */
  @media (min-width: 1000px) and (max-width: 1299.98px) {
    .gx-sd141 .gm { padding-right: 6px; }
    .gx-sd141 .gm .tr { font-size: 15px; gap: 7px; }
    .gx-sd141 .gm .st { width: 82px; }
    .gx-sd141 .gm .st .gx-ppg182 { font-size: var(--fs-11); }
    .gx-sd141 .gm .fp { width: 114px; }
    .gx-sd141 .gm .st .d340 { display: block; height: 0; overflow: hidden; }
    .gx-mu141 > .sd { scrollbar-width: none; }
    .gx-mu141 > .sd::-webkit-scrollbar { display: none; }
  }
  @media (min-width: 1100px) and (max-width: 1299.98px) {
    .gx-mu141 { grid-template-columns: minmax(0, 1fr) 392px; }
  }
  @media (orientation: portrait) and (min-width: 1000px) and (max-width: 1099.98px) {
    .gx-mu141 { grid-template-columns: minmax(0, 1fr) 368px; }
    .gx-sd141 .gm .tr { font-size: var(--fs-14); gap: 6px; }
  }
</style>'''

HELP = r'''// change 340: "2nd INT - 14:23" can go on two lines where the NHL Scoreboard is narrow (install.py)
const gxSt340 = (x) => { const k = typeof x === "string" ? x.indexOf(" INT - ") : -1; return k < 0 ? x : <>{x.slice(0, k + 4)}<span className="d340"> - </span>{x.slice(k + 7)}</>; };
'''


def change(t):
    t = lit(t, "340: styles", "</style>", NEW_CSS, "change 340 (install.py)")
    t = lit(t, "340: helper", ROOT, HELP + ROOT, "const gxSt340")
    t = lit(t, "340: between periods", '" lv w181" : "")}><span>{status(g)}</span>', '" lv w181" : "")}><span>{gxSt340(status(g))}</span>', "gxSt340(status(g))")
    t = lit(t, "340: season graph names", "DN={(d) => L[d]} nmA={nmA} nmB={nmB} plain={plain}",
            'DN={(d) => L[d]} nmA={nmA} nmB="Opponents" plain={plain}', 'nmA={nmA} nmB="Opponents" plain={plain}')
    return t


edit(APP, change)
