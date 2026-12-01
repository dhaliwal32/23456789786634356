# changes/328-group-line-alerts.py - when several players move lines in the same read, one phone alert lists them all instead of one alert per player (injury watch alerts stay separate)

# ---------- gm_lines.py ----------
GL_LOOP_OLD = '''    urgent_n = 0
    for c in sorted(pending, key=lambda c: (c["who"] != "mine", c["at"])):
        a121 = alert_for(c)
        urgent = bool(a121)
        if a121:
            gm_notify.add(c["id"], a121[0], a121[1], "mine", urgent=True, tags="")
        c["alerted"] = True
        urgent_n += 1 if urgent else 0
'''
GL_LOOP_NEW = '''    urgent_n = 0
    group328 = []  # change 328: line moves found in the same read go out as one alert
    for c in sorted(pending, key=lambda c: (c["who"] != "mine", c["at"])):
        a121 = alert_for(c)
        urgent = bool(a121)
        if a121 and c.get("who") != "watch":
            group328.append((c, a121))
        elif a121:
            gm_notify.add(c["id"], a121[0], a121[1], "mine", urgent=True, tags="")
        c["alerted"] = True
        urgent_n += 1 if urgent else 0
    if group328:
        key, title, text = group_alert328(group328)
        gm_notify.add(key, title, text, "mine", urgent=True, tags="")
'''

GL_HELP_OLD = '''def send_alerts(state, now):
'''
GL_HELP_NEW = '''def group_alert328(items):
    """change 328: one alert for every line move found in the same read. items = [(change, (title, text))]"""
    if len(items) == 1:
        c, a = items[0]
        return c["id"], a[0], a[1]
    teams = {}
    for c, a in items:
        last = str(c.get("name") or "").split()[-1] if c.get("name") else ""
        names = teams.setdefault(str(c.get("team") or ""), [])
        if last and last not in names:
            names.append(last)

    def short(ns):
        return ", ".join(ns[:4]) + (f" +{len(ns) - 4} more" if len(ns) > 4 else "")

    if len(teams) == 1:
        t, ns = next(iter(teams.items()))
        text = f"{t} line shuffle: {short(ns)}"
    else:
        text = "Line shuffles: " + "; ".join(f"{t} ({short(ns)})" for t, ns in teams.items())
    key = "group328|" + "|".join(sorted(str(c["id"]) for c, a in items))
    return key, "Fantasy GM", text


def send_alerts(state, now):
'''


def lines(t):
    t = lit(t, "328: group helper", GL_HELP_OLD, GL_HELP_NEW, "def group_alert328(")
    t = lit(t, "328: one alert per read", GL_LOOP_OLD, GL_LOOP_NEW, "group328 = []")
    return t


edit("gm_lines.py", lines)
