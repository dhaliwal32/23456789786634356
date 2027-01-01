# changes/341-week-plan.py - Plan to win lists every move you have left this week, each on its best day; a pickup made before puck drop now counts tonight's game in the win chance (it was left out); goalies no longer count 30% too much in Pickups; once no pickup can play this week any more, pickups are for next week

NEW_CSS = r'''  /* change 341 (install.py): Plan to win: the other moves of the week under the best pickup, opened and closed with a slide */
  .gx-pl332 li.mv341 { display: grid; grid-template-columns: minmax(0,1fr); grid-template-rows: 1fr; padding: 0; border-top: 0; transition: grid-template-rows .4s cubic-bezier(.2,.8,.2,1), opacity .4s ease; }
  .gx-pl332 li.mv341.off { grid-template-rows: 0fr; opacity: 0; }
  .gx-pl332 .mv341 > .in { min-height: 0; overflow: hidden; }
  .gx-pl332 li .bp257 { min-height: 126px; }
  .gx-pl332 li.nd .bp257 > .ft { min-height: 32px; }
  .gx-pl332 .mv341 .rw { display: grid; grid-template-columns: 24px minmax(0,1fr) auto; column-gap: 12px; align-items: start; padding: 12px 0; border-top: 1px solid var(--line); }
  .gx-pl332 .mv341 .bd { width: 100%; }
  .gx-pl332 .mv341 .bd > small { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .gx-pl332 .mv341 button.bd, .gx-pl332 .mv341 em { animation: gx291-in .4s cubic-bezier(.2,.8,.2,1) both; }
  .gx-pl332 .mv341 em { text-align: right; }
  .gx-pl332 .mv341 em small { display: block; font-size: var(--fs-12); line-height: 1.45; font-weight: 400; margin-top: 1px; }
  .gx-pl332 .mv341 .bd i { display: inline-block; height: 10px; border-radius: var(--r-sm); background: var(--card3); animation: gx291-pulse 1.2s ease-in-out infinite; }
  @media (prefers-reduced-motion: reduce) { .gx-pl332 li.mv341, .gx-pl332 .mv341 * { transition: none !important; animation: none !important; } }
</style>'''

HELP = r'''// ---------- change 341: every move left this week, on its best day (install.py) ----------
const gxSg341 = (v) => (v >= 0 ? "+" : "\u2212") + f1(Math.abs(v));
const gxDn341 = (dt) => (dt === todayISO() ? "Today" : dayLabel(dt).split(",")[0]);
// who could go for this pickup, best first, with the points and the win chance each way. m = computeMoves of that week
function gxDrops341(m, q, b, f) {
  const base = m.total(m.myR);
  return m.myR.filter((d) => !d.ir && !m.protectedIds.has(d.id) && m.keepsMins(d, f))
    .map((d) => { const R = afterMove(q, f, d); return { d, R, gain: m.total(R) - base }; })
    .sort((x, y) => y.gain - x.gain).slice(0, 8)
    .map(({ d, R, gain }) => ({ d, gain, a: b == null ? null : winChance(q, R) }));
}
// the moves left once the pickup in the card is made (f in, d out), each on its best day and worth at least one point
function gxThen341(s, f, d) {
  const w = deriveWeek(s.weeks[s.wk], s.autoDone), ds = w.dates || [], ml = movesLeft(s, s.me, w), n = Math.min(2, (ml == null ? 3 : ml) - 1);
  const d0 = ds.indexOf(pickStart()), i = ds.indexOf(pickStart(f));
  if (n < 1 || d0 < 0 || i < 0) return [];
  const put = { ...s, minGain: 1, players: s.players.map((p) => (p.id === f.id ? { ...p, ft: s.me, keep: false, in341: i } : p.id === d.id ? { ...p, out341: i - 1 } : p)) };
  const L = buildPlan(put, w, d0, n).steps;
  let r = afterMove(s, f, d);
  return L.map((x) => {
    const dt = ds[x.day], e = L.find((y) => y.drop.id === x.add.id), end = e ? e.day : ds.length;
    r = r.map((p) => (p.id === x.drop.id ? { ...p, untilD: dt } : p)).concat([{ ...x.add, ft: s.me, fromD: dt }]);
    const G = (w.games[x.add.t] || []).filter((q) => q >= x.day && q < end), sure = x.add.p === "G" ? G.filter((q) => gStart(x.add, ds[q]).v >= 0.5) : G;
    return { add: x.add, drop: x.drop, gain: x.gain, day: gxDn341(dt), when: (x.add.p !== "G" ? "plays " : sure.length ? "likely starts " : "may start ") + (sure.length ? sure : G).map((q) => gxDn341(ds[q])).join(", ").replace("Today", "today"), win: winChance(s, r) };
  });
}
// the two rows under the card. pk = the pickup on show in the card: null while it is being worked out, false when there is none
// old rows stay until the new ones are ready; the number of rows is remembered, so the page keeps its height while loading
function gxUseMv341(s, pk) {
  const gen = (window.ESPN_DATA || {}).generated;
  const [L, setL] = useState(() => { const n = Math.min(2, +uiGet().mv341 || 0); return [0, 1].map((j) => ({ on: j < n, v: null })); });
  useEffect(() => {
    if (pk === null) return undefined;
    const id = setTimeout(() => {
      let r = [];
      try { if (pk) r = gxThen341(s, pk.f, pk.d); } catch (e) {}
      if ((+uiGet().mv341 || 0) !== r.length) uiSet("mv341", r.length);
      setL((o) => [0, 1].map((j) => (r[j] ? { on: true, v: r[j] } : { on: false, v: o[j].v })));
    }, 430); // after the slide of the card
    return () => clearTimeout(id);
  }, [pk, s.players, s.wk, gen]);
  return L;
}
function GxMv341({ m, no, openP }) {
  const v = m.v, k = v ? v.add.id + v.drop.id + v.day : "";
  return (
    <li className={"mv341" + (m.on ? "" : " off")} aria-hidden={m.on ? undefined : true} data-gx="341">
      <div className="in"><div className="rw">
        <span className="n">{no || ""}</span>
        {v ? (
          <button key={k} type="button" className="bd" tabIndex={m.on ? 0 : -1} onClick={() => openP(v.add)}>
            <b>{v.day + ": add " + lastN(v.add.n) + ", drop " + lastN(v.drop.n)}</b>
            <small>{v.add.t + " \u00b7 " + v.add.p + " \u00b7 " + v.when}</small>
          </button>
        ) : <span className="bd"><b><i style={{ width: "62%" }}></i></b><small><i style={{ width: "44%" }}></i></small></span>}
        <em key={"e" + k}>{v ? <>{gxSg341(v.gain)}<small>{v.win == null ? "" : wpTxt(v.win) + " win"}</small></> : ""}</em>
      </div></div>
    </li>
  );
}
'''

PLANNER = r'''function buildPlan(s, wk, d0, M) {
  // 341: every free agent is looked at, best first, until nobody further down can beat the best move found (was: only the 45 with the most points, which missed one-game goalies);
  // the position minimums hold on every day left, not only on the day of the move. from / to = the days a player is on the team; in341 / out341 = a pickup that is already decided
  const K = s.blend, nD = wk.days.length, mins = { F: s.minF ?? 10, D: s.minD ?? 5, G: s.minGo ?? 2 }, minGain = s.minGain ?? 3;
  const myR = s.players.filter((p) => p.ft === s.me);
  const ranked = myR.filter((p) => !p.ir).sort((a, b) => gxPgAvg(b, K) - gxPgAvg(a, K)); /* gx088-a */
  const prot = new Set([...ranked.slice(0, s.protectTop ?? 8).map((p) => p.id), ...myR.filter((p) => p.keep).map((p) => p.id)]);
  // v[d] = points from day d to the end if he is in the lineup every time: the most a pickup on day d can bring
  const worth = (p) => {
    const v = Array(nD + 1).fill(0), g = wk.games[p.t] || [];
    for (let d = nD - 1; d >= 0; d--) { const dt = wk.dates[d]; v[d] = v[d + 1] + (g.includes(d) ? effAvg(p, K, dt) * (p.p === "G" ? gStart(p, dt).v : p.prob) * avail(p, dt) : 0); }
    return v;
  };
  const dayTotal = (tl, d) => dayLineup(tl.filter((x) => x.from <= d && x.to >= d).map((x) => x.p), wk, d, K).total;
  let tl = myR.map((p) => ({ p, v: worth(p), from: p.in341 != null ? p.in341 : 0, to: p.out341 != null ? p.out341 : nD - 1, orig: p.in341 == null }));
  const fas = s.players.filter((p) => p.ft === "fa" && p.prob > 0 && (p.proj !== false || p.gp > 0) && !goalieOut(p)).map((p) => ({ p, v: worth(p), a: pickStart(p) })).filter((x) => x.v[d0] > 0);
  const byDay = [];
  for (let d = d0; d < nD; d++) byDay[d] = fas.filter((x) => (wk.games[x.p.t] || []).includes(d) && wk.dates[d] >= x.a).sort((a, b) => b.v[d] - a.v[d]);
  let base0 = 0; for (let d = d0; d < nD; d++) base0 += dayTotal(tl, d);
  const steps = [], usedFA = new Set();
  for (let k = 0; k < M; k++) {
    const cur = [], on = [];
    for (let d = d0; d < nD; d++) { cur[d] = dayTotal(tl, d); on[d] = { F: 0, D: 0, G: 0 }; tl.forEach((x) => { if (!x.p.ir && x.from <= d && x.to >= d) on[d][x.p.p]++; }); }
    let best = null;
    for (let d = d0; d < nD; d++) {
      const drops = tl.filter((x) => !x.p.ir && x.to === nD - 1 && (x.orig ? !prot.has(x.p.id) : x.from < d)).sort((a, b) => a.v[d] - b.v[d]);
      const cand = []; ["F", "D", "G"].forEach((ps) => { const any = on.slice(d).every((c) => c[ps] - 1 >= mins[ps]); drops.filter((x) => x.p.p === ps).slice(0, 4).forEach((x) => cand.push({ x, any })); });
      const before = cur.slice(d).reduce((t, v) => t + v, 0);
      for (const { p: f, v } of byDay[d]) {
        if (best && v[d] <= best.gain) break;
        if (usedFA.has(f.id)) continue;
        for (const { x, any } of cand) {
          if (x.p.p !== f.p && !any) continue;
          const tl2 = tl.map((y) => (y === x ? { ...y, to: d - 1 } : y)).concat([{ p: { ...f, ft: s.me }, v, from: d, to: nD - 1, orig: false }]);
          let after = 0; for (let dd = d; dd < nD; dd++) after += dayTotal(tl2, dd);
          const gain = after - before;
          if (!best || gain > best.gain) best = { gain, d, f, x, tl2 };
        }
      }
    }
    if (!best || best.gain < minGain) break;
    steps.push({ day: best.d, add: best.f, drop: best.x.p, dropWasStream: !best.x.orig, gain: best.gain });
    usedFA.add(best.f.id); tl = best.tl2;
  }
  let final = 0; for (let d = d0; d < nD; d++) final += dayTotal(tl, d);
  return { steps: steps.sort((a, b) => a.day - b.day), gain: final - base0, base: base0, final, pool: fas.length, d0 };
}
'''

CARD_OLD = '''        const m = computeMoves(s, { H: 1, pool: 40 });
        M.current = m;
        const b = winChance(s);'''

CARD_NEW = '''        const m = computeMoves(q, { H: 1, pool: 40 });
        M.current = m;
        const b = planBase(s, q), stuck = !m.myR.some((d) => !d.ir && !m.protectedIds.has(d.id));'''

SORT_OLD = '''          .map((r) => ({ ...r, a: winChance(s, afterMove(s, r.f, r.d)) }))
          .sort('''

SORT_NEW = '''          .map((r) => ({ ...r, a: b == null ? null : winChance(q, afterMove(q, r.f, r.d)) }))
          .sort('''

SET_OLD = '''        if (!dead) { setL({ b, opts }); setIx(0); window.__BP309 = { b, top: opts[0] || null }; window.dispatchEvent(new Event("gx-bp309")); }'''

SET_NEW = '''        if (!dead) {
          setL({ b, opts, nx, stuck }); setIx(at341.current ? Math.max(0, opts.findIndex((x) => x.f.id === at341.current)) : 0);
          const has = (id) => opts.find((x) => x.f.id === id);
          setDd((x) => Object.fromEntries(Object.entries(x).map(([id, v]) => { const f = has(id), d = m.myR.find((z) => z.id === v.d.id); return f && d ? [id, gxDrops341(m, q, b, f.f).find((z) => z.d.id === d.id)] : [id, null]; }).filter((z) => z[1])));
          setDl((x) => (x && has(x.f) ? { f: x.f, rows: gxDrops341(m, q, b, has(x.f).f) } : null));
          window.__BP309 = nx ? null : { b, top: opts[0] || null }; window.dispatchEvent(new Event("gx-bp309"));
        }'''

SHOWN_OLD = "  const o = o0 && dd[o0.f.id] ? { ...o0, ...dd[o0.f.id] } : o0;"

SHOWN_NEW = '''  const o = o0 && dd[o0.f.id] ? { ...o0, ...dd[o0.f.id] } : o0;
  useEffect(() => { if (onPick) onPick(!L ? null : o && !L.nx ? { f: o.f, d: o.d } : false); }, [L, ix, dd]);'''

DROPS_OLD = '''      const base = m.total(m.myR);
      const rows = m.myR.filter((d) => !d.ir && !m.protectedIds.has(d.id) && m.keepsMins(d, o.f))
        .map((d) => ({ d, gain: m.total(timedMove(m.myR, s.me, [{ add: o.f, drop: d }])) - base }))
        .sort((x, y) => y.gain - x.gain).slice(0, 8)
        .map((r) => ({ ...r, a: winChance(s, afterMove(s, o.f, r.d)) }));
      setDl({ f: o.f.id, rows });'''

DROPS_NEW = '''      setDl({ f: o.f.id, rows: gxDrops341(m, q, L.b, o.f) });'''

NONE_OLD = '''No pickup is worth a move right now.</div> : (
        <>'''

NONE_NEW = '''{L.stuck ? "Nobody to drop: all your players are marked keep." : L.nx ? "No pickup helps next week." : "No pickup is worth a move right now."}</div> : (
        <>'''

LIST_OLD = '''          <li key={x.k} className={x.node ? "nd" : ""}>
            <span className="n">{j + 1}</span>'''

LIST_NEW = '''          <li key={x.k} className={x.node ? "nd" : ""}>
            <span className="n">{x.no}</span>'''

END_OLD = '''            {x.node ? null : <em>{x.v}</em>}
          </li>
        ))}'''

END_NEW = '''            {x.node ? null : <em>{x.v}</em>}
          </li>
        )))}'''


def change(t):
    t = lit(t, "341: styles", "</style>", NEW_CSS, "change 341 (install.py)")
    t = lit(t, "341: helpers", ROOT, HELP + ROOT, "change 341: every move left this week")
    # a player you plan to pick up is not on ESPN's list for today yet, so tonight's game was left out of the win chance
    t = lit(t, "341: tonight's game counts", "const onEspnDay = (AD, p) => !AD || !Object.keys(AD).length",
            "const onEspnDay = (AD, p) => !AD || !!p.fromD /* 341: a planned pickup counts from its first day */ || !Object.keys(AD).length", "341: a planned pickup counts")
    # from the last day's first puck drop a pickup can only play next week
    t = lit(t, "341: next week when this one is over for pickups", "const planS = (s) => (outOfMoves(s) && nextWkS(s)) || s;",
            "const wkShut341 = (s) => { const d = (s.weeks[s.wk] || {}).dates || []; return d.length > 0 && pickStart() > d[d.length - 1]; };\n"
            "const planS = (s) => ((outOfMoves(s) || wkShut341(s)) && nextWkS(s)) || s;", "const wkShut341")
    t = lit(t, "341: pickup list remembered per week", "const key = [o.H, o.pos, o.q, window.__PMODE", "const key = [sP.wk, o.H, o.pos, o.q, window.__PMODE", "const key = [sP.wk, o.H")
    t = lit(t, "341: empty pickup list", '"No pickup adds " + minGain + " or more points for this window."',
            '(minGain > 0 ? "No pickup adds " + minGain + " or more points for this window." : "No free agent plays in this window.")', "No free agent plays in this window")
    # the pickup list and the card counted goalies 30% heavier, a leftover of a setting that is no longer on the page. over 1094 starts this season goalies scored 4% under their projection
    t = lit(t, "341: goalies at their real points", "const K = s.blend, gw = s.gw ?? 1.3, protectTop = s.protectTop ?? 8;", "const K = s.blend, gw = 1 /* 341: goalies at their real points */, protectTop = s.protectTop ?? 8;", "341: goalies at their real points")
    # who is looked at first: a goalie counted with his season share of starts, so one with a confirmed start tonight could be missed. now the start chance of each day, as in the lineup maths
    t = lit(t, "341: a goalie's start chance per day", "if (d >= h.from && (!dt || dt >= a) && !p.ir && avail(p, dt)) t += effAvg(wt(p), K, dt) * p.prob; })); return t; };",
            "if (d >= h.from && (!dt || dt >= a) && !p.ir && avail(p, dt)) t += effAvg(wt(p), K, dt) * (p.p === \"G\" && dt ? gStart(p, dt).v : p.prob); /* 341 */ })); return t; };", 'gStart(p, dt).v : p.prob); /* 341 */')
    # only free agents who can take the place of somebody he may drop (with one goalie free to drop, the first 40 were all skaters and nothing was found)
    t = lit(t, "341: only players who can be swapped in", "inTab(f) && f.n.toLowerCase().includes(q) && (!!q || !goalieOut(f)))", "inTab(f) && f.n.toLowerCase().includes(q) && (!!q || !goalieOut(f)) && myR.some((d) => canDrop(d, f)) /* 341: can be swapped in */)", "341: can be swapped in")
    # the week planner behind the rows
    t = block(t, "341: week planner", "function buildPlan(s, wk, d0, M) {", "// ---------- Playoff planner ----------", PLANNER, "341: every free agent is looked at")
    # the card
    t = lit(t, "341: card: week on show", "function GxBp257({ s, openP }) {",
            "function GxBp257({ s, openP, onPick }) {\n  const q = planS(s), nx = q !== s, at341 = React.useRef(null); /* 341: q = this week, or the next one when no pickup can help this week; at341 = the option on show when it is not the first */",
            "function GxBp257({ s, openP, onPick })")
    t = lit(t, "341: card: old options stay until the new ones are ready", "    setL(null); setDd({}); setDl(null);\n    const id = setTimeout(", "    const id = setTimeout( /* 341: no blank card on every sync */", "341: no blank card on every sync")
    t = lit(t, "341: card: numbers", CARD_OLD, CARD_NEW, "const b = planBase(s, q), stuck")
    t = lit(t, "341: card: order", SORT_OLD, SORT_NEW, "a: b == null ? null : winChance(q, afterMove(q, r.f, r.d))")
    t = lit(t, "341: card: keep his place", SET_OLD, SET_NEW, "setL({ b, opts, nx, stuck })")
    t = lit(t, "341: card: again when the week is over for pickups", "  }, [gen, s.players, s.wk]);\n  const sl = useSlide105(ix);", "  }, [gen, s.players, s.wk, nx]);\n  const sl = useSlide105(ix);", "[gen, s.players, s.wk, nx]")
    t = lit(t, "341: card: option on show", "const go = (j) => { if (j < 0 || j >= n) return; setIx(j); setDl(null); };\n  const o0 = n ? L.opts",
            "const go = (j) => { if (j < 0 || j >= n) return; at341.current = j ? L.opts[j].f.id : null; setIx(j); setDl(null); };\n  const o0 = n ? L.opts", "at341.current = j ?")
    t = lit(t, "341: card: tell the list which pickup is on show", SHOWN_OLD, SHOWN_NEW, "if (onPick) onPick(")
    t = lit(t, "341: card: drop list", DROPS_OLD, DROPS_NEW, "rows: gxDrops341(m, q, L.b, o.f) });")
    t = lit(t, "341: card: title", '<span className="gx-tag">Best pickup now</span>\n        {n > 1 ? (', '<span className="gx-tag">{(L ? L.nx : nx) ? "Best pickup for next week" : "Best pickup now"}</span>\n        {n > 1 ? (', '"Best pickup for next week" : "Best pickup now"')
    t = lit(t, "341: card: no pickup", NONE_OLD, NONE_NEW, "Nobody to drop: all your players are marked keep.")
    t = lit(t, "341: card: win chance", '<span className="wc230">{wpTxt(L.b) + " \\u2192 "}<b>{wpTxt(o.a)}</b></span>', '<span className="wc230">{L.b == null || o.a == null ? null : <>{wpTxt(L.b) + " \\u2192 "}<b>{wpTxt(o.a)}</b></>}</span>', "L.b == null || o.a == null ? null")
    t = lit(t, "341: card: points of the week on show", '<span>{(o.gain >= 0 ? "+" : "\\u2212") + f1(Math.abs(o.gain)) + " points this week"}</span></div>',
            '<span>{gxSg341(o.gain) + (L.nx ? " points next week" : " points this week")}</span></div>', 'L.nx ? " points next week"')
    t = lit(t, "341: card: drop row win chance", '<span className="n">{wpTxt(r.a)}<small>win</small></span>\n                </button>', '<span className="n">{r.a == null ? "\\u2013" : wpTxt(r.a)}<small>win</small></span>\n                </button>', 'r.a == null ? "\\u2013" : wpTxt(r.a)')
    # the numbered list
    t = lit(t, "341: list: the other moves", "  const fix = P ? P.rows.filter((r) => r.fix) : [];", "  const fix = P ? P.rows.filter((r) => r.fix) : [];\n  const [pk341, setPk341] = useState(null), mv341 = gxUseMv341(s, pk341), nx341 = planS(s) !== s;", "mv341 = gxUseMv341(s, pk341)")
    t = lit(t, "341: list: order", '  steps.push({ k: "bp", node: <GxBp257 s={s} openP={openP} /> });',
            '  const bp341 = { k: "bp", node: <GxBp257 s={s} openP={openP} onPick={setPk341} /> };\n  if (!nx341) { steps.push(bp341); mv341.forEach((v, j) => steps.push({ k: "mv" + j, mv: v })); }', "const bp341 = {")
    t = lit(t, "341: list: numbers", '  return (\n    <div className="gx-pl332" data-gx="332">',
            '  if (nx341) steps.push(bp341); /* a pickup for next week comes last */\n  let no341 = 0;\n  steps.forEach((x) => { x.no = x.mv && !x.mv.on ? 0 : ++no341; });\n  return (\n    <div className="gx-pl332" data-gx="332">', "let no341 = 0;")
    t = lit(t, "341: list: rows", "        {steps.map((x, j) => (\n          <li key={x.k}", "        {steps.map((x) => (x.mv ? <GxMv341 key={x.k} m={x.mv} no={x.no} openP={openP} /> : (\n          <li key={x.k}", "x.mv ? <GxMv341")
    t = lit(t, "341: list: row number", LIST_OLD, LIST_NEW, '<span className="n">{x.no}</span>')
    t = lit(t, "341: list: end", END_OLD, END_NEW, "        )))}\n      </ol>")
    return t


edit(APP, change)
