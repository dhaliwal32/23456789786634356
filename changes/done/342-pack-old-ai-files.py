# changes/342-pack-old-ai-files.py - the AI's saved predictions of days that are over are kept packed, about 50 times smaller with nothing lost (1.5 GB becomes about 30 MB), so every job on GitHub loads the project in seconds instead of 5 minutes: the website is updated every few minutes during games instead of once or twice an hour, the sync has no 20 minute hole every hour, and installs are not cut off any more

READ_OLD = '''def read_rows(path):
    out = []
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        out.append(json.loads(line))
                    except ValueError:
                        pass
    except OSError:
        pass
    return out
'''

READ_NEW = '''def read_rows(path):
    out = []
    for p in (path + ".xz", path):  # change 342: the packed part of a day first, then what is not packed
        try:
            with (lzma.open(p, "rt", encoding="utf-8") if p.endswith(".xz") else open(p, encoding="utf-8")) as f:
                for line in f:
                    line = line.strip()
                    if line:
                        try:
                            out.append(json.loads(line))
                        except ValueError:
                            pass
        except (OSError, EOFError, lzma.LZMAError):
            pass
    return out


# change 342: ai/predictions was 1.5 GB of plain text, and every job on GitHub had to load it first
def pred_days(root):
    """the days with saved predictions, packed (.jsonl.xz) or not (.jsonl)"""
    d = P(root, "predictions")
    return sorted({f.split(".")[0] for f in os.listdir(d) if f.endswith((".jsonl", ".jsonl.xz"))}) if os.path.isdir(d) else []


def pack_days(root, now, budget=90):
    """packs the days that are over. A packed file is read back and compared before the plain one goes"""
    today, t0, n = now.astimezone(ET).date().isoformat(), time.time(), 0
    for day in pred_days(root):
        src = P(root, "predictions", day + ".jsonl")
        if day >= today or not os.path.exists(src):
            continue
        if time.time() - t0 > budget:
            break  # the rest in the next round
        dst, tmp = src + ".xz", src + ".xz.tmp"
        with open(src, "rb") as f:
            raw = f.read()
        if os.path.exists(dst):  # added to after it was packed, or stopped half way
            with lzma.open(dst, "rb") as f:
                old = f.read()
            raw = old if old.endswith(raw) else old + raw
        with lzma.open(tmp, "wb", preset=3) as f:
            f.write(raw)
        with lzma.open(tmp, "rb") as f:
            same = f.read() == raw
        if not same:
            os.remove(tmp)
            raise ValueError(f"{day} did not read back the same, left as it was")
        os.replace(tmp, dst)
        os.remove(src)
        n += 1
    if n:
        print(f"(ai) packed {n} finished days of predictions")
    return n
'''

RUN_OLD = '''    write_json(P(root, "state.json"), state)
    for e in errs:
        print(f"(ai) WARNING {e}")
    return errs
'''

RUN_NEW = '''    write_json(P(root, "state.json"), state)
    try:  # change 342: last, when everything else is saved, and only with time left (the sync stops this script after 300 seconds)
        if time.time() - STARTED < 180:
            pack_days(root, now)
    except Exception as ex:
        errs.append(f"packing: {type(ex).__name__}: {ex}")
    for e in errs:
        print(f"(ai) WARNING {e}")
    return errs
'''

TEST_OLD = '''        errs = run(tmp, later + timedelta(hours=76), fetch, lambda d: [dict(r) for r in stats])
'''

TEST_NEW = '''        plain, before = P(tmp, "predictions", D + ".jsonl"), read_rows(P(tmp, "predictions", D + ".jsonl"))
        check("a day that is not over stays as it is", pack_days(tmp, now) == 0 and os.path.exists(plain))
        errs = run(tmp, later + timedelta(hours=76), fetch, lambda d: [dict(r) for r in stats])
        check("a finished day is packed and nothing is lost", not os.path.exists(plain) and os.path.exists(plain + ".xz")
              and len(before) > 0 and read_rows(plain) == before and pred_days(tmp) == [D])
        append_rows(plain, before[:1])
        check("rows added to a packed day are read and packed too", read_rows(plain) == before + before[:1]
              and pack_days(tmp, later + timedelta(hours=76)) == 1 and read_rows(plain) == before + before[:1])
        with open(plain, "w", encoding="utf-8") as f:
            f.write(json.dumps(before[0], separators=(",", ":")) + "\\n")
        check("stopped half way: no row is counted twice", pack_days(tmp, later + timedelta(hours=76)) == 1
              and read_rows(plain) == before + before[:1])
'''


def engine(t):
    t = lit(t, "342: tools", "import json\nimport math\nimport os\nimport shutil\nimport sys\nimport tempfile\nimport unicodedata\n",
            "import json\nimport lzma\nimport math\nimport os\nimport shutil\nimport sys\nimport tempfile\nimport time\nimport unicodedata\n", "import lzma\n")
    t = lit(t, "342: start time", 'HERE = os.path.dirname(os.path.abspath(__file__))\nUTC = timezone.utc\n',
            'HERE = os.path.dirname(os.path.abspath(__file__))\nSTARTED = time.time()\nUTC = timezone.utc\n', "STARTED = time.time()\n")
    t = lit(t, "342: read packed days", READ_OLD, READ_NEW, "def pack_days(root, now")
    t = lit(t, "342: results: every day", '''    for fn in sorted(os.listdir(pred_dir), reverse=True):  # change 339: newest first, so old days never hold up last night
        if not fn.endswith(".jsonl"):
            continue
        day = fn[:-6]
''', '''    for day in reversed(pred_days(root)):  # change 339: newest first, so old days never hold up last night
''', "for day in reversed(pred_days(root)):")
    t = lit(t, "342: report: every day", '''    days = sorted(fn[:-6] for fn in os.listdir(pred_dir) if fn.endswith(".jsonl")) if os.path.isdir(pred_dir) else []
''', '''    days = pred_days(root)
''', "    days = pred_days(root)\n")
    t = lit(t, "342: pack at the end", RUN_OLD, RUN_NEW, "change 342: last, when everything else is saved")
    return lit(t, "342: own tests", TEST_OLD, TEST_NEW, "a finished day is packed and nothing is lost")


def combo(t):
    t = lit(t, "342: tools", "import glob\nimport json\nimport math\n", "import glob\nimport json\nimport lzma\nimport math\n", "import lzma\n")
    return lit(t, "342: read packed days", '''    for f in sorted(glob.glob(os.path.join(root, "ai", "predictions", "*.jsonl"))):
        try:
            with open(f, encoding="utf-8") as fh:
''', '''    for f in sorted(glob.glob(os.path.join(root, "ai", "predictions", "*.jsonl")) + glob.glob(os.path.join(root, "ai", "predictions", "*.jsonl.xz"))):  # change 342: finished days are packed
        try:
            with (lzma.open(f, "rt", encoding="utf-8") if f.endswith(".xz") else open(f, encoding="utf-8")) as fh:
''', "change 342: finished days are packed")


edit("ai_engine.py", engine)
edit("gm_combo.py", combo)
