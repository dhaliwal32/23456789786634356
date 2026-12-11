# changes/336-plan-wording.py - Roster box plan: when the score now and the projection disagree (tied or behind now but projected to win, or ahead now but projected to lose), the first line adds "Projected to win by X." and the pace step says "Stay on pace" instead of "Hold your lead" unless you really lead


def change(t):
    t = lit(t, "336: lead line",
            'const say = up ? "Your week hasn\'t started yet." : Math.abs(lead) < 0.05 ? "You\'re tied right now." : (lead > 0 ? "You lead by " : "You trail by ") + f1(Math.abs(lead)) + " right now.";',
            'const say = (up ? "Your week hasn\'t started yet." : Math.abs(lead) < 0.05 ? "You\'re tied right now." : (lead > 0 ? "You lead by " : "You trail by ") + f1(Math.abs(lead)) + " right now.") + (!up && Math.abs(m) >= 0.05 && (lead > 0.05) !== (m > 0) ? (m > 0 ? " Projected to win by " : " Projected to lose by ") + f1(Math.abs(m)) + "." : ""); /* 336 */',
            '" Projected to win by "')
    t = lit(t, "336: pace title",
            'steps.push({ k: "pace", t: "Hold your lead", sub:',
            'steps.push({ k: "pace", t: lead > 0.05 ? "Hold your lead" : "Stay on pace", sub:',
            '"Hold your lead" : "Stay on pace"')
    return t


edit(APP, change)
