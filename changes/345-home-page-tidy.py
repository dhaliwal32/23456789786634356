# changes/345-home-page-tidy.py - phone: the home (Roster) page in calm cards: one card for the score, one alert only when something needs doing, today's players (the box that still turns, now as tall as the side it shows), Plan to win, the week in numbers, and your team with its rank, the stats picker and Swap players in one card. The laptop is unchanged

NEW_CSS = r'''  /* change 345 (install.py): phone home page in cards (only drawn on the phone, see gxUsePhone343) */
  .cv5 { display: inline-block; flex: none; margin-left: 6px; color: var(--mute); }
  .gx-hm345 { display: flex; flex-direction: column; gap: 12px; color: var(--ink); }
  .gx-hm345 .c5 { min-width: 0; padding: 14px; border-radius: var(--r-lg); background: var(--card); }
  .gx-hm345 .tl5, .gx-tm345 .tl5 { font-size: var(--fs-16); font-weight: 600; line-height: 22px; color: var(--ink); }
  .gx-hm345 .no5 { padding: 12px 0 2px; font-size: var(--fs-13); line-height: 1.45; color: var(--mute); }
  .gx-hm345 .pi5, .gx-tm345 .pi5 { position: relative; display: inline-flex; align-items: center; justify-content: center; height: 36px; padding: 0 14px; border-radius: var(--r-md); box-shadow: inset 0 0 0 1px var(--line2); color: var(--ink); font-size: var(--fs-13); font-weight: 600; white-space: nowrap; }
  .gx-hm345 .pi5::after { content: ""; position: absolute; inset: -4px; }
  .gx-hm345 .pi5:active, .gx-tm345 .pi5:active, .gx-hm345 .ar5:active { background: var(--hover); }
  .gx-hm345 .ar5 { position: relative; flex: none; display: flex; align-items: center; justify-content: center; width: 32px; height: 32px; padding: 0 0 2px; border-radius: var(--r-pill); box-shadow: inset 0 0 0 1px var(--line2); color: var(--ink2); font-size: var(--fs-18); line-height: 1; }
  .gx-hm345 .ar5::after { content: ""; position: absolute; inset: -6px; }
  .gx-hm345 .ar5:disabled { opacity: .35; }
  .gx-hm345 .sl5, .gx-tm345 .sl5 { position: absolute; inset: 0; width: 100%; height: 100%; min-height: 0; padding: 0; border: 0; opacity: 0; font-size: var(--fs-16); -webkit-appearance: none; appearance: none; }
  .gx-hm345 label:has(select:focus-visible), .gx-tm345 label:has(select:focus-visible) { outline: 2px solid var(--line2); outline-offset: 2px; border-radius: var(--r-sm); }
  /* score */
  .gx-hm345 .wk5 { display: flex; align-items: center; justify-content: space-between; height: 38px; }
  .gx-hm345 .pk5 { position: relative; min-width: 140px; text-align: center; }
  .gx-hm345 .pk5 b { display: flex; align-items: center; justify-content: center; font-size: var(--fs-16); font-weight: 600; line-height: 20px; }
  .gx-hm345 .pk5 small { display: block; font-size: var(--fs-12); line-height: 16px; color: var(--mute); }
  .gx-hm345 .sb5 { display: grid; grid-template-columns: minmax(0,1fr) 104px minmax(0,1fr); align-items: center; margin-top: 12px; }
  .gx-hm345 .sb5.pa5 { grid-template-columns: minmax(0,1fr) auto minmax(0,1fr); column-gap: 10px; min-height: 104px; }
  .gx-hm345 .pa5 .md5 { font-size: var(--fs-14); font-weight: 600; line-height: 20px; white-space: nowrap; }
  .gx-hm345 .sd5 { display: flex; flex-direction: column; align-items: flex-start; min-width: 0; }
  .gx-hm345 .sd5.text-right { align-items: flex-end; }
  .gx-hm345 .nm5 { position: relative; display: flex; align-items: center; max-width: 100%; height: 20px; margin-top: 8px; color: var(--mute); }
  .gx-hm345 .me5 .nm5 { color: var(--ink); font-weight: 600; }
  .gx-hm345 .nm5 .ft232 { flex: 0 1 auto; min-width: 0; line-height: 20px; }
  .gx-hm345 .nm5 .sl5 { top: -12px; height: 44px; }
  .gx-hm345 .sb5 .big { font-size: var(--fs-30); line-height: 36px; letter-spacing: -.01em; }
  .gx-hm345 .sbd.lv332 .sd5:not(.me5) .big { color: var(--ink2) !important; }
  .gx-hm345 .shr { gap: 3px; margin: 14px 0 8px; }
  .gx-hm345 .shr > div { border-radius: var(--r-pill); }
  .gx-hm345 .pj5 { display: grid; grid-template-columns: 1fr auto 1fr; column-gap: 6px; font-size: var(--fs-12); line-height: 16px; color: var(--mute); white-space: nowrap; }
  .gx-hm345 .pj5 span:nth-child(2) { color: var(--ink2); }
  .gx-hm345 .pj5 span:last-child { text-align: right; }
  .gx-hm345 .dys { margin-top: 16px; }
  .gx-hm345 .dys .dy { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; height: 68px; padding: 0; border-radius: var(--r-md); background: var(--card3); box-shadow: none; }
  .gx-hm345 .dys .dy small { line-height: 14px; }
  .gx-hm345 .dys .dy b, .gx-hm345 .dys .dy i { margin: 0; line-height: 18px; }
  .gx-hm345 .dys .dy:not(.pj) b { color: var(--ink2); }
  .gx-hm345 .dys .dy.on { box-shadow: inset 0 0 0 1.5px var(--ink); }
  .gx-hm345 .dys .dy.on small, .gx-hm345 .dys .dy.on:not(.pj) b { color: var(--ink); }
  .gx-hm345 .gx-say309 { margin: 14px 0 0; }
  /* alert */
  .gx-hm345 .al5 { padding: 0 14px; }
  .gx-hm345 .al5 .r5 { display: grid; grid-template-columns: 8px minmax(0,1fr) auto; column-gap: 12px; align-items: center; min-height: 60px; padding: 11px 0; }
  .gx-hm345 .al5 .r5 + .r5 { border-top: 1px solid var(--line); }
  .gx-hm345 .al5 .do5 { width: 8px; height: 8px; border-radius: var(--r-pill); background: var(--bad); }
  .gx-hm345 .al5 .do5.q { background: var(--mute); }
  .gx-hm345 .al5 .tx5 { min-width: 0; text-align: left; }
  .gx-hm345 .al5 .tx5 b { display: block; font-size: var(--fs-14); font-weight: 600; line-height: 20px; }
  .gx-hm345 .al5 .tx5 small { display: block; font-size: var(--fs-12); line-height: 17px; color: var(--mute); }
  /* the box: tabs on top, as tall as the side it shows */
  .gx-hm345 .tb { display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 2px; margin: 0; padding: 3px; border-radius: var(--r-md); background: var(--accentSoft); }
  .gx-hm345 .tb button { position: relative; height: 34px; padding: 0; border-radius: var(--r-sm); font-size: var(--fs-13); font-weight: 500; color: var(--mute); transition: color .2s ease; }
  .gx-hm345 .tb button.on { background: var(--seg277); color: var(--ink); font-weight: 600; box-shadow: 0 1px 3px rgba(0,0,0,.28); }
  .gx-hm345 .stg { height: auto; max-height: none; aspect-ratio: auto; margin: 0; clip-path: inset(0 -14px); transition: height .5s cubic-bezier(.2,.8,.2,1); }
  .gx-hm345 .fc { inset: 0 0 auto 0; padding: 14px 0 0; border: 0; border-radius: 0; background: var(--card); overflow: hidden; }
  .gx-hm345 .fc::after { border-radius: 0; }
  .gx-hm345 .gx-zm254:not(.on) .pr.rs284 > .fc.fr284 { overflow: hidden; overscroll-behavior: auto; }
  .gx-hm345 .gx-zm254.on .stg { margin-top: 0; }
  .gx-hm345 .gx-zm254.on .fc { inset: 0; padding: 14px 4px 4px; }
  .gx-hm345 .nv5 { display: none; }
  .gx-hm345 .gx-zm254.on .nv5 { display: flex; align-items: center; justify-content: space-between; margin-bottom: 14px; font-size: var(--fs-14); font-weight: 600; }
  .gx-hm345 .two5 { display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); column-gap: 16px; }
  .gx-hm345 .tt5 { display: flex; align-items: flex-end; justify-content: space-between; gap: 6px; padding-bottom: 10px; border-bottom: 1px solid var(--line2); }
  .gx-hm345 .tt5 small { display: block; font-size: var(--fs-12); line-height: 16px; color: var(--mute); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .gx-hm345 .tt5 .a5 { flex: 1 1 auto; min-width: 0; }
  .gx-hm345 .tt5 .a5 b { font-weight: 600; line-height: 18px; color: var(--ink); }
  .gx-hm345 .tt5 .a5.o5 b { font-weight: 400; color: var(--mute); }
  .gx-hm345 .tt5 .n5 { flex: none; text-align: right; }
  .gx-hm345 .tt5 .n5 b { display: block; font-size: var(--fs-20); font-weight: 600; line-height: 24px; color: var(--mute); }
  .gx-hm345 .tt5 .n5 b.lv { color: var(--ink); }
  .gx-hm345 .tt5 .n5 b.pj { color: var(--faint); }
  .gx-hm345 .rw5 { display: grid; grid-template-columns: minmax(0,1fr) auto; column-gap: 6px; align-items: center; width: 100%; height: 32px; border-bottom: 1px solid var(--line); font-size: var(--fs-13); text-align: left; }
  .gx-hm345 .rw5:last-child { border-bottom: 0; }
  .gx-hm345 .rw5 .l5 { display: flex; flex-wrap: wrap; column-gap: 5px; height: 18px; overflow: hidden; line-height: 18px; }
  .gx-hm345 .rw5 .l5 > span { max-width: 100%; color: var(--ink2); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .gx-hm345 .rw5 .l5 > small { font-size: var(--fs-11); line-height: 18px; color: var(--mute); white-space: nowrap; }
  .gx-hm345 .rw5 b { font-weight: 400; color: var(--mute); }
  .gx-hm345 .rw5.up b { color: var(--faint); }
  .gx-hm345 .rw5.lv b:not(.pj), .gx-hm345 .rw5.lv .l5 > span { font-weight: 600; color: var(--ink); }
  .gx-hm345 .hd5 { font-size: var(--fs-14); font-weight: 600; line-height: 20px; }
  .gx-hm345 .ln5 { display: block; width: 100%; height: auto; margin-top: 8px; }
  .gx-hm345 .fx5 { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 16px 8px; margin-top: 14px; }
  .gx-hm345 .fx5 small { display: block; font-size: var(--fs-12); line-height: 16px; color: var(--mute); }
  .gx-hm345 .fx5 b { display: block; margin-top: 1px; font-size: clamp(var(--fs-12), 3.7vw, var(--fs-14)); font-weight: 600; line-height: 22px; color: var(--ink); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .gx-hm345 .fx5 b i { font-style: normal; font-weight: 400; color: var(--mute); }
  .gx-hm345 .gf252 .ch252 { flex: none; height: 236px; }
  .gx-hm345 .gx-zm254.on .gf252 .ch252 { flex: 1 1 auto; height: auto; }
  .gx-hm345 .gx-bx226 .fc.fin259, .gx-hm345 .fc.fin259 { position: relative; inset: auto; padding: 0; }
  .gx-hm345 .pr > .fc > .ft:has(+ .kp) { display: none; }
  .gx-hm345 .kp { margin-top: 0; gap: 16px; }
  .gx-hm345 .kp .pl { height: 44px; }
  .gx-hm345 .kp .lf { margin-top: 14px; }
  .gx-hm345 .kp .lf .rw2 { height: 28px; }
  /* plan */
  .gx-hm345 .gx-pl345 { margin: 0; padding: 14px; border: 0; }
  .gx-hm345 .gx-pl345 ol { margin: 0; }
  .gx-hm345 .gx-pl345 li:not(.mv341) { padding: 14px 0; }
  .gx-hm345 .gx-pl345 .mv341 .rw { padding: 14px 0; }
  .gx-hm345 .gx-pl345 li:first-child { padding-top: 12px; }
  .gx-hm345 .gx-pl345 li:last-child:not(.mv341) { padding-bottom: 2px; }
  .gx-hm345 .gx-pl345 li .bd { padding-top: 1px; }
  .gx-hm345 .gx-pl345 li .bd > b { line-height: 22px; white-space: normal; }
  .gx-hm345 .gx-pl345 li .bd > small { line-height: 18px; }
  .gx-hm345 .gx-pl345 li.nd { display: grid; }
  .gx-hm345 .gx-pl345 li.nd > .n { position: static; }
  .gx-hm345 .gx-pl345 .bp345 { min-height: 122px; }
  .gx-hm345 .bh5 { display: flex; align-items: center; justify-content: space-between; gap: 8px; min-height: 24px; }
  .gx-hm345 .bh5 > b { font-size: var(--fs-14); font-weight: 600; line-height: 22px; }
  .gx-hm345 .bh5 > span { flex: none; display: inline-flex; align-items: center; gap: 8px; margin: -4px 0; font-size: var(--fs-12); color: var(--mute); white-space: nowrap; }
  .gx-hm345 .pp5 { display: grid; grid-template-columns: 36px minmax(0,1fr) auto; column-gap: 10px; align-items: center; margin-top: 12px; touch-action: pan-y; }
  .gx-hm345 .pp5 .t5 { min-width: 0; text-align: left; }
  .gx-hm345 .pp5 b { display: block; font-size: var(--fs-14); font-weight: 600; line-height: 20px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .gx-hm345 .pp5 small { display: block; font-size: var(--fs-12); line-height: 18px; color: var(--mute); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .gx-hm345 .pp5 .v5 { text-align: right; }
  .gx-hm345 .bt5 { display: flex; gap: 8px; margin-top: 12px; }
  .gx-hm345 .bt5 .pi5 { flex: 1 1 auto; padding: 0 10px; }
  .gx-hm345 .bp257 .pp5, .gx-hm345 .bp257 .bt5 { animation: gx291-in .4s cubic-bezier(.2,.8,.2,1) both; }
  .gx-hm345 .bp257 .dl257 { animation: gx291-in .3s cubic-bezier(.2,.8,.2,1) both; }
  /* your team */
  .gx-tm345 { padding: 14px; }
  .gx-tm345 .th5 { display: flex; align-items: center; justify-content: space-between; width: 100%; color: var(--ink); text-align: left; }
  .gx-tm345 .th5 small { display: block; font-size: var(--fs-12); line-height: 18px; color: var(--mute); }
  .gx-tm345 .rk5 { display: flex; align-items: baseline; gap: 5px; font-size: var(--fs-13); color: var(--mute); white-space: nowrap; }
  .gx-tm345 .rk5 b { font-size: var(--fs-20); font-weight: 600; color: var(--ink); }
  .gx-tm345 .rk5 i { margin-left: 5px; font-style: normal; font-size: var(--fs-18); }
  .gx-tm345 .ct5 { display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 8px; margin-top: 14px; }
  .gx-tm345 .ct5 > :only-child { grid-column: 1 / -1; }
  .gx-tm345 .ct5 .se5 { justify-content: space-between; }
  .gx-tm345 .ct5 .se5 > span { min-width: 0; overflow: hidden; text-overflow: ellipsis; }
  .gx-tm345 .ct5 .hl5 { grid-column: 1 / -1; font-size: var(--fs-12); line-height: 18px; color: var(--mute); }
  .gx-tm345 .gx-sc99 { margin: 4px -14px 0 0; -webkit-mask-image: linear-gradient(to right, #000 calc(100% - 14px), transparent); mask-image: linear-gradient(to right, #000 calc(100% - 14px), transparent); }
  .gx-tm345 .gx-sc99 .gx-ro { grid-template-columns: 36px max(132px, calc(100vw - 202px)) 30px 50px 42px 64px 34px 34px 36px 40px 40px 42px 44px 40px 60px; min-height: 58px; padding: 0; font-size: var(--fs-14); }
  .gx-tm345 .gx-sc99 .gx-roh { min-height: 34px; margin-top: 10px; font-size: var(--fs-12); }
  .gx-tm345 .gx-sc99 .gx-roh + .gx-ro { border-top: 1px solid var(--line); }
  .gx-tm345 .gx-sc99 .gx-ro > :nth-child(2) { left: 36px; padding-left: 10px; }
  .gx-tm345 .gx-sc99:not(.sd5) .gx-ro > :nth-child(2) { box-shadow: none; }
  .gx-tm345 .gx-sc99 .gx-gs106 { display: none; }
  .gx-tm345 .gx-sc99 .gx-roh > :nth-child(1) { z-index: 1; }
  .gx-tm345 .gx-sc99 .gx-roh > .gt5 { left: 0; z-index: 3; margin-left: -36px; padding-left: 0; flex-direction: row; align-items: center; justify-content: flex-start; gap: 6px; overflow: visible; font-size: var(--fs-13); }
  .gx-tm345 .gt5 b { font-weight: 600; color: var(--ink2); }
  .gx-tm345 .gt5 i { font-style: normal; color: var(--mute); }
  .gx-tm345 .gx-sc99 .gx-ro a { font-size: var(--fs-15, 15px); font-weight: 500; line-height: 20px; }
  .gx-tm345 .gx-sc99 .gx-ro .text-slate-500.truncate { line-height: 17px; }
  @media (prefers-reduced-motion: reduce) { .gx-hm345 .stg { transition: none; } .gx-hm345 .bp257 * { animation: none !important; } }
</style>'''

HELP = r'''// ---------- change 345: phone home page in cards (install.py) ----------
const GxCv345 = () => <svg className="cv5" width="10" height="6" viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" style={{ fill: "none", stroke: "currentColor", strokeWidth: 1.6, strokeLinecap: "round", strokeLinejoin: "round" }} /></svg>;
const gxNeg345 = (v) => f1(v).replace("-", "\u2212");
const gxNm345 = (n) => { const t = String(n || ""); return t.length > 20 ? shortN(t) : t; };
// the win chance after each finished day
function GxLine345({ hist, days }) {
  const W = 320, H = 126, n = hist.length, x = (j) => 16 + (W - 32) * (n > 1 ? j / (n - 1) : 0.5), y = (v) => 20 + (1 - v) * (H - 62);
  return (
    <svg viewBox={"0 0 " + W + " " + H} className="gx-svg ln5" role="img" aria-label="Win chance after each day">
      <line x1={0} x2={W} y1={y(0.5)} y2={y(0.5)} style={{ stroke: "var(--line2)", strokeDasharray: "3 4" }} />
      {n > 1 ? <polyline points={hist.map((v, j) => x(j).toFixed(1) + "," + y(v).toFixed(1)).join(" ")} style={{ fill: "none", stroke: "var(--accent)", strokeWidth: 2, strokeLinejoin: "round" }} /> : null}
      {hist.map((v, j) => <g key={j}><circle cx={x(j)} cy={y(v)} r={3.5} style={{ fill: "var(--accent)" }} /><text x={x(j)} y={y(v) + (v < 0.5 ? 18 : -9)} textAnchor="middle" style={{ fontSize: 12, fontWeight: 600, fill: "var(--ink2)" }}>{Math.round(v * 100) + "%"}</text><text x={x(j)} y={H - 3} textAnchor="middle" style={{ fontSize: 11, fill: "var(--mute)" }}>{days[j]}</text></g>)}
    </svg>
  );
}
// the stats picker of the team card (same choices as gx-rs100)
function GxRng345() {
  const rng = gxUse100(), lab = ((GX_RNG100.find((r) => r[0] === rng) || [0, "Season"])[1]).replace(" (projected)", " proj.");
  return (
    <label className="pi5 se5"><span>{lab}</span><GxCv345 />
      <select className="sl5" aria-label="Stats shown" value={rng} onChange={(e) => { uiSet("gxRng100", e.target.value); window.dispatchEvent(new Event("gx-rng100")); }}>
        {GX_RNG100.map(([k, l]) => <option key={k} value={k}>{l}</option>)}
      </select>
    </label>
  );
}
'''

# ---- the Roster box ----
AFTER_FLIP = r'''
  /* change 345: the phone draws the same numbers in cards; the week and the other matchups open from their names */
  const go345 = (j) => { setPick(Math.max(0, Math.min(s.weeks.length - 1, j))); setSel(null); };
  const wk345 = (sub) => (
    <div className="wk5">
      <button type="button" className="ar5" aria-label="Earlier week" disabled={i <= 0} onClick={() => go345(i - 1)}>{"\u2039"}</button>
      <label className="pk5"><b>{"Week " + (i + 1)}<GxCv345 /></b><small>{sub}</small>
        <select className="sl5" aria-label="Choose a week" value={i} onChange={(e) => go345(+e.target.value)}>{s.weeks.map((x, j) => <option key={j} value={j}>{gxWkName61(s, j)}</option>)}</select>
      </label>
      <button type="button" className="ar5" aria-label="Later week" disabled={i >= s.weeks.length - 1} onClick={() => go345(i + 1)}>{"\u203a"}</button>
    </div>
  );
  const sb345 = (mid) => (
    <div className={"sb5" + (fin ? " pa5" : "")} ref={gxFit232}>
      {gxLr338(flip,
        (c) => <div className={"sd5 me5" + c}><GxFtPic114 id={me} size={34} /><div className="nm5"><span className="ft232" data-fx="14" data-mn="12">{teamName(s, me)}</span></div><div className="big"><GxAnimNum131 key={i + "a" + me} v={sa} /></div></div>,
        (c) => <div className={"sd5" + c}><GxFtPic114 id={opp} size={34} />
          <div className="nm5"><span className="ft232" data-fx="14" data-mn="12">{nmB}</span>{pairs.length > 1 ? <><GxCv345 /><select className="sl5" aria-label="Choose a matchup" value={me} onChange={(e) => { setWho(e.target.value); setSel(null); }}>
            {pairs.map((p) => { const a = p[0] === s.me || p[1] === s.me ? s.me : p[1]; return <option key={p[0] + p[1]} value={a}>{[p[1], p[0]].map((x) => (x === s.me ? "You" : teamName(s, x))).join(" v ")}</option>; })}
          </select></> : null}</div>
          <div className="big"><GxAnimNum131 key={i + "b" + opp} v={sb} /></div></div>, <div className="md5">{mid}</div>)}
    </div>
  );
  if (ph345 && (fin || !R)) {
    const has = fin && opp && (sa || sb);
    return (
      <div className="gx-bx225 gx-bx226 gx-hm345" data-gx="345">
        <section className="c5 sbd">
          {wk345(fin ? "Final" : up && n ? "Starts " + dayLabel(dates[0]) : "")}
          {has ? sb345((sa > sb ? "Won by " : sa < sb ? "Lost by " : "Tied") + (sa === sb ? "" : f1(Math.abs(sa - sb)))) : <div className="no5">{fin ? "No result saved for this week." : "The matchup for this week is not set yet."}</div>}
        </section>
        {fin && opp ? <section className="c5"><div className="fc gf252 fin259"><GxGraphWrap259 s={s} i={i} go={go345} me={me} flip={flip} cur={null} nmA={nmA} nmB={nmB} plain={me !== s.me} today={today} /></div></section> : null}
      </div>
    );
  }'''

GRAPH = r'''<div className="fc gf252"><GxGraphWrap259 s={s} i={i} go={(j) => { setPick(Math.max(0, Math.min(s.weeks.length - 1, j))); setSel(null); }} me={me} flip={flip} nmA={nmA} nmB={nmB} plain={!mineMu} today={today} cur={{ dates, today, DN, nmA, nmB, plain: !mineMu, onDay: showDay, A: dates.map((_, d) => (gxOn252(X, Y, d, st) ? (X.days[d] || {}).act || 0 : null)), B: dates.map((_, d) => (gxOn252(X, Y, d, st) ? (Y.days[d] || {}).act || 0 : null)), PA: dates.map((_, d) => exp(X, d)), PB: dates.map((_, d) => exp(Y, d)), NA: dates.map((_, d) => (st(d) === "f" ? 0 : (X.days[d] || {}).total || 0)), NB: dates.map((_, d) => (st(d) === "f" ? 0 : (Y.days[d] || {}).total || 0)) }} /></div>'''

PHONE = r'''  const fGraph345 = ''' + GRAPH + r''';
  if (ph345) {
    /* change 345: the phone page, in cards */
    const t0 = dDt === today, k0 = st(dI), live = ti >= 0 && Object.values((window.__LIVESC || {})[today] || {}).some((g) => g && g.s === "L");
    const cell = (a, b) => <div key={a}><small>{a}</small><b>{b == null ? "\u2013" : b}</b></div>;
    const col = (rows, L, nm, dim) => {
      const lv = rows.filter((x) => x.g.s === "L").length, pj = k0 === "f" ? exp(L, dI) : tProj(rows);
      return (
        <div className="min-w-0">
          <div className="tt5">
            <div className={"a5" + (dim ? " o5" : "")}><b className="ft232" data-fx="13" data-mn="11">{nm}</b><small>{rows.length + (rows.length === 1 ? " game" : " games") + (lv ? ", " + lv + " live" : "")}</small></div>
            <div className="n5"><b className={k0 === "p" ? "pj" : t0 && live ? "lv" : ""}>{gxNeg345(k0 === "p" ? pj : tSum(rows))}</b><small>{k0 === "p" ? "projected" : "proj " + gxNeg345(pj)}</small></div>
          </div>
          {rows.map(({ q, v, real, g }) => {
            const wait = !real && g.s !== "L" && k0 !== "f", gm = gameOf(q.t, dDt);
            return (
              <button key={q.id} type="button" className={"rw5" + (g.s === "L" ? " lv" : wait ? " up" : "")} onClick={() => openP(q)}>
                <span className="l5"><span>{lastN(q.n)}</span><small>{t0 && wait ? gameTime(gm).replace(":00", "") : gm ? (gm.h ? "v " : "@") + gm.o : ""}</small></span>
                <b className={real ? "" : "pj"}>{gxNeg345(v)}</b>
              </button>
            );
          })}
          {!rows.length ? <div className="no5">No games</div> : null}
        </div>
      );
    };
    const fDay5 = (
      <div className="fc">
        <div className="nv5"><button type="button" className="ar5" aria-label="Day before" disabled={dI <= 0} onPointerDown={(e) => e.stopPropagation()} onClick={nav(dI - 1)}>{"\u2039"}</button><span>{t0 ? "Today" : dayLabel(dDt)}</span><button type="button" className="ar5" aria-label="Day after" disabled={dI >= n - 1} onPointerDown={(e) => e.stopPropagation()} onClick={nav(dI + 1)}>{"\u203a"}</button></div>
        <div className="two5" ref={gxFit232}>{flip ? col(tB, Y, nmB, true) : null}{col(tA, X, nmA, false)}{flip ? null : col(tB, Y, nmB, true)}</div>
      </div>
    );
    const fWin5 = (
      <div className="fc">
        <div className="hd5">{over ? (sa >= sb ? "Won by " : "Lost by ") + f1(Math.abs(sa - sb)) : "Win chance after each day"}</div>
        {wHist.length ? <GxLine345 hist={wHist} days={fdays.map(DN)} /> : <div className="no5">Shows once the first day is over.</div>}
        <div className="fx5">
          {cell("If you add 10", over ? null : wpTxt(swing(10)))}{cell("If they add 10", over ? null : wpTxt(swing(-10)))}{cell("Spread", "\u00b1" + f1(sdNow))}
          {cell("Need a game", over || !leftA ? null : f1(perG))}{cell("Goalie starts left", two(gxGl252(X, "G", dates, st), gxGl252(Y, "G", dates, st)))}{cell("Bench with a game", two(X.wasted || 0, Y.wasted || 0))}
        </div>
      </div>
    );
    const nums = [
      ["Per game", gpA || gpB ? two(gpA ? f1(sa / gpA) : "\u2013", gpB ? f1(sb / gpB) : "\u2013") : null], ["Days won", done ? two(won, lost) : null], ["Best day", bA != null ? two(f1(A7[bA]), f1(B7[bB])) : null],
      ["Forwards", up ? null : two(f1(grpPts(SA, "F")), f1(grpPts(SB, "F")))], ["Defence", up ? null : two(f1(grpPts(SA, "D")), f1(grpPts(SB, "D")))], ["Goalies", up ? null : two(f1(grpPts(SA, "G")), f1(grpPts(SB, "G")))],
      ["Points left", two(f1(X.total), f1(Y.total))], ["Games left", two(leftA, leftB)], ["Vs projection", done ? two(sg(vsA), sg(vsB)) : null],
    ].filter((x) => !up || x[1] != null);
    const plan = cur && mineMu && !over;
    return (
      <div className="gx-bx225 gx-bx226 gx-hm345" data-gx="345">
        <section className={"c5 sbd" + (live ? " lv332" : "")}>
          {wk345(up ? "Starts " + dayLabel(dates[0]) : over ? "Final" : "Day " + Math.min(n, done + 1) + " of " + n)}
          {sb345(<GxRing v={wp} big plain={!mineMu} />)}
          <div className="shr">{flip ? <div style={{ flex: 1, background: "var(--track)" }}></div> : null}<div style={{ width: (sa + sb > 0 ? Math.max(4, Math.min(96, (sa / (sa + sb)) * 100)) : 50) + "%", background: "var(--accent)" }}></div>{flip ? null : <div style={{ flex: 1, background: "var(--track)" }}></div>}</div>
          <div className="pj5"><span>{f1(flip ? fb : fa) + (over ? " final" : " projected")}</span><span>{(fa >= fb ? "Ahead by " : "Behind by ") + f1(Math.abs(fa - fb))}</span><span>{f1(flip ? fa : fb) + (over ? " final" : " projected")}</span></div>
          <div className="dys">{dates.map((_, d) => dayCell(d))}</div>
          {mineMu && !plan ? <GxSay309 sa={sa} sb={sb} la={leftA} lb={leftB} over={over} up={up} ml={movesLeft(s, s.me, w)} /> : null}
        </section>
        {plan ? <GxTonight309 s={s} wk={wk} in345 /> : null}
        <section className="c5">
          <GxZm254>
            <div className="tb">{NAMES.map((t, j) => <button key={t} type="button" className={k === j ? "on" : ""} onClick={() => turn(j)}>{j ? t : t0 ? "Today" : DN(dI)}</button>)}</div>
            <div ref={stg} className="stg" data-gx="345b" onPointerDown={pDown} onPointerMove={pMove} onPointerUp={pUp} onPointerCancel={pUp}>
              <div ref={pr} className="pr">{fDay5}{fWin5}{fGraph345}{fPlayers}</div>
            </div>
          </GxZm254>
        </section>
        {plan ? <GxPlan332 ph flip={flip} s={s} w={w} X={X} sa={sa} sb={sb} fa={fa} fb={fb} leftA={leftA} leftB={leftB} up={up} openP={openP} dates={dates} today={today} gms={gms} st={st} DN={DN} /> : null}
        {cur && mineMu && over ? <section className="c5 gx-pl332 gx-pl345"><GxBp257 ph s={s} openP={openP} /></section> : null}
        <section className="c5"><div className="tl5">The week in numbers</div><div className="fx5">{nums.map((x) => cell(x[0], x[1]))}</div></section>
      </div>
    );
  }
'''

FIT = r'''  /* change 345: on the phone the box is as tall as the side facing you; the height slides with the turn */
  const fit345 = () => {
    const el = pr.current, box = stg.current;
    if (!ph345 || !el || !box || box.closest(".gx-zm254.on")) return;
    const f = el.children[k], h = f ? Math.ceil(f.offsetHeight) : 0;
    if (!h || h === box.__h345) return;
    box.style.transition = box.__h345 ? "" : "none"; box.__h345 = h; box.style.height = h + "px";
  };
  React.useLayoutEffect(() => { paint(ang.current, false); fit345(); });
  useEffect(() => {
    const f = ph345 && pr.current ? pr.current.children[k] : null;
    if (!f || !window.ResizeObserver) return undefined;
    const ro = new ResizeObserver(() => fit345()); ro.observe(f);
    return () => ro.disconnect();
  }, [ph345, k, R ? 1 : 0, i, me]);'''

# ---- Plan to win ----
PLAN = r'''  if (ph) return ( /* change 345 */
    <section className="c5 gx-pl332 gx-pl345" data-gx="345p">
      <div className="tl5">Plan to win</div>
      <ol>
        {steps.map((x) => (x.mv ? <GxMv341 key={x.k} m={x.mv} no={x.no} openP={openP} /> : (
          <li key={x.k} className={x.node ? "nd" : ""}>
            <span className="n">{x.no}</span>
            {x.node ? <div className="bd">{x.node}</div> : <button type="button" className="bd" onClick={() => x.p && openP(x.p)}><b>{x.t5 || x.t}</b><small>{x.s5 || x.sub}</small></button>}
            {x.k === "fix" ? <em>{x.v}</em> : null}
          </li>
        )))}
      </ol>
    </section>
  );
'''

PICK = r'''  if (ph) return ( /* change 345 */
    <div className="bp257 bp345" data-gx="257">
      <div className="bh5">
        <b>{(L ? L.nx : nx) ? "Best pickup for next week" : "Best pickup now"}</b>
        {n > 1 ? <span><button type="button" className="ar5" aria-label="Better option" disabled={ix <= 0} onClick={() => go(ix - 1)}>{"\u2039"}</button><span>{(ix + 1) + " of " + n}</span><button type="button" className="ar5" aria-label="Next option" disabled={ix >= n - 1} onClick={() => go(ix + 1)}>{"\u203a"}</button></span> : null}
      </div>
      {!L ? <div className="sk291" aria-label="Working it out"><i></i><span><b></b><em></em></span><u></u></div> : L.err ? <div className="no5">Could not work this out right now.</div> : !n ? <div className="no5">{L.stuck ? "Nobody to drop: all your players are marked keep." : L.nx ? "No pickup helps next week." : "No pickup is worth a move right now."}</div> : (
        <>
          <div key={"o" + ix} className={"pp5 gx-sl105 " + sl} onPointerDown={tDown} onPointerUp={tUp} onPointerCancel={() => (sw.current = null)}>
            <button type="button" aria-label={o.f.n} onClick={() => openP(o.f)}><GxFace p={o.f} size={36} /></button>
            <button type="button" className="t5" onClick={() => openP(o.f)}><b>{o.f.n}</b><small>{o.f.t + " \u00b7 " + o.f.p + " \u00b7 for " + lastN(o.d.n)}</small></button>
            <span className="v5"><b>{gxSg341(o.gain) + " points"}</b><small>{L.b == null || o.a == null ? "" : wpTxt(L.b) + " \u2192 " + wpTxt(o.a)}</small></span>
          </div>
          <div className="bt5">
            <button type="button" className="pi5" onClick={() => { if (!window.__QA) return; window.__QA.sim(o.f); window.__PICK_SIM = { add: o.f.id, drop: o.d.id }; }}>Simulate</button>
            <button type="button" className="pi5" onClick={openDrops}>{dl && dl.f === o.f.id ? "Close" : "Drop someone else"}<GxCv345 /></button>
          </div>
          {dl && dl.f === o.f.id ? (
            <div className="dl257">
              <div className="hd257">{"Drop for " + o.f.n}</div>
              {dl.rows.map((r) => (
                <button key={r.d.id} type="button" className={"r" + (r.d.id === o.d.id ? " on" : "")} onClick={() => pickDrop(r)}>
                  <GxFace p={r.d} size={24} />
                  <span className="nn"><b>{r.d.n}</b><small>{r.d.t + " \u00b7 " + r.d.p + " \u00b7 " + f1(gxPgAvg(r.d, s.blend)) + " pts/g"}</small></span>
                  <span className="n">{gxSg341(r.gain)}<small>pts wk</small></span>
                  <span className="n">{r.a == null ? "\u2013" : wpTxt(r.a)}<small>win</small></span>
                </button>
              ))}
            </div>
          ) : null}
        </>
      )}
    </div>
  );
'''

# ---- the alert ----
ALERT = r'''  if (ph345) { /* change 345: on the phone this is one slim card under the score, only when there is something to do */
    if (!v.out.length) return null;
    const at = (p) => { const g = gameOf(p.t, today); return g ? ", " + gameTime(g) : ""; };
    const say = (x) => (x.k === "empty" ? [x.t, x.sub]
      : x.k === "out" ? [lastN(x.p.n) + (x.stt === "INJURY_RESERVE" ? " is on IR" : x.stt === "SUSPENSION" ? " is suspended" : " is out"), "Should not be in your lineup tonight" + at(x.p)]
      : x.wait ? [lastN(x.p.n) + " should start", "Not confirmed yet" + at(x.p)]
      : [lastN(x.p.n) + " probably not starting", "In your lineup, " + Math.round(x.pct * 100) + "% to start" + at(x.p)]);
    return (
      <section className="c5 al5" data-gx="345a">
        {v.out.map((x, j) => { const t = say(x); return (
          <div key={j} className="r5">
            <i className={"do5" + (x.wait ? " q" : "")}></i>
            <button type="button" className="tx5" onClick={() => (x.p ? openP(x.p) : (window.location.hash = gxHash("moves", "adddrop")))}><b>{t[0]}</b><small>{t[1]}</small></button>
            {x.act ? <button type="button" className="pi5" onClick={() => (window.location.hash = gxHash("moves", "adddrop"))}>{x.act}</button>
              : sw345 && !x.wait ? <button type="button" className="pi5" onClick={() => window.dispatchEvent(new CustomEvent("gx-sw345", { detail: String(x.p.id).replace(/^e/, "") }))}>Swap</button> : null}
          </div>
        ); })}
      </section>
    );
  }
'''

# ---- your team ----
TEAM = r'''  if (ph345) { /* change 345: one card for your team on the phone */
    const rk5 = { Forwards: g.F, Defence: g.D, Goalies: g.G };
    return (
      <div className="gx-pn gx-tm345" data-gx="345t">
        <GxStr289 s={s} head />
        <div className="ct5"><GxRng345 /><GxSwap327 P={{ s }} pill /></div>
        <div className="gx-sc99" onScroll={(e) => e.currentTarget.classList.toggle("sd5", e.currentTarget.scrollLeft > 1)}>
          {groups.map(([title, list]) => (
            <div key={title}>
              <div className="gx-ro gx-roh">
                <span></span><span className="gt5"><b>{title}</b>{rk5[title] ? <i>{ordN(rk5[title]) + " of " + T.rows.length}</i> : null}</span><span>Today</span><span className="n">Pts</span>
                {HB("l5", "Last 5", "m-hide")}
                {HB("mu", "Matchup")}{HB("left", "Left")}{HB("next", "Next wk", "m-hide")}<GxHB108 k="Avg" /><GxHB108 k="Exp" l="Expected" /><GxHB108 k="Rank" /><GxSH106 mode={title === "Goalies" ? "go" : "sk"} />
              </div>
              {gxSort108(list, s).map(row)}
            </div>
          ))}
        </div>
      </div>
    );
  }
'''

LINE_SUB = r'''    const sub = [roleTxt(p), nextGame(p)].filter(Boolean).join(" \u00b7 ");
    return (
      <div key={p.id} className="gx-ro">
        <div className="gx-fc99"><GxFace p={p} size={26} /></div>
        <div className="min-w-0">
          <div className="truncate"><PN p={p} className="" />'''


def change(t):
    t = lit(t, "345: styles", "</style>", NEW_CSS, "change 345 (install.py)")
    t = lit(t, "345: helpers", ROOT, HELP + ROOT, "const GxCv345")
    # the Roster box
    t = lit(t, "345: phone switch", 'NAMES = ["Day", "Win", "Graph", "Players"]; /* change 252 */',
            'NAMES = ["Day", "Win", "Graph", "Players"]; /* change 252 */\n  const ph345 = gxUsePhone343(); /* change 345 */', "const ph345 = gxUsePhone343(); /* change 345 */\n  const [pick, setPick]")
    t = lit(t, "345: box height", "  React.useLayoutEffect(() => { paint(ang.current, false); });", FIT, "const fit345 = ")
    t = lit(t, "345: repaint only on a new width", "const ro = new ResizeObserver(() => paint(ang.current, false)); ro.observe(box);",
            "const ro = new ResizeObserver(() => { if (box.__w345 === box.clientWidth) return; box.__w345 = box.clientWidth; paint(ang.current, false); }); ro.observe(box); /* 345: not while only the height slides */", "box.__w345 = box.clientWidth")
    t = lit(t, "345: box watcher", "}, [full, R ? 1 : 0]);", "}, [full, R ? 1 : 0, ph345]);", "}, [full, R ? 1 : 0, ph345]);")
    t = lit(t, "345: score card, past weeks", "  const flip = gxFlip338(w, me, opp); /* change 338: true = you are the home team, so you go on the right */",
            "  const flip = gxFlip338(w, me, opp); /* change 338: true = you are the home team, so you go on the right */" + AFTER_FLIP, "const go345 = ")
    t = lit(t, "345: graph side, one copy", "{fToday}{fWin}" + GRAPH + "{fPlayers}", "{fToday}{fWin}{fGraph345}{fPlayers}", "{fToday}{fWin}{fGraph345}{fPlayers}")
    t = lit(t, "345: phone page", '  return (\n    <div className={cls}>\n      {head}\n      <div className="lay">', PHONE + '  return (\n    <div className={cls}>\n      {head}\n      <div className="lay">', 'data-gx="345b"')
    t = lit(t, "345: smallest size for a long team name", 'n.style.fontSize = Math.max(8, (k < 1', 'n.style.fontSize = Math.max(+n.dataset.mn || 8, (k < 1', "Math.max(+n.dataset.mn || 8, (k < 1")
    # Plan to win and Best pickup
    t = lit(t, "345: plan takes the phone look", "gms, st, DN }) {", "gms, st, DN, ph }) {", "gms, st, DN, ph }) {")
    t = lit(t, "345: pickup inside the plan", "node: <GxBp257 s={s} openP={openP} onPick={setPk341} /> };", "node: <GxBp257 ph={ph} s={s} openP={openP} onPick={setPk341} /> };", "<GxBp257 ph={ph} s={s}")
    t = lit(t, "345: pace, short", 'steps.push({ k: "pace", t: "Average " + f1(need) + " a game", sub:',
            'steps.push({ k: "pace", t5: "Average " + f1(need) + " a game to pass them", s5: leftA + " game" + (leftA === 1 ? "" : "s") + " left. Your lineup is projected for " + f1(X.total / leftA) + ".", t: "Average " + f1(need) + " a game", sub:', "t5: \"Average \"")
    t = lit(t, "345: games gap, short", 'steps.push({ k: "gm", t: "Close the games gap", sub:',
            'steps.push({ k: "gm", s5: "They have " + gap + " more left." + (low.length ? " Your lightest day" + (low.length > 1 ? "s are " : " is ") + low.map(DN).join(" and ") + "." : ""), t: "Close the games gap", sub:', "s5: \"They have \"")
    t = lit(t, "345: plan card", '  return (\n    <div className="gx-pl332" data-gx="332">', PLAN + '  return (\n    <div className="gx-pl332" data-gx="332">', 'data-gx="345p"')
    t = lit(t, "345: pickup takes the phone look", "function GxBp257({ s, openP, onPick }) {", "function GxBp257({ s, openP, onPick, ph }) {", "onPick, ph }) {")
    t = lit(t, "345: pickup card", '  return (\n    <div className="bp230 bp257" data-gx="257">', PICK + '  return (\n    <div className="bp230 bp257" data-gx="257">', "bp257 bp345")
    # the alert
    t = lit(t, "345: alert on the phone", "function GxTonight309({ s, wk }) {\n  const today = todayISO(), gen = (window.ESPN_DATA || {}).generated;",
            "function GxTonight309({ s, wk, in345 }) {\n  const today = todayISO(), gen = (window.ESPN_DATA || {}).generated;\n  const ph345 = gxUsePhone343(), ap345 = gxUseAp(); /* change 345 */\n"
            "  const sw345 = useMemo(() => { try { return !!in345 && gxApMode(ap345) === \"on\" && s.me === gxReal241() && gxSwapDay327(s, today) === today; } catch (e) { return false; } }, [in345, ap345, s.players, today, gen]);",
            "const sw345 = useMemo")
    t = lit(t, "345: alert, status kept", '" \\u00b7 keep him out of your lineup", tag: when(p) })', '" \\u00b7 keep him out of your lineup", tag: when(p), stt })', "tag: when(p), stt })")
    t = lit(t, "345: alert, chance kept", '"%)", tag: when(p) })', '"%)", tag: when(p), pct: g.v })', "tag: when(p), pct: g.v })")
    t = lit(t, "345: alert, waiting kept", 'sub: "Expected to start, not confirmed yet", tag: when(p) })', 'sub: "Expected to start, not confirmed yet", tag: when(p), wait: true })', "tag: when(p), wait: true })")
    t = lit(t, "345: one alert on the phone", "  if (!v) return null;\n  const openP = (p) => { if (p && window.__NAV) window.__NAV.player(byIdP(s, p.id) || p); };",
            "  if (!v || ph345 === !in345) return null; /* 345: the phone shows it under the score, the laptop below the box */\n  const openP = (p) => { if (p && window.__NAV) window.__NAV.player(byIdP(s, p.id) || p); };\n" + ALERT.rstrip("\n"), "ph345 === !in345")
    # your team
    t = lit(t, "345: player name, short form", "const PN = ({ p, className }) => (", "const PN = ({ p, className, lab }) => (", "className, lab }) => (")
    t = lit(t, "345: player name, shown", "window.__NAV.player(p); }}>{p.n}</a>", "window.__NAV.player(p); }}>{lab || p.n}</a>", "{lab || p.n}</a>")
    t = lit(t, "345: team card switch", "function MyTeam({ s, setS, wk, go }) {\n  gxUseSort108(); /* gx109 */", "function MyTeam({ s, setS, wk, go }) {\n  gxUseSort108(); /* gx109 */\n  const ph345 = gxUsePhone343(); /* change 345 */", "/* gx109 */\n  const ph345 = gxUsePhone343();")
    t = lit(t, "345: bigger photo on the phone", LINE_SUB, LINE_SUB.replace("size={26}", "size={ph345 ? 36 : 26}").replace('<PN p={p} className="" />', '<PN p={p} className="" lab={ph345 ? gxNm345(p.n) : null} />'), "lab={ph345 ? gxNm345(p.n) : null}")
    t = lit(t, "345: team card", '  return (\n    <div className="space-y-3">\n      <GxStr289 s={s} />{/* change 289 */}', TEAM + '  return (\n    <div className="space-y-3">\n      <GxStr289 s={s} />{/* change 289 */}', 'data-gx="345t"')
    t = lit(t, "345: strength in the team card", "function GxStr289({ s }) {", "function GxStr289({ s, head }) {", "function GxStr289({ s, head }) {")
    t = lit(t, "345: team card title without data", "  if (!me) return null;\n", "  if (!me) return head ? <div className=\"tl5\">Your team</div> : null;\n", "if (!me) return head ?")
    t = lit(t, "345: strength button", '      <button type="button" className="gx-sr289" data-gx="289s" onClick={() => setOpen(true)}>',
            '      {head ? (\n        <button type="button" className="th5" data-gx="345s" onClick={() => setOpen(true)}>\n          <span><b className="tl5">Your team</b><small>{"Strength " + f1(me.strength) + " a week"}</small></span>\n          <span className="rk5"><b>{ordN(i + 1)}</b>{"of " + rows.length}<i>{"\\u203a"}</i></span>\n        </button>\n      ) : (\n      <button type="button" className="gx-sr289" data-gx="289s" onClick={() => setOpen(true)}>', 'data-gx="345s"')
    t = lit(t, "345: strength button, end", '        <span className="sec-chev shut" style={{ margin: "0 4px 0 0" }}></span>\n      </button>\n      {open ? ReactDOM.createPortal(\n        <div className={"gx-sx289 fixed',
            '        <span className="sec-chev shut" style={{ margin: "0 4px 0 0" }}></span>\n      </button>\n      )}\n      {open ? ReactDOM.createPortal(\n        <div className={"gx-sx289 fixed', '</button>\n      )}\n      {open ? ReactDOM.createPortal(\n        <div className={"gx-sx289')
    # Swap players
    t = lit(t, "345: swap strip only on the laptop", "<GxSwap327 P={P} />{/* change 327 */}", "{ph345 ? null : <GxSwap327 P={P} />}{/* change 327; 345: on the phone it sits in the team card */}", "{ph345 ? null : <GxSwap327 P={P} />}")
    t = lit(t, "345: swap strip switch", "function GxRosterView239({ P }) {", "function GxRosterView239({ P }) {\n  const ph345 = gxUsePhone343();", "function GxRosterView239({ P }) {\n  const ph345")
    t = lit(t, "345: swap as a button", "function GxSwap327({ P }) {", "function GxSwap327({ P, pill }) {", "function GxSwap327({ P, pill }) {")
    t = lit(t, "345: swap opened from the alert", '  if (gxApMode(ap) !== "on" || !window.ESPN_DATA || s.me !== gxReal241() || !dt || !D) return null;',
            '  const d345 = React.useRef(null); d345.current = D; /* change 345: the alert card opens this with its player picked */\n'
            '  useEffect(() => { const h = (e) => { const r = d345.current && d345.current.by[e.detail]; setOpen(true); if (r && r.on && !r.lock) setPick(String(e.detail)); }; window.addEventListener("gx-sw345", h); return () => window.removeEventListener("gx-sw345", h); }, []);\n'
            '  if (gxApMode(ap) !== "on" || !window.ESPN_DATA || s.me !== gxReal241() || !dt || !D) return null;', 'window.addEventListener("gx-sw345", h)')
    t = lit(t, "345: swap button", '      <button type="button" className="gx-gp291 gx-sw327" data-gx="327" onClick={() => setOpen(true)}>',
            '      {pill ? <><button type="button" className="pi5" data-gx="345w" onClick={() => setOpen(true)}>Swap players</button>{D.holds.length ? <div className="hl5">{D.holds.map((h) => "Start " + nm(h.in) + ", sit " + nm(h.out)).join(" \\u00b7 ")}</div> : null}</> : (\n      <button type="button" className="gx-gp291 gx-sw327" data-gx="327" onClick={() => setOpen(true)}>', 'data-gx="345w"')
    end = '        <span className="sec-chev shut" style={{ margin: "0 2px 0 0" }}></span>\n      </button>\n@      {open ? ReactDOM.createPortal(\n        <div className={"gx-sx289 fixed inset-0" + (out ? " out" : "")} onClick={close}>\n          <div className="pn gx-sw327s"'
    t = lit(t, "345: swap button, end", end.replace("@", ""), end.replace("@", "      )}\n"), end.replace("@", "      )}\n"))
    return t


edit(APP, change)
