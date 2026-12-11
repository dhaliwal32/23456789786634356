# changes/332-roster-plan-to-win.py - Roster box: a numbered "Plan to win" under the scoreboard (1. the lineup change ESPN still needs, 2. best pickup, 3. points a game you need or they need, 4. the games gap and your lightest days); one-line state of the matchup on top; numbers grey unless live; tidier header

NEW_CSS = r'''  /* change 332 (install.py): Roster box plan to win */
  .gx-pl332 { text-align: left; margin-top: 14px; padding-top: 14px; border-top: 1px solid var(--line); }
  .gx-pl332 .ph { display: flex; flex-direction: column; gap: 4px; text-align: left; }
  .gx-pl332 .sy { font-size: var(--fs-14); line-height: 1.45; color: var(--ink2); }
  .gx-pl332 ol { list-style: none; margin: 8px 0 0; padding: 0; }
  .gx-pl332 li { display: grid; grid-template-columns: 24px minmax(0,1fr) auto; column-gap: 12px; align-items: start; padding: 12px 0; border-top: 1px solid var(--line); }
  .gx-pl332 li:first-child { border-top: 0; }
  .gx-pl332 li.nd { grid-template-columns: 24px minmax(0,1fr); }
  .gx-pl332 li .n { width: 24px; height: 24px; border-radius: var(--r-pill); box-shadow: inset 0 0 0 1px var(--line2); color: var(--ink); font-size: var(--fs-12); font-weight: 600; display: flex; align-items: center; justify-content: center; }
  .gx-pl332 li .bd { min-width: 0; display: flex; flex-direction: column; gap: 2px; text-align: left; background: none; border: 0; padding: 2px 0 0; color: inherit; }
  .gx-pl332 li .bd > b { font-size: var(--fs-14); font-weight: 600; color: var(--ink); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .gx-pl332 li .bd > small { font-size: var(--fs-12); line-height: 1.45; color: var(--mute); }
  .gx-pl332 li em { font-style: normal; padding-top: 3px; font-size: var(--fs-14); font-weight: 600; color: var(--mute); white-space: nowrap; }
  .gx-pl332 li .bp257 { margin: 0 !important; padding: 0 !important; border: 0 !important; background: none !important; }
  .gx-pl332 li.nd { display: block; position: relative; }
  .gx-pl332 li.nd > .n { position: absolute; left: 0; top: 14px; }
  .gx-pl332 li.nd > .bd { padding: 0; }
  .gx-pl332 li.nd .bp257 > .ft { padding-left: 36px; min-height: 28px; }
  .gx-bx225 .hd > .gx-tag { display: none; }
  @media (max-width: 640px) { .gx-bx225 .hd .mu { flex: 1 1 100%; min-width: 0; max-width: 100%; } }
  /* white only while live */
  .gx-bx226 .sbd .big { color: var(--mute) !important; }
  .gx-bx226 .sbd.lv332 .big { color: var(--ink) !important; }
  .gx-bx226 .fx2 b { color: var(--mute); }
  .gx-bx226 .dy b { color: var(--mute); }
  .gx-bx226 .sbd.lv332 .dy.td b { color: var(--ink); }
</style>'''

HELPERS = r'''// ---------- change 332: Plan to win in the Roster box (install.py) ----------
// numbered steps, most useful first: the free lineup fix, the best pickup, the pace needed, the games gap
function GxPlan332({ s, w, X, sa, sb, fa, fb, leftA, leftB, up, openP, dates, today, gms, st, DN }) {
  const gen = (window.ESPN_DATA || {}).generated, ap = gxUseAp(), apOn = gxApMode(ap) === "on";
  const P = useMemo(() => { try { return gxPlan276(s, w, today); } catch (e) { return null; } }, [s.players, w, today, gen, s.blend, window.__LIVEV120]);
  const fix = P ? P.rows.filter((r) => r.fix) : [];
  const m = fa - fb, lead = sa - sb;
  const say = up ? "Your week hasn't started yet." : Math.abs(lead) < 0.05 ? "You're tied right now." : (lead > 0 ? "You lead by " : "You trail by ") + f1(Math.abs(lead)) + " right now.";
  const steps = [];
  if (fix.length) {
    const r = fix[0], dn = P.isT ? "today" : dayLabel(P.dt).split(",")[0], more = fix.length - 1;
    steps.push({ k: "fix", t: r.b ? "Start " + lastN(r.a.n) + " over " + lastN(r.b.n) : "Start " + lastN(r.a.n),
      sub: (apOn ? "Autopilot will change it " : "Change it on ESPN ") + dn + (more ? " \u00b7 " + more + " more lineup change" + (more === 1 ? "" : "s") : ""),
      v: "+" + f1(r.b ? r.a.x - r.b.x : r.a.x), p: r.b || r.a });
  }
  steps.push({ k: "bp", node: <GxBp257 s={s} openP={openP} /> });
  if (!up && leftA > 0) {
    if (m < 0) {
      const need = Math.max(0, fb - sa) / leftA;
      steps.push({ k: "pace", t: "Average " + f1(need) + " a game", sub: "over your " + leftA + " games left to pass them. Your lineup is projected for " + f1(X.total / leftA) + ".", v: f1(need) });
    } else {
      const th = leftB ? Math.max(0, fa - sb) / leftB : null;
      steps.push({ k: "pace", t: "Hold your lead", sub: th == null ? "They have no games left." : "They need " + f1(th) + " a game over their " + leftB + " games left to catch your pace.", v: th == null ? "" : f1(th) });
    }
  }
  if (!up && leftB > leftA) {
    const gap = leftB - leftA, low = dates.map((_, d) => d).filter((d) => st(d) === "p").sort((a, b) => gms(X, a) - gms(X, b) || a - b).slice(0, 2).sort((a, b) => a - b);
    steps.push({ k: "gm", t: "Close the games gap", sub: "They have " + gap + " more game" + (gap === 1 ? "" : "s") + " left." + (low.length ? " Your lightest days: " + low.map(DN).join(", ") + "." : ""), v: leftA + " v " + leftB });
  }
  return (
    <div className="gx-pl332" data-gx="332">
      <div className="ph"><span className="gx-tag">Plan to win</span><span className="sy">{say}</span></div>
      <ol>
        {steps.map((x, j) => (
          <li key={x.k} className={x.node ? "nd" : ""}>
            <span className="n">{j + 1}</span>
            {x.node ? <div className="bd">{x.node}</div> : <button type="button" className="bd" onClick={() => x.p && openP(x.p)}><b>{x.t}</b><small>{x.sub}</small></button>}
            {x.node ? null : <em>{x.v}</em>}
          </li>
        ))}
      </ol>
    </div>
  );
}
'''


def change(t):
    t = lit(t, "332: styles", "</style>", NEW_CSS, "change 332 (install.py)")
    t = lit(t, "332: helpers", ROOT, HELPERS + ROOT, "change 332: Plan to win")
    t = lit(t, "332: board live class", '<div className="sbd">',
            '<div className={"sbd" + (Object.values((window.__LIVESC || {})[today] || {}).some((g) => g && g.s === "L") ? " lv332" : "")}>', '" lv332"')
    t = lit(t, "332: plan in board",
            '{mineMu ? <GxSay309 sa={sa} sb={sb} la={leftA} lb={leftB} over={over} up={up} ml={movesLeft(s, s.me, w)} /> : null}',
            '{mineMu ? (cur && !over ? <GxPlan332 s={s} w={w} X={X} sa={sa} sb={sb} fa={fa} fb={fb} leftA={leftA} leftB={leftB} up={up} openP={openP} dates={dates} today={today} gms={gms} st={st} DN={DN} /> : <GxSay309 sa={sa} sb={sb} la={leftA} lb={leftB} over={over} up={up} ml={movesLeft(s, s.me, w)} />) : null}',
            "<GxPlan332 s={s}")
    # the lineup fix now lives in the plan, so the Win side does not repeat it
    t = lit(t, "332: no repeat on Win side",
            '{me !== s.me || !cur || over ? null : <GxPlan276 inWin s={s} w={w}',
            '{true ? null /* 332: in the plan */ : <GxPlan276 inWin s={s} w={w}', "/* 332: in the plan */")
    # best pickup is step 2 of the plan; on its own only when the plan is not shown
    t = lit(t, "332: pickup in plan",
            '<div className="min-w-0">{board}{me !== s.me || !cur ? null : <GxBp257 s={s} openP={openP} />}</div>',
            '<div className="min-w-0">{board}{me !== s.me || !cur || !over ? null : <GxBp257 s={s} openP={openP} />}</div>',
            "{me !== s.me || !cur || !over ? null : <GxBp257")
    return t


edit(APP, change)
