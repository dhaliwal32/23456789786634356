# changes/338-roster-box-espn-sides.py - the box on the Roster page puts the teams on the same sides as Matchup and ESPN (away left, home right); your own numbers stay the bold ones; picking another matchup or week shows the right score at once

NEW_CSS = r'''  /* change 338 (install.py): Roster page box in ESPN's order: away left or on top, home right or below */
  .gx-bx225 .dy small + i { margin-top: 2px; }
  .gx-bx225 .dy i + b { margin-top: 0; }
</style>'''

HELPERS = r'''// ---------- change 338: ESPN's sides in the Roster page box (install.py) ----------
// true when the team the box is about (you) is at home this week: ESPN and Matchup put the home team on the right
function gxFlip338(wk, me, opp) { return !!opp && gxSides316(wk || {}, me, opp)[0][0] !== me; }
// both teams on their sides with the middle part between them; each is told the extra class for the right-hand place
function gxLr338(flip, mine, theirs, mid) { return <>{(flip ? theirs : mine)("")}{mid}{(flip ? mine : theirs)(" text-right")}</>; }
'''

TRACK = '<div style={{ flex: 1, background: "var(--track)" }}></div>'


def change(t):
    t = lit(t, "338: styles", "</style>", NEW_CSS, "change 338 (install.py)")
    t = lit(t, "338: helpers", ROOT, HELPERS + ROOT, "change 338: ESPN's sides in the Roster page box")

    # which matchup is shown: another matchup is always read from the team on the left
    t = lit(t, "338: chosen matchup",
            "const me = who && (w.pairs || []).some((p) => p[0] === who || p[1] === who) ? who : s.me;",
            "const pr338 = who ? (w.pairs || []).find((p) => p[0] && p[1] && (p[0] === who || p[1] === who)) : null; /* change 338 */\n  const me = pr338 && pr338[0] !== s.me && pr338[1] !== s.me ? pr338[1] : s.me;",
            "const pr338 = who ?")
    t = lit(t, "338: matchup list",
            '{pairs.map((p) => { const a = p[0] === s.me || p[1] === s.me ? s.me : p[0], b = a === p[0] ? p[1] : p[0]; return <option key={a + b} value={a}>{(a === s.me ? "You" : teamName(s, a)) + " v " + teamName(s, b)}</option>; })}',
            '{pairs.map((p) => { const a = p[0] === s.me || p[1] === s.me ? s.me : p[1]; return <option key={p[0] + p[1]} value={a}>{[p[1], p[0]].map((x) => (x === s.me ? "You" : teamName(s, x))).join(" v ")}</option>; })}{/* change 338: away v home */}',
            "change 338: away v home")

    t = lit(t, "338: which side you are on",
            'const nmA = me === s.me ? "You" : teamName(s, me), nmB = opp ? teamName(s, opp) : "";',
            'const nmA = me === s.me ? "You" : teamName(s, me), nmB = opp ? teamName(s, opp) : "";\n  const flip = gxFlip338(w, me, opp); /* change 338: true = you are the home team, so you go on the right */',
            "const flip = gxFlip338(w, me, opp);")

    # a finished week
    t = lit(t, "338: finished week",
            '<div className="sc" ref={gxFit232}><div className="min-w-0"><div className="text-sm font-semibold ft232" data-fx="14">{nmA}</div><div className="bg">{f1(sa)}</div></div><div></div><div className="min-w-0 r"><div className="text-sm text-slate-500 ft232" data-fx="14">{nmB}</div><div className="bg" style={{ color: "var(--ink2)" }}>{f1(sb)}</div></div></div>',
            '<div className="sc" ref={gxFit232}>{gxLr338(flip,\n              (c) => <div className={"min-w-0" + c}><div className="text-sm font-semibold ft232" data-fx="14">{nmA}</div><div className="bg">{f1(sa)}</div></div>,\n              (c) => <div className={"min-w-0" + c}><div className="text-sm text-slate-500 ft232" data-fx="14">{nmB}</div><div className="bg" style={{ color: "var(--ink2)" }}>{f1(sb)}</div></div>, <div></div>)}</div>',
            '<div className="sc" ref={gxFit232}>{gxLr338(flip,')

    # the board: names, scores, bar and the line under it
    # (the keys: picking another matchup or week shows its score right away; it kept the last team's score for 20 seconds when the new one was lower)
    t = lit(t, "338: board",
            '''        <div className="min-w-0"><div className="text-sm font-semibold ft232" data-fx="14">{mineMu ? teamName(s, s.me) : nmA}</div><div className="big"><GxAnimNum131 v={sa} /></div></div>
        <div style={{ display: "flex", justifyContent: "center" }}><GxRing v={wp} big plain={!mineMu} /></div>
        <div className="min-w-0 text-right"><div className="text-sm text-slate-500 ft232" data-fx="14">{nmB}</div><div className="big" style={{ color: "var(--ink2)" }}><GxAnimNum131 v={sb} /></div></div>
''',
            '''        {gxLr338(flip,
          (c) => <div className={"min-w-0" + c}><div className="text-sm font-semibold ft232" data-fx="14">{mineMu ? teamName(s, s.me) : nmA}</div><div className="big"><GxAnimNum131 key={i + "a" + me} v={sa} /></div></div>,
          (c) => <div className={"min-w-0" + c}><div className="text-sm text-slate-500 ft232" data-fx="14">{nmB}</div><div className="big" style={{ color: "var(--ink2)" }}><GxAnimNum131 key={i + "b" + opp} v={sb} /></div></div>,
          <div style={{ display: "flex", justifyContent: "center" }}><GxRing v={wp} big plain={!mineMu} /></div>)}
''',
            "        {gxLr338(flip,\n          (c) =>")
    t = lit(t, "338: share bar",
            '<div className="shr"><div style={{ width: (sa + sb > 0 ? Math.max(4, Math.min(96, (sa / (sa + sb)) * 100)) : 50) + "%", background: "var(--accent)" }}></div>' + TRACK + '</div>',
            '<div className="shr">{flip ? ' + TRACK + ' : null}<div style={{ width: (sa + sb > 0 ? Math.max(4, Math.min(96, (sa / (sa + sb)) * 100)) : 50) + "%", background: "var(--accent)" }}></div>{flip ? null : ' + TRACK + '}</div>',
            '<div className="shr">{flip ?')
    t = lit(t, "338: projected line",
            '<span>{(over ? "Final " : "Projected ") + f1(fa)}</span><span style={{ margin: "0 auto" }}>{(fa >= fb ? "Ahead by " : "Behind by ") + f1(Math.abs(fa - fb))}</span><span>{f1(fb)}</span>',
            '<span>{(over ? "Final " : "Projected ") + f1(flip ? fb : fa)}</span><span style={{ margin: "0 auto" }}>{(fa >= fb ? "Ahead by " : "Behind by ") + f1(Math.abs(fa - fb))}</span><span>{f1(flip ? fa : fb)}</span>',
            "f1(flip ? fb : fa)")

    # the small numbers: "theirs v yours"
    t = lit(t, "338: a v b",
            'const two = (a, b) => <>{a}<i>{" v " + b}</i></>;',
            'const two = (a, b) => (flip ? <><i>{b + " v "}</i>{a}</> : <>{a}<i>{" v " + b}</i></>);\n  const dy338 = (d) => (flip ? <><small>{DN(d)}</small><i>{f1(B7[d])}</i><b>{f1(A7[d])}</b></> : <><small>{DN(d)}</small><b>{f1(A7[d])}</b><i>{f1(B7[d])}</i></>); /* change 338 */',
            "const dy338 = (d) =>")
    t = lit(t, "338: day tiles",
            "      <small>{DN(d)}</small><b>{f1(A7[d])}</b><i>{f1(B7[d])}</i>\n    </button>",
            "      {dy338(d)}\n    </button>",
            "      {dy338(d)}\n    </button>")
    t = lit(t, "338: day tiles on the Win side",
            "onClick={() => showDay(d)}><small>{DN(d)}</small><b>{f1(A7[d])}</b><i>{f1(B7[d])}</i></button>",
            "onClick={() => showDay(d)}>{dy338(d)}</button>",
            "onClick={() => showDay(d)}>{dy338(d)}</button>")

    # the Day and Players sides
    t = lit(t, "338: lineup games",
            '"Lineup games " + tA.length + " v " + tB.length',
            '"Lineup games " + (flip ? tB : tA).length + " v " + (flip ? tA : tB).length',
            '"Lineup games " + (flip ? tB : tA).length')
    t = lit(t, "338: day columns",
            "{tCol(tA, nmA, false)}{tCol(tB, nmB, true)}",
            "{flip ? tCol(tB, nmB, true) : null}{tCol(tA, nmA, false)}{flip ? null : tCol(tB, nmB, true)}",
            "{flip ? tCol(tB, nmB, true) : null}")
    t = lit(t, "338: player columns",
            "{pCol(SA, nmA, false)}{pCol(SB, nmB, true)}",
            "{flip ? pCol(SB, nmB, true) : null}{pCol(SA, nmA, false)}{flip ? null : pCol(SB, nmB, true)}",
            "{flip ? pCol(SB, nmB, true) : null}")

    # the plan's "games left" number
    t = lit(t, "338: plan gets the side", "<GxPlan332 s={s} w={w} X={X}", "<GxPlan332 flip={flip} s={s} w={w} X={X}", "<GxPlan332 flip={flip}")
    t = lit(t, "338: plan uses the side", "function GxPlan332({ s, w, X,", "function GxPlan332({ flip, s, w, X,", "function GxPlan332({ flip,")
    t = lit(t, "338: plan games", 'v: leftA + " v " + leftB });', 'v: flip ? leftB + " v " + leftA : leftA + " v " + leftB });', 'v: flip ? leftB + " v " + leftA')

    # the Graph side: names above and numbers below in the same order
    t = lit(t, "338: graph, finished week", "me={me} cur={null} nmA={nmA}", "me={me} flip={flip} cur={null} nmA={nmA}", "me={me} flip={flip} cur={null}")
    t = lit(t, "338: graph, this week", "me={me} nmA={nmA} nmB={nmB} plain={!mineMu} today={today} cur={{", "me={me} flip={flip} nmA={nmA} nmB={nmB} plain={!mineMu} today={today} cur={{", "me={me} flip={flip} nmA={nmA}")
    t = lit(t, "338: graph wrapper", "function GxGraphWrap259({ s, i, go, me, cur, nmA, nmB, plain, today }) {", "function GxGraphWrap259({ s, i, go, me, flip, cur, nmA, nmB, plain, today }) {", "function GxGraphWrap259({ s, i, go, me, flip,")
    t = lit(t, "338: graph season", '<GxGraph252 key="sea" dates={L}', '<GxGraph252 key="sea" flip={flip} dates={L}', '<GxGraph252 key="sea" flip={flip}')
    t = lit(t, "338: graph current", '<GxGraph252 key={"c" + i} {...cur} />', '<GxGraph252 key={"c" + i} flip={flip} {...cur} />', '<GxGraph252 key={"c" + i} flip={flip}')
    t = lit(t, "338: graph past", '<GxGraph252 key={"p" + i} dates={ds}', '<GxGraph252 key={"p" + i} flip={flip} dates={ds}', '<GxGraph252 key={"p" + i} flip={flip}')
    t = lit(t, "338: graph takes the side", "nmA, nmB, plain, onDay, lab, sub, tag, res }", "nmA, nmB, plain, onDay, lab, sub, tag, res, flip }", "tag, res, flip }")
    a = '<span><i style={{ background: cA, opacity: 0.55 }}></i><span className="truncate">{nmA}</span></span>'
    b = '<span><i style={{ background: cB, opacity: 0.45 }}></i><span className="truncate">{nmB}</span></span>'
    t = lit(t, "338: graph names", "        " + a + "\n        " + b + "\n", "        {flip ? " + b + " : null}\n        " + a + "\n        {flip ? null : " + b + "}\n", "        {flip ? " + b)
    t = lit(t, "338: graph numbers", '        {cell(nmA, aR, aP, aN, "")}\n        {cell(nmB, bR, bP, bN, "op")}\n', '        {flip ? cell(nmB, bR, bP, bN, "op") : null}\n        {cell(nmA, aR, aP, aN, "")}\n        {flip ? null : cell(nmB, bR, bP, bN, "op")}\n', '{flip ? cell(nmB, bR, bP, bN, "op") : null}')
    return t


edit(APP, change)
