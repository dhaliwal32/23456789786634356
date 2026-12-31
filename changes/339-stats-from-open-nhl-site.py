# changes/339-stats-from-open-nhl-site.py - the NHL stopped sending this app the player tables its projections lived on (cut to 100 players a day from Nov 19, refused since Dec 17); player stats now come from the NHL's open game pages, the damaged days (Nov 17 to Dec 16) are read again, and Setup says so when player stats fall behind

NHL_GAMES = r'''"""
nhl_games.py - change 339: every NHL player's real game stats, read from the NHL's open website.

The NHL's own stats tables (skater, goalie and team at api.nhle.com/stats/rest) sent this app only the first 100
players of a day from Nov 19, 2026 and answer "Unsupported request" since Dec 17. Only the shift lists gm_onice.py
reads there still work. This file reads each finished game from the pages anyone can open:
  box score       goals, assists, plus/minus, shots, hits, blocks, ice time, goalie numbers
  game page       which goals the NHL counts as power play or short handed (so PPP and SHP are exact)
  event report    power play ice time (extra: a game still counts as complete without it)
  play by play    full names (only when this run has not seen a player yet)
and it builds the season tables the app used to download (same field names) from games already saved in
ai/history (older games) and ai/labels (this season).

Used by ai_engine.py (grading), ai_learn.py (nightly history), gm_model.py and gm_signals.py (season tables).
It only reads: the web and the ai/ folder. It never writes a file.

  python nhl_games.py --selftest   offline checks
"""
import glob
import gzip
import html
import json
import os
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta

import ai_engine as E

HERE = E.HERE
REPORTS = "https://www.nhl.com/scores/htmlreports"
ESPN_TEAMS = "https://site.web.api.espn.com/apis/common/v3/sports/hockey/nhl/statistics/byteam"
DONE = ("OFF", "FINAL")
WORKERS, PAUSE = 3, 0.1     # pages at a time, and a short rest before each one, to stay a polite visitor
FRESH_H, LATER_H = 3, 12    # a game read this recently is not read again: 3 h on the first night, 12 h after that
SK_KEYS = ("G", "A", "PM", "PPP", "SHP", "SOG", "HIT", "BLK")
GO_KEYS = ("GS", "W", "OTL", "GA", "SV", "SO")

_local = threading.local()
_names = {}                 # NHL player id -> full name
_season, _days = {}, {}     # (folder, season) -> every saved player-game, and the graded days among them
_tables = {}
_report = {"miss": 0}       # the event report is an extra: stop asking after 5 misses in a row


# ----------------------------------------------------------------- the web
def _get(url, params=None, tries=3, timeout=20):
    """One page. Waits and tries again when the site is busy; any other refusal is an error."""
    import requests
    s = getattr(_local, "s", None)
    if s is None:
        s = _local.s = requests.Session()
        s.headers.update(E.HDR)
    why = None
    for k in range(tries):
        time.sleep(PAUSE)
        try:
            r = s.get(url, params=params, timeout=timeout)
        except (requests.ConnectionError, requests.Timeout) as ex:
            why = ex
        else:
            if r.status_code != 429 and r.status_code < 500:
                r.raise_for_status()
                return r
            why = RuntimeError(f"{url} answered {r.status_code}")
        if k + 1 < tries:
            time.sleep(3 * (k + 1))
    raise why


def _sec(x):
    """'23:42' -> 1422 (numbers pass through)."""
    if isinstance(x, (int, float)):
        return x
    try:
        m, s = str(x).split(":")[:2]
        return int(m) * 60 + int(s)
    except ValueError:
        return 0


def pp_minutes(page):
    """Power play seconds by sweater number from the NHL's event report: (away, home)."""
    out = ({}, {})
    cut = re.search(r"<td[^>]*homesectionheading", page, re.I)
    if not cut:
        return out
    for m in re.finditer(r"<tr[^>]*>(.*?)</tr>", page, re.S | re.I):
        c = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip()
             for x in re.findall(r"<td[^>]*>(.*?)</td>", m.group(1), re.S | re.I)]
        if len(c) == 25 and c[0].isdigit() and ":" in c[12]:
            out[int(m.start() > cut.start())][int(c[0])] = _sec(c[12])
    return out


def _pp_report(gid, season):
    if _report["miss"] >= 5:
        return None
    try:
        out = pp_minutes(_get(f"{REPORTS}/{season}/ES{str(gid)[-6:]}.HTM", tries=2).text)
        if len(out[0]) < 10 or len(out[1]) < 10:
            raise RuntimeError("the report has no power play times")
        _report["miss"] = 0
        return out
    except Exception as ex:
        _report["miss"] += 1
        print(f"(nhl) no power play minutes for game {gid}: {type(ex).__name__}: {str(ex)[:120]}")
        return None


def game_rows(gid, saved=None):
    """Every player of one finished game as ai/labels rows, plus opponent (o), home (h), SA and pptoi."""
    box = _get(f"{E.WEB}/gamecenter/{gid}/boxscore").json()
    page = _get(f"{E.WEB}/gamecenter/{gid}/landing").json()
    by = box.get("playerByGameStats") or {}
    extra, goals = {}, {}
    for per in (page.get("summary") or {}).get("scoring") or []:
        if (per.get("periodDescriptor") or {}).get("periodType") == "SO":
            continue
        for g in per.get("goals") or []:
            t = E.ab((g.get("teamAbbrev") or {}).get("default"))
            goals[t] = goals.get(t, 0) + 1
            k = {"pp": "PPP", "sh": "SHP"}.get(g.get("strength"))
            for pid in [g.get("playerId")] + [a.get("playerId") for a in g.get("assists") or []] if k else ():
                extra[(pid, k)] = extra.get((pid, k), 0) + 1
    teams = []
    for side in ("awayTeam", "homeTeam"):
        x = by.get(side) or {}
        sk = [p for p in (x.get("forwards") or []) + (x.get("defense") or []) if _sec(p.get("toi"))]
        go = [p for p in x.get("goalies") or [] if _sec(p.get("toi"))]
        if len(sk) < 10 or not go:
            raise RuntimeError(f"game {gid}: the box score is not complete yet")
        teams.append((E.ab((box.get(side) or {}).get("abbrev")), sk, go))
    everyone = [p for _, sk, go in teams for p in sk + go]
    if not goals and any(p.get("goals") for p in everyone):
        raise RuntimeError(f"game {gid}: the goal list is not ready yet")
    if any(p.get("playerId") not in _names for p in everyone):
        for p in _get(f"{E.WEB}/gamecenter/{gid}/play-by-play").json().get("rosterSpots") or []:
            n = " ".join(((p.get(k) or {}).get("default") or "").strip() for k in ("firstName", "lastName")).strip()
            if n:
                _names.setdefault(p.get("playerId"), n)
    known = {r["nhl_id"]: r["pptoi"] for r in saved or [] if r.get("pptoi") is not None}
    pp = None
    if any(p.get("playerId") not in known for _, sk, _ in teams for p in sk):
        pp = _pp_report(gid, box.get("season"))
    rows = []
    for i, (t, sk, go) in enumerate(teams):
        o = teams[1 - i][0]
        for p in sk:
            pid = p.get("playerId")
            rows.append({"gid": gid, "nhl_id": pid, "name": _names.get(pid) or (p.get("name") or {}).get("default"),
                         "team": t, "pos": "D" if p.get("position") == "D" else "F",
                         "G": p.get("goals") or 0, "A": p.get("assists") or 0, "PM": p.get("plusMinus") or 0,
                         "PPP": extra.get((pid, "PPP"), 0), "SHP": extra.get((pid, "SHP"), 0),
                         "SOG": p.get("sog") or 0, "HIT": p.get("hits") or 0, "BLK": p.get("blockedShots") or 0,
                         "toi": float(_sec(p.get("toi"))),
                         "pptoi": pp[i].get(p.get("sweaterNumber")) if pp else known.get(pid), "o": o, "h": i})
        first = next((p for p in go if p.get("starter")), None) or max(go, key=lambda p: _sec(p.get("toi")))
        for p in go:
            pid, ga, sa = p.get("playerId"), p.get("goalsAgainst") or 0, p.get("shotsAgainst")
            sv = p.get("saves") if p.get("saves") is not None else (sa or 0) - ga
            rows.append({"gid": gid, "nhl_id": pid, "name": _names.get(pid) or (p.get("name") or {}).get("default"),
                         "team": t, "pos": "G", "GS": int(p is first), "W": int(p.get("decision") == "W"),
                         "OTL": int(p.get("decision") == "O"), "GA": ga, "SV": sv,
                         "SO": int(len(go) == 1 and not goals.get(o)), "toi": _sec(p.get("toi")),
                         "SA": sa if sa is not None else sv + ga, "o": o, "h": i})
    return rows


def read_games(ids, saved=None, until=None):
    """Several games, a few at a time: ({game id: rows}, {game id: why not})."""
    def one(gid):
        if until and time.time() > until:
            return gid, None, "out of time"
        try:
            return gid, game_rows(gid, (saved or {}).get(gid)), None
        except Exception as ex:
            return gid, None, f"{type(ex).__name__}: {ex}"
    got, bad = {}, {}
    if ids:
        with ThreadPoolExecutor(WORKERS) as pool:
            for gid, rows, why in pool.map(one, ids):
                if rows:
                    got[gid] = rows
                else:
                    bad[gid] = why
    return got, bad


# ----------------------------------------------------------------- grading (ai_engine.py)
def damaged(lab):
    """A graded day cut off at 100 players by the old address (Nov 17 to Dec 16, 2026): not to be trusted."""
    return (sum(r["pos"] != "G" for r in lab.get("rows") or []) == 100
            and not any(g.get("at") for g in (lab.get("games") or {}).values()))


def day_reader(root=HERE, now=None, day_fetch=None, budget=60, days=10):
    """read(day) -> rows of every finished game that day. Games read a short while ago are reused, a game that
    cannot be read keeps its saved rows, and None means this round has done enough (the next one goes on)."""
    now, until, left = now or datetime.now(E.UTC), time.time() + budget, [days]

    def read(day):
        lab = E.read_json(E.P(root, "labels", f"{day}.json"), {})
        saved = {}
        for r in () if damaged(lab) else lab.get("rows") or []:
            saved.setdefault(r["gid"], []).append(r)
        out, want, ats = [], [], {}
        for g in (day_fetch or E.fetch_day)(day):
            gid = g["gid"]
            if g.get("state") not in E.FINAL_STATES or g.get("sched") in E.DEAD_SCHED:
                continue
            at = ats[gid] = ((lab.get("games") or {}).get(str(gid)) or {}).get("at")
            late = not g.get("start") or now - E.parse_utc(g["start"]) > timedelta(hours=18)
            if gid in saved and at and now - E.parse_utc(at) < timedelta(hours=LATER_H if late else FRESH_H):
                out += [dict(r, at=at) for r in saved[gid]]
            else:
                want.append(gid)
        if want:
            if time.time() > until or left[0] <= 0:
                return None
            left[0] -= 1
        got, bad = read_games(want, saved, until)
        for gid in want:
            if gid in got:
                out += [dict(r, at=E.iso(now)) for r in got[gid]]
            elif gid in saved:
                out += [dict(r, at=ats[gid]) for r in saved[gid]]
        why = [f"{gid} {w}" for gid, w in bad.items() if w != "out of time"]
        if why:
            print(f"(nhl) {day}: {len(why)} game(s) not read, trying again next time: {why[0][:200]}")
            if not out:
                raise RuntimeError(why[0][:200])
        return out
    return read


# ----------------------------------------------------------------- nightly history (ai_learn.py)
def schedule(start, end):
    """Regular-season games between two dates (inclusive), one page per week."""
    out, d = {}, date.fromisoformat(start)
    while d <= date.fromisoformat(end):
        for w in _get(f"{E.WEB}/schedule/{d.isoformat()}").json().get("gameWeek") or []:
            if start <= (w.get("date") or "") <= end:
                for g in w.get("games") or []:
                    if g.get("gameType") == 2:
                        out[g["id"]] = {"gid": g["id"], "date": w["date"], "state": g.get("gameState"),
                                        "sched": g.get("gameScheduleState")}
        d += timedelta(days=7)
    return sorted(out.values(), key=lambda g: (g["date"], g["gid"]))


def range_rows(start, end, root=HERE):
    """Every player-game between two dates in the history shape. Graded games come from ai/labels; a game that is
    missing there, or has no power play minutes yet, is read from the site."""
    every = season_rows(_season_of(start), root)
    have = {}
    for r in every:
        if start <= r["d"] <= end and r.get("graded"):
            have.setdefault(r["g"], []).append(r)
    games = [g for g in schedule(start, end) if g["state"] in DONE and g["sched"] not in E.DEAD_SCHED]
    full = {gid for gid, rows in have.items() if all(r["pos"] == "G" or r.get("pptoi") is not None for r in rows)}
    want = [g["gid"] for g in games if g["gid"] not in full]
    got, bad = read_games(want)
    out, left = [], []
    for g in games:
        gid = g["gid"]
        if gid in got:
            out += [_as_row(r, g["date"], {}) for r in got[gid]]
        elif gid in have:
            out += have[gid]
        else:
            left.append(gid)
    if len(left) > 2:
        raise RuntimeError(f"{len(left)} of {len(games)} games could not be read: {bad.get(left[0])}")
    if left:
        print(f"(nhl) {start} to {end}: {len(left)} game(s) not read yet: {bad.get(left[0])}")
    return [{k: v for k, v in r.items() if k != "graded"} for r in out]


# ----------------------------------------------------------------- season tables (gm_model.py, gm_signals.py)
def _season_of(day):
    y = int(day[:4]) - (day[5:7] < "07")
    return f"{y}{y + 1}"


def _as_row(r, day, games):
    """A graded row (ai/labels) in the history shape."""
    g = games.get(str(r["gid"])) or {}
    home = r["h"] if r.get("h") is not None else int(g.get("home") == r["team"])
    x = {"g": r["gid"], "d": day, "p": r["nhl_id"], "n": r["name"], "t": r["team"],
         "o": r.get("o") or g.get("away" if home else "home"), "h": home, "pos": r["pos"], "toi": r.get("toi")}
    for k in GO_KEYS if r["pos"] == "G" else SK_KEYS:
        x[k] = r.get(k) or 0
    if r["pos"] == "G":
        x["SA"] = r["SA"] if r.get("SA") is not None else x["SV"] + x["GA"]
    else:
        x["pptoi"] = r.get("pptoi")
    return x


def season_rows(season, root=HERE):
    """Every saved player-game of one season, oldest first. Graded games win over the nightly copy."""
    key = (root, season)
    if key not in _season:
        seen, good = {}, set()
        for f in sorted(glob.glob(os.path.join(root, "ai", "history", season, "*.json.gz"))):
            try:
                with gzip.open(f, "rb") as z:
                    for r in json.loads(z.read()):
                        seen[(r["g"], r["p"])] = r
            except (OSError, ValueError, EOFError) as ex:
                print(f"(nhl) could not read {f}: {ex}")
        for f in sorted(glob.glob(os.path.join(root, "ai", "labels", "*.json"))):
            day = os.path.basename(f)[:-5]
            if _season_of(day) != season:
                continue
            lab = E.read_json(f, {})
            if damaged(lab):
                continue
            good.add(day)
            for r in lab.get("rows") or []:
                x = _as_row(r, day, lab.get("games") or {})
                x["graded"] = True
                if x["pos"] != "G" and x["pptoi"] is None:
                    x["pptoi"] = (seen.get((x["g"], x["p"])) or {}).get("pptoi")
                seen[(x["g"], x["p"])] = x
        _season[key] = sorted((r for r in seen.values() if r.get("d") and r.get("t")), key=lambda r: (r["d"], r["g"]))
        _days[key] = good
    return _season[key]


def _skaters(rows):
    names = {"G": "goals", "A": "assists", "PM": "plusMinus", "PPP": "ppPoints", "SHP": "shPoints", "SOG": "shots",
             "HIT": "hits", "BLK": "blockedShots"}
    out, ice = {}, {}
    for r in rows:
        if r["pos"] == "G":
            continue
        x = out.setdefault(r["p"], dict({v: 0 for v in names.values()}, playerId=r["p"], gamesPlayed=0))
        x["skaterFullName"], x["positionCode"], x["teamAbbrevs"] = r["n"], r["pos"], r["t"]
        x["gamesPlayed"] += 1
        for k, v in names.items():
            x[v] += r.get(k) or 0
        for k in ("toi", "pptoi"):
            if r.get(k) is not None:
                a = ice.setdefault((r["p"], k), [0, 0])
                a[0] += _sec(r[k])
                a[1] += 1
    for pid, x in out.items():
        for k, v in (("toi", "timeOnIcePerGame"), ("pptoi", "ppTimeOnIcePerGame")):
            s, n = ice.get((pid, k), (0, 0))
            x[v] = s / n if n else 0
    return list(out.values())


def _goalies(rows):
    names = {"GS": "gamesStarted", "W": "wins", "OTL": "otLosses", "GA": "goalsAgainst", "SV": "saves",
             "SO": "shutouts", "SA": "shotsAgainst"}
    out = {}
    for r in rows:
        if r["pos"] != "G":
            continue
        x = out.setdefault(r["p"], dict({v: 0 for v in names.values()}, playerId=r["p"], gamesPlayed=0))
        x["goalieFullName"], x["teamAbbrevs"] = r["n"], r["t"]
        x["gamesPlayed"] += 1
        for k, v in names.items():
            x[v] += r.get(k) or 0
    return list(out.values())


def _teams(rows):
    from gm_model import TEAM_WORDS
    word = {c: w for w, c in TEAM_WORDS}
    G = {}
    for r in rows:
        x = G.setdefault(r["g"], {}).setdefault(r["t"], {"gf": 0, "sf": 0, "w": 0, "otl": 0})
        if r["pos"] == "G":
            x["w"] += r.get("W") or 0
            x["otl"] += r.get("OTL") or 0
        else:
            x["gf"] += r.get("G") or 0
            x["sf"] += r.get("SOG") or 0
    T = {}
    for two in G.values():
        if len(two) != 2:
            continue
        for t, x in two.items():
            o = next(v for k, v in two.items() if k != t)
            a = T.setdefault(t, {"gp": 0, "gf": 0, "ga": 0, "sf": 0, "sa": 0, "pts": 0})
            for k, v in (("gp", 1), ("gf", x["gf"]), ("ga", o["gf"]), ("sf", x["sf"]), ("sa", o["sf"]),
                         ("pts", 2 * x["w"] + x["otl"])):
                a[k] += v
    return [{"teamFullName": word.get(t, t), "teamAbbrev": t, "gamesPlayed": a["gp"],
             "goalsForPerGame": a["gf"] / a["gp"], "goalsAgainstPerGame": a["ga"] / a["gp"],
             "shotsForPerGame": a["sf"] / a["gp"], "shotsAgainstPerGame": a["sa"] / a["gp"],
             "pointPct": a["pts"] / (2 * a["gp"])} for t, a in T.items()]


def stats(kind, season, start=None, end=None, root=HERE):
    """One of the old site's season tables, built from saved games (optionally only between two dates)."""
    make = {"skater/summary": _skaters, "skater/realtime": _skaters, "skater/timeonice": _skaters,
            "goalie/summary": _goalies, "team/summary": _teams}[kind]
    a, b = str(start or "")[:10], str(end or "9999")[:10]
    key = (root, make.__name__, season, a, b)
    if key not in _tables:
        out = _tables[key] = make([r for r in season_rows(season, root) if a <= r["d"] <= b])
        names = _newest_names(root)
        for x in out:
            for k in ("skaterFullName", "goalieFullName"):
                if k in x:
                    x[k] = names.get(x["playerId"]) or x[k]
    return _tables[key]


def _newest_names(root):
    """{player id: how the NHL spells his name now}, so he keeps one name in every season (John-Jason, now JJ Peterka)."""
    key = (root, "names")
    if key not in _tables:
        now = season_rows(_season_of(datetime.now(E.ET).date().isoformat()), root)
        _tables[key] = {r["p"]: r["n"] for r in now if r.get("n")}
    return _tables[key]


def health(season, root=HERE, today=None):
    """How current the saved games are: the newest one, and how many game days of the last two weeks (not counting
    today and yesterday) still have no good results. The app shows "player stats not working" from 2 days on."""
    today = today or datetime.now(E.ET).date()
    a, b = ((today - timedelta(days=k)).isoformat() for k in (15, 1))
    rows = season_rows(season, root)
    try:
        played = {f[:-6] for f in os.listdir(E.P(root, "predictions")) if f.endswith(".jsonl")}
    except OSError:
        played = set()
    return {"through": rows[-1]["d"] if rows else None,
            "behind": sum(1 for d in played if a <= d < b and d not in _days[(root, season)])}


def power_play(season):
    """{team: power play percent} for one season, from ESPN's public team page."""
    js = _get(ESPN_TEAMS, {"season": season[4:], "seasontype": 2, "limit": 50}).json()
    names = {c.get("name"): c.get("names") or [] for c in js.get("categories") or []}
    out = {}
    for t in js.get("teams") or []:
        for c in t.get("categories") or []:
            v = dict(zip(names.get(c.get("name")) or [], c.get("values") or [])).get("powerPlayPct")
            if v is not None:
                out[E.ab((t.get("team") or {}).get("abbreviation"))] = float(v)
    return out


# ----------------------------------------------------------------- offline checks
def selftest():
    import tempfile
    global _get, PAUSE
    results = []

    def check(name, cond):
        results.append(bool(cond))
        print(("PASS  " if cond else "FAIL  ") + name)

    class Page:
        def __init__(self, x):
            self.x, self.text = x, x if isinstance(x, str) else ""

        def json(self):
            return self.x

    def sk(i, pos="C", **k):
        return dict({"playerId": i, "sweaterNumber": i % 100, "name": {"default": f"P. {i}"}, "position": pos, "toi": "15:30",
                     "goals": 0, "assists": 0, "plusMinus": 0, "sog": 2, "hits": 1, "blockedShots": 1}, **k)

    def goalie(i, **k):
        return dict({"playerId": i, "name": {"default": f"G. {i}"}, "position": "G", "toi": "60:00", "starter": True,
                     "goalsAgainst": 0, "shotsAgainst": 30, "saves": 30}, **k)

    def report_row(i, pp):
        c = [str(i % 100), "C", "LAST, FIRST"] + [""] * 22
        c[9], c[12] = "15:30", pp
        return "<tr>" + "".join(f"<td>{x}</td>" for x in c) + "</tr>"

    away = [sk(100 + i) for i in range(1, 13)] + [sk(113, "D"), sk(199, toi="00:00")]
    home = [sk(200 + i) for i in range(1, 13)] + [sk(213, "D")]
    home[0].update(goals=2, assists=1, plusMinus=1, sog=5)
    home[1].update(goals=1, assists=1)
    G1 = {"season": 20262027, "awayTeam": {"abbrev": "LAK"}, "homeTeam": {"abbrev": "VAN"}, "playerByGameStats": {
        "awayTeam": {"forwards": away[:12] + [away[13]], "defense": [away[12]],
                     "goalies": [goalie(131, decision="L", goalsAgainst=2, shotsAgainst=20, saves=18, toi="40:00"),
                                 goalie(132, starter=False, toi="20:00", goalsAgainst=1, shotsAgainst=9, saves=8)]},
        "homeTeam": {"forwards": home[:12], "defense": [home[12]],
                     "goalies": [goalie(231, decision="W"), goalie(232, starter=False, toi="00:00")]}}}
    van = {"teamAbbrev": {"default": "VAN"}}
    L1 = {"summary": {"scoring": [
        {"periodDescriptor": {"periodType": "REG"}, "goals": [
            dict(van, playerId=201, strength="pp", assists=[{"playerId": 202}, {"playerId": 213}]),
            dict(van, playerId=202, strength="sh", assists=[{"playerId": 201}]),
            dict(van, playerId=201, strength="ev", assists=[])]},
        {"periodDescriptor": {"periodType": "SO"}, "goals": [dict(van, playerId=205, strength="pp", assists=[])]}]}}
    P1 = {"rosterSpots": [{"playerId": p["playerId"], "firstName": {"default": "First"},
                           "lastName": {"default": f"Last{p['playerId']}"}} for p in away + home + [goalie(i) for i in (131, 132, 231)]]}
    ES = ("<style>.homesectionheading {}</style><table><td class='visitorsectionheading'>A</td>"
          + "".join(report_row(p["playerId"], "01:05") for p in away[:13]) + "<td class='bold homesectionheading'>H</td>"
          + "".join(report_row(p["playerId"], "02:10") for p in home) + "</table>")
    pages, asked = {"1/boxscore": G1, "1/landing": L1, "1/play-by-play": P1, "ES000001.HTM": ES}, []

    def fake(url, params=None, tries=3, timeout=20):
        asked.append(url)
        for k, v in pages.items():
            if url.endswith(k):
                return Page(v)
        raise RuntimeError("not there")
    real, _get, rest, PAUSE = _get, fake, PAUSE, 0
    gid, day = 2026000001, "2026-10-10"
    for k in [k for k in pages if k[0] == "1"]:
        pages[f"{gid}/" + k[2:]] = pages.pop(k)
    try:
        rows = {r["nhl_id"]: r for r in game_rows(gid)}
        a, b = rows[201], rows[202]
        check("goals, assists and shots come from the box score", (a["G"], a["A"], a["SOG"], a["HIT"]) == (2, 1, 5, 1))
        check("power play and short handed points follow the NHL's own goal list", (a["PPP"], a["SHP"], b["PPP"], b["SHP"], rows[213]["PPP"]) == (1, 1, 1, 1, 1))
        check("a shootout goal never counts as a point", rows[205]["PPP"] == 0)
        check("someone who never stepped on the ice is left out", 199 not in rows and 232 not in rows)
        check("full names, team codes, opponent and home are right", (a["name"], a["team"], a["o"], a["h"], rows[101]["team"], rows[101]["h"]) == ("First Last201", "VAN", "LA", 1, "LA", 0))
        check("power play minutes are matched to the right team", (a["pptoi"], rows[101]["pptoi"]) == (130, 65))
        check("shutout for the goalie who played it all", (rows[231]["SO"], rows[231]["W"], rows[231]["GS"]) == (1, 1, 1))
        check("two goalies: one start, no shutout, no win", [rows[i][k] for i in (131, 132) for k in ("GS", "SO", "W", "OTL")] == [1, 0, 0, 0, 0, 0, 0, 0])
        with tempfile.TemporaryDirectory() as tmp:
            now = datetime(2026, 10, 11, 6, 0, tzinfo=E.UTC)
            games = [{"gid": gid, "date": day, "start": "2026-10-11T00:00:00Z", "state": "OFF", "sched": "OK", "home": "VAN", "away": "LA"}]
            state = {}
            os.makedirs(E.P(tmp, "predictions"))
            open(E.P(tmp, "predictions", day + ".jsonl"), "w").close()

            def grade(t):
                return E.label(tmp, state, t, lambda d: [dict(g) for g in games], day_reader(tmp, t, lambda d: games))
            grade(now)
            lab = E.read_json(E.P(tmp, "labels", day + ".json"), {})
            check("a graded day is saved with the time each game was read", len(lab["rows"]) == len(rows) and lab["games"][str(gid)]["at"] == E.iso(now))
            n = len(asked)
            day_reader(tmp, now + timedelta(hours=1), lambda d: games)(day)
            check("a game read an hour ago is not read again", len(asked) == n)
            day_reader(tmp, now + timedelta(hours=4), lambda d: games)(day)
            check("it is read again later, without asking for the power play report twice", len(asked) == n + 2)
            box = pages.pop(f"{gid}/boxscore")
            keep = day_reader(tmp, now + timedelta(hours=30), lambda d: games)(day)
            check("when the site fails, the saved game stays", len(keep) == len(rows))
            pages[f"{gid}/boxscore"] = box
            _season.clear()
            _tables.clear()
            t = {x["playerId"]: x for x in stats("skater/summary", "20262027", root=tmp)}[201]
            check("season table: skater", (t["goals"], t["shots"], t["gamesPlayed"], t["timeOnIcePerGame"], t["ppTimeOnIcePerGame"]) == (2, 5, 1, 930, 130))
            t = {x["playerId"]: x for x in stats("goalie/summary", "20262027", root=tmp)}[131]
            check("season table: goalie", (t["saves"], t["shotsAgainst"], t["gamesStarted"]) == (18, 20, 1))
            os.makedirs(E.P(tmp, "history", "20252026"))
            with gzip.open(E.P(tmp, "history", "20252026", "2025-10-01.json.gz"), "wt") as z:
                json.dump([dict(_as_row(rows[201], "2025-10-02", {}), g=5, n="Longer First Last201")], z)
            _tables[(tmp, "names")] = {201: "First Last201"}
            check("one name for a player in every season", stats("skater/summary", "20252026", root=tmp)[0]["skaterFullName"] == "First Last201")
            check("dates outside the asked range are left out", stats("skater/summary", "20262027", "2026-10-11", root=tmp) == [])
            try:
                t = {x["teamAbbrev"]: x for x in stats("team/summary", "20262027", root=tmp)}["VAN"]
                check("season table: team", (t["goalsForPerGame"], t["goalsAgainstPerGame"], t["pointPct"], t["teamFullName"]) == (3, 0, 1, "canucks"))
            except ImportError as ex:
                print(f"SKIP  team table ({ex})")
            pages["schedule/2026-10-10"] = {"gameWeek": [{"date": day, "games": [{"id": gid, "gameType": 2, "gameState": "OFF", "gameScheduleState": "OK"}]}]}
            n = len(asked)
            h = range_rows(day, day, tmp)
            check("the nightly history takes the graded game without reading it again", len(h) == len(rows) and len(asked) == n + 1
                  and {"g", "d", "p", "n", "t", "o", "h", "pos", "toi", "pptoi"} <= set(h[0]) and "graded" not in h[0])
            lab["rows"] = [dict(r, nhl_id=i, pos="F", HIT=0) for i, r in enumerate([lab["rows"][0]] * 100)]
            lab["games"][str(gid)].pop("at")
            E.write_json(E.P(tmp, "labels", day + ".json"), lab)
            _season.clear()
            check("a day cut off at 100 players is not trusted", damaged(lab) and season_rows("20262027", tmp) == []
                  and health("20262027", tmp, date(2026, 10, 14))["behind"] == 1)
            check("and is read again in full", len(day_reader(tmp, now + timedelta(days=9), lambda d: games)(day)) == len(rows))
            check("a round stops after its share of days", day_reader(tmp, now + timedelta(days=9), lambda d: games, days=0)(day) is None)
    finally:
        _get, PAUSE = real, rest
        for x in (_season, _days, _tables, _names):
            x.clear()
    print(f"\n{sum(results)}/{len(results)} checks passed" + ("" if all(results) else "  <-- SOMETHING FAILED"))
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(selftest() if "--selftest" in sys.argv else print(__doc__))
'''


# ---------- grading: ai_engine.py ----------
def engine(t):
    t = lit(t, "339: days to read again", 'FINAL_STATES = ("OFF",)    # NHL "official final"\n',
            'FINAL_STATES = ("OFF",)    # NHL "official final"\n'
            'REDO = ("2026-11-17", "2026-12-16")  # change 339: the old stats address cut these days off at 100 players, read them again\n',
            "REDO = (")
    t = block(t, "339: read one day", "def stats_rows(kind, day):", "def fantasy_points(s):", '''def fetch_stats(day):
    """Per-game NHL stats for every player on one date, in the engine's label format (change 339: the open NHL site)."""
    import nhl_games
    return nhl_games.day_reader(HERE, datetime.now(UTC), fetch_day)(day)


''', "nhl_games.day_reader(HERE")
    t = lit(t, "339: newest day first", '''    done = []
    for fn in sorted(os.listdir(pred_dir)):
''', '''    done, bad = [], []
    for fn in sorted(os.listdir(pred_dir), reverse=True):  # change 339: newest first, so old days never hold up last night
''', "done, bad = [], []")
    t = lit(t, "339: damaged days again", '''        if day > today or ls.get("frozen"):
            continue
        if ls.get("all_final") and ls.get("last") and now - parse_utc(ls["last"]) < timedelta(hours=RELABEL_EVERY_H):
            continue
        games = day_fetch(day)
''', '''        redo = REDO[0] <= day <= REDO[1] and ls.get("src") != "web"
        if day > today or (ls.get("frozen") and not redo):
            continue
        if not redo and ls.get("all_final") and ls.get("last") and now - parse_utc(ls["last"]) < timedelta(hours=RELABEL_EVERY_H):
            continue
        try:
            games = day_fetch(day)
        except Exception as ex:  # change 339: one bad day must not hold up the others (Dec 17 on waited behind Dec 14)
            bad.append(f"{day}: {type(ex).__name__}: {ex}")
            continue
''', "redo = REDO[0]")
    t = lit(t, "339: one bad day does not stop the rest", '''        rows = [r for r in stats_fetch(day) if r.get("gid") in final_ids]
''', '''        try:
            got = stats_fetch(day)
        except Exception as ex:
            bad.append(f"{day}: {type(ex).__name__}: {ex}")
            continue
        if got is None:  # enough for one round, the next one goes on from here
            break
        rows = [r for r in got if r.get("gid") in final_ids]
''', "got = stats_fetch(day)")
    t = lit(t, "339: when each game was read", '''        for r in rows:
            r["fp"] = fantasy_points(r)
        gmap = {str(g["gid"]): {"state": g.get("state"), "sched": g.get("sched"), "home": g.get("home"),
                                "away": g.get("away"), "complete": g["gid"] in complete} for g in games}
''', '''        ats = {}
        for r in rows:
            r["fp"] = fantasy_points(r)
            if "at" in r:
                ats[r["gid"]] = r.pop("at")
        gmap = {str(g["gid"]): {"state": g.get("state"), "sched": g.get("sched"), "home": g.get("home"),
                                "away": g.get("away"), "complete": g["gid"] in complete} for g in games}
        for gid, at in ats.items():
            if at:
                gmap[str(gid)]["at"] = at
''', "ats[r[\"gid\"]] = r.pop")
    t = lit(t, "339: an old day locks after one good read", '''        first = ls.get("first_final") or (iso(now) if settled else None)
''', '''        morning = (date.fromisoformat(day) + timedelta(days=1)).isoformat() + "T08:00:00Z"
        first = ls.get("first_final") or (min(iso(now), morning) if settled else None)  # change 339: an old day does not start its 72 hours today
''', "min(iso(now), morning)")
    t = lit(t, "339: compare again after new results", '''        lstate[day] = {"last": iso(now), "all_final": settled, "first_final": first, "frozen": frozen,
                       "games": len(games), "complete": len(complete)}
''', '''        lstate[day] = {"last": iso(now), "all_final": settled, "first_final": first, "frozen": frozen,
                       "games": len(games), "complete": len(complete)}
        if ats and all(ats.get(gid) for gid in complete):
            lstate[day]["src"] = "web"
        try:
            os.remove(P(root, "joined", f"{day}.json"))  # change 339: compared again with the new results
        except OSError:
            pass
''', 'lstate[day]["src"] = "web"')
    t = lit(t, "339: keep the reasons", '''              + (" (locked)" if frozen else ""))
    return done
''', '''              + (" (locked)" if frozen else ""))
    state["label_errors"] = bad[:3]
    return done
''', 'state["label_errors"]')
    t = lit(t, "339: grade from the open site", '''        if label(root, state, now, dfetch, stats_fetch or fetch_stats):
            health["last_results_graded"] = iso(now)
''', '''        if stats_fetch is None:
            import nhl_games  # change 339
            stats_fetch = nhl_games.day_reader(root, now, dfetch)
        if label(root, state, now, dfetch, stats_fetch):
            health["last_results_graded"] = iso(now)
        errs += [f"results {e}" for e in state.pop("label_errors", [])]
''', "import nhl_games  # change 339")
    return t


# ---------- nightly history: ai_learn.py ----------
def learn(t):
    t = block(t, "339: nightly history", "def stats_query(kind, start, end):", "def update_history(", '''def fetch_range(start, end):
    """Every regular-season player-game between two dates (inclusive), in history format (change 339: graded games
    from ai/labels, anything still missing from the open NHL site)."""
    import nhl_games
    return nhl_games.range_rows(start, end, HERE)


''', "nhl_games.range_rows(start, end, HERE)")
    t = lit(t, "339: remember failed weeks", "def update_history(root, today, fetch, log=print, pause=0.2):\n",
            "def update_history(root, today, fetch, log=print, pause=0.2, failed=None):\n", "failed=None):")
    t = lit(t, "339: note a failed week", '''                    log(f"(learn) could not download {key}: {type(ex).__name__}: {ex}")
''', '''                    log(f"(learn) could not download {key}: {type(ex).__name__}: {ex}")
                    if failed is not None:
                        failed.append(key)
''', "failed.append(key)")
    t = lit(t, "339: say it in the status", '''        status["weekly_files_refreshed"] = update_history(root, today, fetch or fetch_range, log, pause)
''', '''        status["weekly_files_failed"] = []
        status["weekly_files_refreshed"] = update_history(root, today, fetch or fetch_range, log, pause, status["weekly_files_failed"])
''', 'status["weekly_files_failed"] = []')
    t = lit(t, "339: missing minutes", '''            m = minutes(r.get(k))
            vals[k] = m if m is not None else self.lmean(pos, k)
''', '''            m = minutes(r.get(k))
            if m is None and p["N"]["m"] > 0:  # change 339: not known for this game: his own recent average
                m = p["S"]["m"][k] / p["N"]["m"]
            vals[k] = m if m is not None else self.lmean(pos, k)
''', "his own recent average")
    t = lit(t, "339: names spelled differently", '''            c = idx.get((E.norm(p.get("n")), "D" if grp == "F" else "F"), [])
        if not c:
            return None
''', '''            c = idx.get((E.norm(p.get("n")), "D" if grp == "F" else "F"), [])
        if not c and p.get("gp"):  # change 339: he plays, but the NHL spells his first name differently (Zack / Zachary)
            w = E.norm(p.get("n")).split()
            c = [x for (n, g), v in idx.items() if g == grp and n[:1] == w[0][:1] and n.split()[-1] == w[-1]
                 for x in v if x[1] == p.get("t")]
            c = c if len(c) == 1 else []
        if not c:
            return None
''', "the NHL spells his first name differently")
    return t


# ---------- season tables: gm_model.py, gm_signals.py ----------
def model(t):
    t = lit(t, "339: season tables", '''    try:
        r = requests.get(f"{STATS}/{kind}", headers=HDR, timeout=60,
                         params={"limit": -1, "cayenneExp": f"seasonId={season} and gameTypeId=2"})
        r.raise_for_status()
        return r.json().get("data", [])
    except Exception as ex:
''', '''    """A season table built from the saved games (change 339: the NHL no longer sends the app its own tables)."""
    try:
        import nhl_games
        return nhl_games.stats(kind, season)
    except Exception as ex:
''', "nhl_games.stats(kind, season)")
    t = lit(t, "339: old address out", 'STATS = "https://api.nhle.com/stats/rest/en"\n', "", None)
    t = lit(t, "339: wording", 'print("(model) downloading NHL stats', 'print("(model) reading NHL stats', "(model) reading NHL stats")
    t = lit(t, "339: skater team", '''            "SOG": r.get("shots") or 0, "HIT": 0, "BLK": 0}
''', '''            "SOG": r.get("shots") or 0, "HIT": 0, "BLK": 0, "team": r.get("teamAbbrevs")}
''', '"team": r.get("teamAbbrevs")}')
    t = lit(t, "339: names spelled differently", '''def goalie_table(season):
''', '''def other_spelling(table, p, grp):
    """The one skater on his team and position with the same last name and first letter: ESPN and the NHL spell a few
    first names differently, like Zack and Zachary Bolduc (change 339)."""
    w = norm(p["n"]).split()
    hit = [k for k, v in table.items() if k[1] == grp and v.get("team") == p["t"] and k[0][:1] == w[0][:1] and k[0].split()[-1] == w[-1]]
    return hit[0] if len(hit) == 1 else None


def goalie_table(season):
''', "def other_spelling(")
    t = lit(t, "339: use the other spelling", '''            r = rates(grp, SL.get((key, grp)), ST.get((key, grp)))
''', '''            k = (key, grp)
            if k not in ST and k not in SL and p.get("gp"):
                k = other_spelling(ST, p, grp) or k
            r = rates(grp, SL.get(k), ST.get(k))
''', "k = other_spelling(ST, p, grp) or k")
    t = lit(t, "339: how current the stats are", '''    return {"asof": datetime.now().isoformat(timespec="seconds"), "base": base, "proj": proj, "odds": ODDS}''',
            '''    try:
        import nhl_games
        fresh = nhl_games.health(THIS)
        print(f"(model) player stats through {fresh['through']}, {fresh['behind']} game day(s) of the last two weeks missing")
    except Exception as ex:
        print(f"(model) could not check how current the stats are: {ex}")
        fresh = None
    return {"asof": datetime.now().isoformat(timespec="seconds"), "base": base, "proj": proj, "odds": ODDS, "stats": fresh}''',
            "nhl_games.health(THIS)")
    return t


def signals(t):
    t = lit(t, "339: old address out", 'STATS = "https://api.nhle.com/stats/rest/en"\n', "", None)
    t = lit(t, "339: tables between two dates", '''    exp = f'seasonId={THIS} and gameTypeId=2 and gameDate<="{end} 23:59:59" and gameDate>="{start}"'
    r = requests.get(f"{STATS}/{kind}", params={"limit": -1, "cayenneExp": exp}, headers=HDR, timeout=60)
    r.raise_for_status()
    return r.json().get("data", [])
''', '''    import nhl_games  # change 339: built from the saved games
    return nhl_games.stats(kind, THIS, start, end)
''', "nhl_games.stats(kind, THIS, start, end)")
    t = lit(t, "339: ice time table", '''def toi_rows(exp):
    r = requests.get(f"{STATS}/skater/timeonice", params={"limit": -1, "cayenneExp": exp}, headers=HDR, timeout=60)
    r.raise_for_status()
    out = {}
    for x in r.json().get("data", []):
''', '''def toi_rows(season, start=None, end=None):
    import nhl_games  # change 339
    out = {}
    for x in nhl_games.stats("skater/timeonice", season, start, end):
''', "def toi_rows(season, start=None, end=None):")
    t = lit(t, "339: ice time calls", '''    rec = toi_rows(f'seasonId={THIS} and gameTypeId=2 and gameDate<="{end} 23:59:59" and gameDate>="{start}"')
    cur = toi_rows(f"seasonId={THIS} and gameTypeId=2")
    last = toi_rows(f"seasonId={LAST} and gameTypeId=2")
''', '''    rec, cur, last = toi_rows(THIS, start, end), toi_rows(THIS), toi_rows(LAST)
''', "rec, cur, last = toi_rows(THIS, start, end)")
    t = lit(t, "339: goalie starts", '''    exp = f'seasonId={THIS} and gameTypeId=2 and gameDate<="{end} 23:59:59" and gameDate>="{start}"'
    r = requests.get(f"{STATS}/team/summary", params={"limit": -1, "cayenneExp": exp}, headers=HDR, timeout=60)
    r.raise_for_status()
    team_g = {}
    for x in r.json().get("data", []):
''', '''    team_g = {}
    for x in get_stats("team/summary", start, end):
''', 'for x in get_stats("team/summary", start, end):')
    t = lit(t, "339: team power play", '''                gp[c] = r.get("gamesPlayed") or 0
                v = r.get("powerPlayPct") or 0
                pct[c] = v * 100 if v <= 1 else v
        return pts, gp, pct
''', '''                gp[c] = r.get("gamesPlayed") or 0
        import nhl_games  # change 339: the percentage comes from ESPN's public team page
        pct = nhl_games.power_play(sid)
        return pts, gp, pct
''', "nhl_games.power_play(sid)")
    return t


# ---------- the app: Setup says it when player stats fall behind ----------
def app(t):
    return lit(t, "339: player stats in the source list", '''const src = [["ESPN league", !!E], ["GM model", !!(E && E.model)], ["betting lines",''',
               '''const src = [["ESPN league", !!E], ["player stats", !(E && E.model && E.model.stats && E.model.stats.behind > 1)], ["GM model", !!(E && E.model && Object.keys(E.model.base || {}).length > 99)], ["betting lines",''',
               '["player stats", !(E && E.model')


new_file("nhl_games.py", NHL_GAMES)
edit("ai_engine.py", engine)
edit("ai_learn.py", learn)
edit("gm_model.py", model)
edit("gm_signals.py", signals)
edit(APP, app)
