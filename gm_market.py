"""
gm_market.py - today's expected points for forwards and defencemen: the market lines mixed with the app's own model (change 346)

ai_engine.py calls run() on every sync, before it saves the day's predictions. For each NHL game of the day that has not
started it reads ESPN's open player lines (free, no key), turns each line into an expected count (goals, assists, shots,
power play points, blocks) and mixes that with the app model's own number for the same stat: 70% line, 30% app. A stat
without a line is the app's own number. A player without a goal line is not in the file, so the app shows its own number.
How it was tested: docs/notes/change-346-market-mix.md

Writes expected-today.json, read by the app (gxMix346) and by ai_engine.py. Only expected counts and points are saved,
never a price. A player's numbers are locked when his game starts. Nothing here can stop a sync: with no file, or an old
one, everything works as it did before.

  python gm_market.py             run once now (the sync does this through ai_engine.py); needs espn-data.js
  python gm_market.py --selftest  offline tests

The feed: "Total ..." stats come as two rows per player, over first and then under. "Anytime Goalscorer" and "Powerplay
Points Milestones" (1+) are one row. Player lines show up on game day and stop at puck drop. The feed's lastUpdated
stamps run about 3 hours ahead of the real time, so this file never uses them: it only reads games that have not started.
"""
import gzip
import json
import math
import os
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "expected-today.json"
UTC = timezone.utc
ET = ZoneInfo("America/New_York")
BOARD = "https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/scoreboard?limit=50&dates=%s"
LINES = ("https://sports.core.api.espn.com/v2/sports/hockey/leagues/nhl/events/%s/competitions/%s"
         "/odds/100/propBets?lang=en&region=us&limit=1000")

SK = {"G": 6, "A": 4, "SOG": 1, "PPP": 2, "BLK": 1, "PM": 2, "HIT": 0.1, "SHP": 3}  # league scoring, same as ai_engine.SK
ORDER = ("G", "A", "SOG", "PPP", "BLK", "PM", "HIT", "SHP")  # the order in the file; the first five can have a line
SHARE = 0.7          # how much of a stat comes from its line, the rest is the app's own number
# expected count = exp(a + b * log(what the line says)), learned on every game from Sep 29 to Dec 31 2026
FIT = {"F": {"G": (-0.124, 1.021), "A": (0.097, 1.207), "SOG": (0.001, 0.99), "PPP": (-0.133, 1.133), "BLK": (0.0, 1.0)},
       "D": {"G": (-0.031, 1.058), "A": (0.001, 1.095), "SOG": (0.014, 1.015), "PPP": (-0.213, 0.975), "BLK": (-0.035, 0.984)}}
LIMIT = {"G": (0.01, 1.2), "A": (0.03, 1.8), "SOG": (0.3, 6.5), "PPP": (0.03, 1.1), "BLK": (0.3, 4.5)}  # outside this a line is a mistake
MAX_GAP = 4.0        # the mix was never further than 3.3 points from the app in 21,000 games; further is a mistake
SMALL = 0.05         # a smaller move than this is not worth a new number
EVERY_MIN = 28       # read a game's lines again after this many minutes
CLOSE_MIN = 80       # and on every sync in the last stretch before it starts
BUDGET_S = 45        # start no new download after this many seconds


def iso(t):
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%MZ")


def when(s):
    try:
        t = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return t if t.tzinfo else t.replace(tzinfo=UTC)
    except ValueError:
        return None


def get(url, tries=2):
    for k in range(tries):
        try:
            q = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json",
                                                     "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(q, timeout=12) as r:
                b = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    b = gzip.decompress(b)
            return json.loads(b.decode("utf-8"))
        except Exception:
            if k + 1 < tries:
                time.sleep(1.5)
    return None


def chance(x):
    """'+150' -> 0.4, '-200' -> 0.667"""
    x = str(x if x is not None else "").strip().upper()
    if x == "EVEN":
        return 0.5
    try:
        v = float(x.replace("+", ""))
    except ValueError:
        return None
    if not math.isfinite(v) or abs(v) < 100:
        return None
    return 100 / (v + 100) if v > 0 else -v / (100 - v)


def mean_for(p, k):
    """the average count that gives a chance p of k or more"""
    p = min(0.995, max(0.002, p))
    lo, hi = 1e-4, 60.0
    for _ in range(50):
        m = (lo + hi) / 2
        t = s = math.exp(-m)
        for i in range(1, k):
            t *= m / i
            s += t
        if 1 - s < p:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def says(items):
    """what the lines say: athlete id -> {stat: average count}"""
    by = {}
    for x in items or []:
        name = (x.get("type") or {}).get("name") or ""
        who = ((x.get("athlete") or {}).get("$ref") or "").split("/athletes/")[-1].split("?")[0]
        if not who.isdigit():
            continue
        o = x.get("odds") or {}
        by.setdefault(who, {}).setdefault(name, []).append(((o.get("total") or {}).get("value"), (o.get("american") or {}).get("value")))
    out = {}
    for who, d in by.items():
        r = {}
        for name, k in (("Total Assists", "A"), ("Total Shots on Goal", "SOG"), ("Total Blocked Shots", "BLK")):
            q = d.get(name) or []
            if len(q) < 2:
                continue
            over, under = chance(q[0][1]), chance(q[1][1])
            try:
                n, n2 = float(q[0][0]), float(q[1][0])
            except (TypeError, ValueError):
                continue
            if over is None or under is None or n != n2 or not 0 <= n < 20:
                continue
            r[k] = mean_for(over / (over + under), int(math.floor(n)) + 1)
        q = d.get("Anytime Goalscorer") or []
        p = chance(q[0][1]) if q else None
        if p:
            r["G"] = -math.log(1 - min(0.97, p))
        for n, price in d.get("Powerplay Points Milestones") or []:
            p = chance(price) if str(n) in ("1+", "1", "1.0", "0.5") else None
            if p:
                r["PPP"] = -math.log(1 - min(0.97, p))
                break
        if r:
            out[who] = r
    return out


def mix(line, pos, app):
    """[points, G, A, SOG, PPP, BLK, PM, HIT, SHP, which stats have a line] or None when the app's own number should stay"""
    if "G" not in line or not app or pos == "G":
        return None
    fit, out, mask, own = FIT["D" if pos == "D" else "F"], [], 0, 0.0
    for i, s in enumerate(ORDER):
        v = float(app.get(s) or 0.0)
        own += SK[s] * v
        if s in line:
            a, b = fit[s]
            m = math.exp(a + b * math.log(max(line[s], 1e-3)))
            if LIMIT[s][0] <= m <= LIMIT[s][1]:
                v = SHARE * m + (1 - SHARE) * v
                mask |= 1 << i
        out.append(v)
    pts = sum(SK[s] * v for s, v in zip(ORDER, out))
    if not mask or not math.isfinite(pts) or abs(pts - own) > MAX_GAP:
        return None
    return [round(max(0.0, pts), 2)] + [round(v, 3) for v in out] + [mask]


def board(js, now):
    """games of the day that have not started: {id: start}"""
    out = {}
    for e in (js or {}).get("events") or []:
        st = ((e.get("status") or {}).get("type") or {})
        t = when(e.get("date"))
        if e.get("id") and t and t > now and st.get("state") == "pre" and "POSTPONED" not in str(st.get("name")).upper():
            out[str(e["id"])] = t
    return out


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            j = json.load(f)
        return j if isinstance(j, dict) and isinstance(j.get("days"), dict) else {}
    except (OSError, ValueError):
        return {}


def run(root=HERE, players=None, ai=None, now=None, fetch=get, log=print):
    """brings expected-today.json up to date and returns its days: {date: {"games": {...}, "p": {...}}}"""
    t0 = time.time()
    now = now or datetime.now(UTC)
    path = os.path.join(root, OUT)
    old = read(path)
    today = now.astimezone(ET).date()
    day, keep = today.isoformat(), {today.isoformat(), (today - timedelta(days=1)).isoformat()}  # yesterday: late games in the west
    days = {d: {"games": dict(v.get("games") or {}), "p": dict(v.get("p") or {})} for d, v in (old.get("days") or {}).items() if d in keep}
    D = days.setdefault(day, {"games": {}, "p": {}})
    pos = {str(p.get("id")): p.get("p") for p in players or []}
    detail = (ai or {}).get("detail") or {}
    open_ = board(fetch(BOARD % today.strftime("%Y%m%d")), now) if pos and detail else {}

    def due(g):
        last = when((D["games"].get(g) or [None, None])[1])
        return last is None or (now - last).total_seconds() / 60 >= EVERY_MIN or (open_[g] - now).total_seconds() / 60 <= CLOSE_MIN

    def one(g):
        return (g, fetch(LINES % (g, g))) if time.time() - t0 < BUDGET_S else (g, None)

    todo, moved, bad = [g for g in open_ if due(g)], 0, 0
    with ThreadPoolExecutor(5) as ex:
        got = list(ex.map(one, todo))
    for g, js in got:
        if not isinstance(js, dict) or not isinstance(js.get("items"), list):
            bad += 1  # not read: what was there stays, and the next sync tries again
            continue
        new = {}
        for who, line in says(js["items"]).items():
            r = mix(line, pos.get(who), (detail.get(who) or {}).get(day)) if who in pos else None
            if r:
                new[who] = r + [g]
        had = {w: r for w, r in D["p"].items() if r[-1] == g}
        down = len(new) < 0.5 * len(had)  # most of the game's lines are gone: taken down for a moment, so keep what was there
        for w, r in had.items():
            if w in new and abs(new[w][0] - r[0]) < SMALL and new[w][9] == r[9]:
                new[w] = r
            elif w not in new and down:
                new[w] = r
        moved += sum(1 for w, r in new.items() if had.get(w) != r) + sum(1 for w in had if w not in new)
        D["p"] = {**{w: r for w, r in D["p"].items() if r[-1] != g}, **new}
        D["games"][g] = [iso(open_[g]), iso(now), len(new)]
    if days != (old.get("days") or {}):
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"v": 1, "asof": now.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"), "days": days}, f, separators=(",", ":"), sort_keys=True)
        os.replace(tmp, path)
    log(f"(mix) {day}: {len(open_)} games still to start, {len(todo)} read ({bad} failed), {len(D['p'])} players with a mixed number, "
        f"{moved} changed, {time.time() - t0:.1f}s")
    return days


def points(days, pid, day):
    """the mixed number for one player on one day, or None"""
    r = (((days or {}).get(day) or {}).get("p") or {}).get(str(pid))
    return r[0] if r else None


# ----------------------------------------------------------------- tests
def selftest():
    import shutil
    import tempfile
    ok = []

    def check(name, cond):
        ok.append(bool(cond))
        print(("PASS  " if cond else "FAIL  ") + name)

    def row(who, name, total, price):
        return {"athlete": {"$ref": f"http://x/athletes/{who}?lang=en"}, "type": {"name": name},
                "odds": {"total": {"value": total} if total else {}, "american": {"value": price}}}

    def lines(goal="+150", shots=("-110", "-110")):
        return {"items": [row(1, "Anytime Goalscorer", None, goal), row(1, "Total Shots on Goal", "2.5", shots[0]), row(1, "Total Shots on Goal", "2.5", shots[1]),
                          row(1, "Total Assists", "0.5", "+120"), row(1, "Total Assists", "0.5", "-150"), row(1, "Powerplay Points Milestones", "1+", "+200"),
                          row(1, "Powerplay Points Milestones", "2+", "+900"), row(2, "Anytime Goalscorer", None, "+900"), row(2, "Total Blocked Shots", "1.5", "-120"),
                          row(2, "Total Blocked Shots", "1.5", "-110"), row(3, "Total Shots on Goal", "1.5", "-110"), row(3, "Total Shots on Goal", "1.5", "-110"),
                          row(9, "Anytime Goalscorer", None, "+200"), {"type": {"name": "1st Period Spread"}, "team": {"$ref": "x"}}]}

    check("prices", abs(chance("+150") - 0.4) < 1e-9 and abs(chance("-200") - 2 / 3) < 1e-9 and chance("EVEN") == 0.5 and chance("") is None and chance("7") is None)
    check("average from a line", abs(mean_for(1 - math.exp(-0.5), 1) - 0.5) < 1e-6 and abs(mean_for(1 - math.exp(-2) * 5, 3) - 2) < 1e-6)
    s = says(lines()["items"])
    check("reads each stat", set(s["1"]) == {"G", "A", "SOG", "PPP"} and set(s["2"]) == {"G", "BLK"} and abs(s["1"]["SOG"] - 2.674) < 0.01)
    app = {"G": 0.4, "A": 0.5, "PM": 0.1, "PPP": 0.3, "SHP": 0.02, "SOG": 3.0, "HIT": 1.0, "BLK": 0.5}
    m = mix(s["1"], "F", app)
    check("the rows add up to the points", abs(sum(SK[k] * v for k, v in zip(ORDER, m[1:9])) - m[0]) < 0.02 and m[9] == 0b1111)
    check("a stat without a line is the app's own number", m[5] == 0.5 and m[6] == 0.1 and m[7] == 1.0 and m[8] == 0.02)
    g = math.exp(FIT["F"]["G"][0] + FIT["F"]["G"][1] * math.log(s["1"]["G"]))
    check("70% line and 30% app", abs(m[1] - (0.7 * g + 0.3 * 0.4)) < 0.001)
    check("no goal line, a goalie or no app number: nothing", mix(s["3"], "F", app) is None and mix(s["1"], "G", app) is None and mix(s["1"], "F", None) is None)
    check("a number far from the app is thrown out", mix({"G": 0.7, "A": 1.3, "SOG": 5.0}, "F", {"G": 0.05, "A": 0.05, "SOG": 1.0}) is None)
    check("a silly line is ignored", mix({"G": 0.3, "SOG": 19.0}, "F", app)[9] == 1)
    try:
        import ai_engine
        check("scoring identical to ai_engine.py", all(ai_engine.SK[k] == v for k, v in SK.items()) and len(SK) == len(ai_engine.SK))
    except ImportError as ex:
        print(f"SKIP  ai_engine comparison ({ex})")

    tmp = tempfile.mkdtemp()
    try:
        world = {"events": [{"id": "11", "date": "2027-01-02T23:00Z", "status": {"type": {"state": "pre", "name": "STATUS_SCHEDULED"}}},
                            {"id": "12", "date": "2027-01-02T18:00Z", "status": {"type": {"state": "in", "name": "STATUS_IN_PROGRESS"}}},
                            {"id": "13", "date": "2027-01-02T23:30Z", "status": {"type": {"state": "pre", "name": "STATUS_POSTPONED"}}}]}
        feed, asked = {"11": lines()}, []

        def fetch(u):
            if "scoreboard" in u:
                return world
            g_ = u.split("/events/")[1].split("/")[0]
            asked.append(g_)
            return feed.get(g_)

        pl = [{"id": 1, "p": "F"}, {"id": 2, "p": "D"}, {"id": 3, "p": "F"}]
        ai = {"detail": {k: {"2027-01-02": app} for k in "123"}}
        quiet = lambda *_: None
        t = datetime(2027, 1, 2, 19, 0, tzinfo=UTC)
        d = run(tmp, pl, ai, t, fetch, quiet)
        P = d["2027-01-02"]["p"]
        check("only games that have not started are read", asked == ["11"])
        check("players with a goal line are saved, others are not", set(P) == {"1", "2"} and P["1"][:10] == m and P["1"][10] == "11")
        check("the file is the same as the answer", read(os.path.join(tmp, OUT))["days"] == d)
        raw = open(os.path.join(tmp, OUT), encoding="utf-8").read()
        check("no price is saved", "+150" not in raw and "-110" not in raw and "odds" not in raw)
        run(tmp, pl, ai, t + timedelta(minutes=10), fetch, quiet)
        check("not read again within half an hour", asked == ["11"])
        feed["11"] = lines("+152")
        d = run(tmp, pl, ai, t + timedelta(minutes=40), fetch, quiet)
        check("a tiny move keeps the number", d["2027-01-02"]["p"]["1"] == P["1"] and len(asked) == 2)
        feed["11"] = lines("+110")
        d = run(tmp, pl, ai, t + timedelta(minutes=80), fetch, quiet)
        up = d["2027-01-02"]["p"]["1"]
        check("a real move changes it", up[0] > P["1"][0] + 0.2)
        feed["11"] = {"items": []}
        d = run(tmp, pl, ai, t + timedelta(minutes=120), fetch, quiet)
        check("lines taken down for a moment: the numbers stay", d["2027-01-02"]["p"]["1"] == up)
        feed["11"] = {"items": [x for x in lines("+110")["items"] if "/athletes/1?" in ((x.get("athlete") or {}).get("$ref") or "")]}
        d = run(tmp, pl, ai, t + timedelta(minutes=160), fetch, quiet)
        check("one player's lines pulled: he goes back to the app's number", set(d["2027-01-02"]["p"]) == {"1"})
        feed.clear()
        d = run(tmp, pl, ai, t + timedelta(minutes=200), fetch, quiet)
        check("feed down: nothing is lost", d["2027-01-02"]["p"]["1"] == up)
        world["events"][0]["status"]["type"] = {"state": "in", "name": "STATUS_IN_PROGRESS"}
        feed["11"] = lines("-300")
        n = len(asked)
        d = run(tmp, pl, ai, t + timedelta(hours=5), fetch, quiet)
        check("locked once the game starts", d["2027-01-02"]["p"]["1"] == up and len(asked) == n)
        d = run(tmp, pl, ai, datetime(2027, 1, 3, 6, 0, tzinfo=UTC), lambda u: {"events": []}, quiet)
        check("still there after midnight in the east", d["2027-01-02"]["p"]["1"] == up and d["2027-01-03"]["p"] == {})
        d = run(tmp, pl, ai, datetime(2027, 1, 4, 15, 0, tzinfo=UTC), lambda u: None, quiet)
        check("gone two days later", "2027-01-02" not in d)
        check("points()", points({"x": {"p": {"5": [7.5]}}}, 5, "x") == 7.5 and points({}, 5, "x") is None and points(None, 5, "x") is None)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"{sum(ok)} of {len(ok)} passed")
    return all(ok)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    import ai_engine
    _now = datetime.now(UTC)
    run(HERE, (ai_engine.load_espn_data(HERE) or {}).get("players"), ai_engine.load_ai(HERE, _now), _now)
