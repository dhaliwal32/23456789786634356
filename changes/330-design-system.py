# changes/330-design-system.py - one design system for the whole app: 10 text sizes, 5 corner roundings, even spacing, 3 shadows, even-width digits everywhere; same colours (--ink, --mute, --line, --accent, --good, --bad) and fonts (Inter, Newsreader)

# Every CSS text size snaps to this scale (px -> token)
FS = {9: 10, 9.5: 10, 10: 10, 10.5: 11, 11: 11, 11.5: 12, 12: 12, 12.5: 13, 13: 13, 13.5: 14, 14: 14, 14.5: 14,
      15: 16, 16: 16, 17: 18, 18: 18, 19: 20, 20: 20, 22: 24, 24: 24, 26: 24, 30: 30}
# Every single-value corner rounding snaps to this scale
RAD = {2: "xs", 3: "xs", 4: "xs", 5: "xs", 6: "sm", 7: "sm", 8: "sm", 9: "sm", 10: "md", 12: "md",
       14: "lg", 16: "lg", 18: "lg", 99: "pill", 999: "pill"}

TOKENS = r'''  /* change 330 (install.py): design system. Change values here, not in single rules. */
  :root {
    --fs-10:10px; --fs-11:11px; --fs-12:12px; --fs-13:13px; --fs-14:14px; --fs-16:16px; --fs-18:18px; --fs-20:20px; --fs-24:24px; --fs-30:30px;
    --r-xs:4px; --r-sm:8px; --r-md:12px; --r-lg:16px; --r-pill:999px;
    --sh-ring: inset 0 0 0 1px var(--line);
    --sh-1: 0 1px 2px rgba(0,0,0,.35);
    --sh-2: 0 12px 32px -12px rgba(0,0,0,.65), 0 2px 6px rgba(0,0,0,.3);
    --sh-stick: 8px 0 8px -8px rgba(0,0,0,.45);
    --ease: cubic-bezier(.2,.8,.2,1);
  }
  html[data-theme="light"] { --sh-1: 0 1px 2px rgba(0,0,0,.08); --sh-2: 0 12px 32px -12px rgba(0,0,0,.22), 0 2px 6px rgba(0,0,0,.06); --sh-stick: 8px 0 8px -8px rgba(0,0,0,.12); }
  /* even-width digits everywhere so columns line up */
  body, button, input, select, textarea, table { font-variant-numeric: tabular-nums; font-feature-settings: "tnum" 1, "cv11" 1; }
  ::selection { background: var(--accentSoft); color: var(--ink); }
  :focus-visible { outline: 2px solid var(--ink); outline-offset: 2px; border-radius: var(--r-xs); }
  * { scrollbar-color: var(--line2) transparent; }
</style>'''


def tokens(css):
    def fs(m):
        v = float(m.group(1))
        v = int(v) if v == int(v) else v
        return "font-size: var(--fs-%d)" % FS[v] if v in FS else m.group(0)
    css = re.sub(r"font-size:\s*(\d+(?:\.\d+)?)px", fs, css)

    def rad(m):
        v = int(m.group(1))
        return "border-radius: var(--r-%s)%s" % (RAD[v], m.group(2)) if v in RAD else m.group(0)
    css = re.sub(r"border-radius:\s*(\d+)px(\s*(?:!important)?\s*[;}])", rad, css)

    # spacing: odd pixel values (3, 5, 7 ...) go up to the next even one; 1px hairlines stay
    def even(m):
        return m.group(1) + re.sub(r"(?<![\d.])(\d+)px", lambda n: "%dpx" % (int(n.group(1)) + 1) if int(n.group(1)) % 2 and int(n.group(1)) > 1 else n.group(0), m.group(2))
    css = re.sub(r"((?<![\w-])(?:padding|margin|gap|row-gap|column-gap)(?:-[a-z]+)?\s*:\s*)([^;}]*)", even, css)

    css = css.replace("box-shadow: inset 0 0 0 1px var(--line);", "box-shadow: var(--sh-ring);")
    css = css.replace("box-shadow: 8px 0 8px -8px rgba(0,0,0,.45)", "box-shadow: var(--sh-stick)")
    return css


def change(t):
    if "change 330 (install.py)" in t:
        print("  330: already done")
        return t
    a = t.index("<style>")
    b = t.index("</style>")
    if t.count("<style>") != 1 or t.count("</style>") != 1:
        fail("330: expected one style block")
    t = t[:a] + tokens(t[a:b]) + t[b:]
    t = lit(t, "330: tokens", "</style>", TOKENS, "change 330 (install.py)")
    return t


edit(APP, change)
