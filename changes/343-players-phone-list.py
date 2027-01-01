# changes/343-players-phone-list.py - phone: Players is a short list that fits the screen (rank, photo, name, team, games, points a game and the points he adds) with All / F / D / G buttons on top; a List / Table switch brings the full stats table back; the laptop table is unchanged

NEW_CSS = r'''  /* change 343 (install.py): phone Players: a short list that fits the width, positions on top, List / Table switch */
  .gx-pt343 { display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 2px 0 10px; }
  .gx-pt343 .ps343 { display: flex; flex: 1 1 auto; gap: 6px; min-width: 0; }
  .gx-pt343 .ps343 button { flex: 0 1 46px; min-width: 0; min-height: 40px; padding: 0; border-radius: var(--r-pill); font-size: var(--fs-13); font-weight: 600; color: var(--mute); box-shadow: var(--sh-ring); }
  .gx-pt343 .ps343 button.on { background: var(--ink); color: var(--on); box-shadow: none; }
  .gx-pt343 .gx-seg { flex: none; }
  .gx-pt343 .gx-seg button { min-height: 36px; padding: 4px 12px; }
  .gx-pl343 .r343 { display: grid; grid-template-columns: 22px auto minmax(0,1fr) 70px; column-gap: 10px; align-items: center; height: 60px; border-top: 1px solid var(--line); cursor: pointer; }
  .gx-pl343 .r343:active { background: var(--hover); }
  .gx-pl343 .k343 { font-size: var(--fs-11); color: var(--faint); text-align: right; font-variant-numeric: tabular-nums; }
  .gx-pl343 .m343 { min-width: 0; display: flex; flex-direction: column; gap: 2px; }
  .gx-pl343 .n343 { display: flex; align-items: baseline; gap: 6px; min-width: 0; }
  .gx-pl343 .n343 b { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: var(--fs-14); font-weight: 600; color: var(--ink); }
  .gx-pl343 .n343 i { flex: none; font-style: normal; font-size: var(--fs-12); color: var(--mute); }
  .gx-pl343 .n343 em { flex: none; font-style: normal; font-size: var(--fs-12); font-weight: 600; color: var(--bad); }
  .gx-pl343 .n343 .gx-wv218 { margin-left: 0; align-self: center; }
  .gx-pl343 .m343 small { font-size: var(--fs-12); color: var(--mute); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .gx-pl343 .v343 { display: flex; flex-direction: column; gap: 2px; text-align: right; }
  .gx-pl343 .v343 b { font-size: var(--fs-18); font-weight: 600; line-height: 1.1; color: var(--ink); font-variant-numeric: tabular-nums; white-space: nowrap; }
  .gx-pl343 .v343 small { font-size: var(--fs-10); color: var(--faint); white-space: nowrap; }
</style>'''

HELPERS = r'''// ---------- change 343: phone Players is a short list that fits the screen (install.py) ----------
// true at phone width; follows the screen when it is turned or resized
function gxUsePhone343() {
  const Q = "(max-width: 640px)";
  const [v, setV] = useState(() => { try { return window.matchMedia(Q).matches; } catch (e) { return false; } });
  useEffect(() => {
    let m = null;
    try { m = window.matchMedia(Q); } catch (e) { return undefined; }
    const h = () => setV(m.matches);
    if (m.addEventListener) m.addEventListener("change", h); else if (m.addListener) m.addListener(h);
    return () => { if (m.removeEventListener) m.removeEventListener("change", h); else if (m.removeListener) m.removeListener(h); };
  }, []);
  return v;
}
// the view saved on this device: "list" (the short list) or "table" (every stat, slides sideways)
function gxPkView343() { try { return (uiGet().gxPk217 || {}).vw343 === "table" ? "table" : "list"; } catch (e) { return "list"; } }
// top row on the phone: positions on the left, List / Table on the right
function GxPkTop343({ pos, onPos, view, onView }) {
  return (
    <div className="gx-pt343">
      <span className="ps343">{[["all", "All", "All positions"], ["F", "F", "Forwards"], ["D", "D", "Defence"], ["G", "G", "Goalies"]].map((x) => <button key={x[0]} type="button" className={pos === x[0] ? "on" : ""} aria-label={x[2]} onClick={() => onPos(x[0])}>{x[1]}</button>)}</span>
      <span className="gx-seg"><button type="button" className={view === "list" ? "on" : ""} onClick={() => onView("list")}>List</button><button type="button" className={view === "table" ? "on" : ""} onClick={() => onView("table")}>Table</button></span>
    </div>
  );
}
// the short list: one even row per free agent, best first. Tap a row for the player, like the table
function GxPkList343({ rows, M, K, none }) {
  if (!rows.length) return <div className="text-sm text-slate-500" style={{ padding: "10px 0" }}>{none}</div>;
  return (
    <div className="gx-pl343">
      {rows.map((r, i) => {
        const p = r.f, g = M.gamesIn(p);
        const st = p.status && p.status !== "ACTIVE" ? M_ST[p.status] || p.status.replace(/_/g, " ") : "";
        return (
          <div key={p.id} className="r343" role="button" data-gx="343" onClick={() => { if (window.__NAV) window.__NAV.player(p); }}>
            <span className="k343">{i + 1}</span>
            <GxFace p={p} size={26} />
            <span className="m343">
              <span className="n343"><b>{p.n}</b><i>{p.p}</i>{p.wv ? <i className="gx-wv218" title="On waivers" /> : null}{st ? <em>{st}</em> : null}</span>
              <small>{p.t + " \u00b7 " + g + (g === 1 ? " game" : " games") + " \u00b7 " + f1(gxPgAvg(p, K)) + " a game"}</small>
            </span>
            <span className="v343"><b>{gxSg341(r.gain)}</b><small>points added</small></span>
          </div>
        );
      })}
    </div>
  );
}
'''

OLD_WALL = 'if (srt79 !== "win" || base == null) return o; all.slice(0, 150).forEach((r) => { o[r.f.id] = gxWinC215(s, sP, r.f, r.d, ww196); }); return o; }, [M, srt79, base, wk196]);'
NEW_WALL = 'if (srt79 !== "win" || base == null || lst343) return o; all.slice(0, 150).forEach((r) => { o[r.f.id] = gxWinC215(s, sP, r.f, r.d, ww196); }); return o; }, [M, srt79, base, wk196, lst343]);'

OLD_WINS = '''    if (base == null) return o;
    rows.forEach((r) => { o[r.f.id] = gxWinC215(s, sP, r.f, r.d, ww196); });
    return o;
  }, [M, limit, base, srt79, wAll79, wk196]);'''
NEW_WINS = '''    if (base == null || lst343) return o; /* change 343: the short list shows no Win column */
    rows.forEach((r) => { o[r.f.id] = gxWinC215(s, sP, r.f, r.d, ww196); });
    return o;
  }, [M, limit, base, srt79, wAll79, wk196, lst343]);'''

OLD_TOP = '<div className="gx-pn"><b></b><b></b><b></b><b></b><div className="gx-sc99">\n        <div className={"gx-pk text-xs text-slate-500 " + gxPkMode106(pos)} style={{ borderTop: 0, paddingTop: 0 }}>'
NEW_TOP = ('<div className="gx-pn"><b></b><b></b><b></b><b></b>'
           '{ph343 ? <GxPkTop343 pos={pos} onPos={(v) => { setPos(v); setLimit(40); try { uiSet("gxPk217", Object.assign({}, uiGet().gxPk217 || {}, { pos: v })); } catch (e) {} }} '
           'view={vw343} onView={(v) => { setVw343(v); setLimit(40); try { uiSet("gxPk217", Object.assign({}, uiGet().gxPk217 || {}, { vw343: v })); } catch (e) {} }} /> : null}'
           '{lst343 ? <GxPkList343 rows={rows} M={M} K={K} none={q ? "No free agent matches that name." : (minGain > 0 ? "No pickup adds " + minGain + " or more points for this window." : "No free agent plays in this window.")} /> : <div className="gx-sc99">\n'
           '        <div className={"gx-pk text-xs text-slate-500 " + gxPkMode106(pos)} style={{ borderTop: 0, paddingTop: 0 }}>')

OLD_END = '        </div>{all.length > rows.length ? <GxMore122 onMore={() => setLimit((v) => (v < all.length ? v + 40 : v))} /> : null}'
NEW_END = '        </div>}{all.length > rows.length ? <GxMore122 onMore={() => setLimit((v) => (v < all.length ? v + 40 : v))} /> : null}'


def change(t):
    t = lit(t, "343: styles", "</style>", NEW_CSS, "change 343 (install.py)")
    t = lit(t, "343: helpers", ROOT, HELPERS + ROOT, "change 343: phone Players is a short list")
    t = lit(t, "343: phone and view", "function Pickups({ s, setS, wk, show289, onShow289 }) {",
            'function Pickups({ s, setS, wk, show289, onShow289 }) {\n  const ph343 = gxUsePhone343(), [vw343, setVw343] = useState(gxPkView343), lst343 = ph343 && vw343 === "list"; /* change 343: phone short list */',
            "const ph343 = gxUsePhone343()")
    t = lit(t, "343: no win sums for the short list (sort)", OLD_WALL, NEW_WALL, "base == null || lst343) return o; all.slice(0, 150)")
    t = lit(t, "343: short list is always best first", "const rows = (key79 ? [...all].sort((a, b) => key79(b) - key79(a) || b.gain - a.gain) : all).slice(0, limit);",
            "const rows = (key79 && !lst343 ? [...all].sort((a, b) => key79(b) - key79(a) || b.gain - a.gain) : all).slice(0, limit);", "key79 && !lst343 ?")
    t = lit(t, "343: no win sums for the short list (rows)", OLD_WINS, NEW_WINS, "the short list shows no Win column")
    t = lit(t, "343: no last-five read for the short list", 'const ids = (srt79 === "l5" ? all.slice(0, 150) : rows).map((r) => String(r.f.id).slice(1)).join(",");',
            'const ids = lst343 ? "" : (srt79 === "l5" ? all.slice(0, 150) : rows).map((r) => String(r.f.id).slice(1)).join(",");', 'const ids = lst343 ? "" :')
    t = lit(t, "343: list or table (start)", OLD_TOP, NEW_TOP, "{lst343 ? <GxPkList343 rows={rows}")
    t = lit(t, "343: list or table (end)", OLD_END, NEW_END, "</div>}{all.length > rows.length ? <GxMore122")
    return t


edit(APP, change)
