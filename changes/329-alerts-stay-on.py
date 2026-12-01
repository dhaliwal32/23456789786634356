# changes/329-alerts-stay-on.py - phone alerts stay on (Kuvar, Dec 1: "alerts were turned off on my phone but i never turned them off", 5 times since Nov 14): when the app opens and the phone has dropped its alert sign-up, it signs up again by itself and makes sure GitHub has it; if it cannot (the iPhone wants a tap, or alerts are blocked), a strip at the top says "Alerts are off on this phone" with a Turn on button

APP = "fantasy-gm.html"

NEW_CSS = r'''  /* change 329 (install.py) */
  .gx-pf329 { display: flex; align-items: center; gap: 10px; padding: 10px 16px; background: var(--card); border-bottom: 1px solid var(--line2); font-size: 13.5px; color: var(--ink); animation: gx288-in .26s cubic-bezier(.2,.8,.2,1); }
  .gx-pf329 > i { flex-shrink: 0; width: 8px; height: 8px; border-radius: 50%; background: var(--warn); }
  .gx-pf329 > span { flex: 1; min-width: 0; }
  .gx-pf329 > span em { display: block; font-style: normal; font-size: 12px; color: var(--mute); }
  .gx-pf329 > button { flex-shrink: 0; height: 34px; padding: 0 12px; border-radius: 9px; font-size: 13px; font-weight: 600; }
  .gx-pf329 > button.on { background: var(--ink); color: var(--card); }
  .gx-pf329 > button.no { color: var(--mute); padding: 0 4px; font-weight: 400; }
  .gx-pf329 > button:disabled { opacity: .5; }
</style>'''

HELPERS = r'''// ---------- change 329: phone alerts stay on by themselves (install.py) ----------
const GX_PUSH_ON329 = "gx-push-on329"; // "1" = Kuvar turned alerts on on this device and never turned them off
const GX_PUSH_CHK329 = "gx-push-chk329"; // last day + sign-up checked against GitHub
const gxLs329 = (k, v) => { try { if (v === undefined) return localStorage.getItem(k) || ""; if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) {} return ""; };
// make sure this device is signed up for alerts. tap = called from a button (the iPhone only asks from a tap).
// result: "on", "ask" (needs a tap), "blocked", "nokey", "fail"
const gxPushFix329 = (tap) => {
  if (!gxPushOk278()) return Promise.resolve("fail");
  const ios = /iPhone|iPad|iPod/.test(navigator.userAgent || "");
  let P;
  if (Notification.permission === "granted") P = Promise.resolve("granted");
  else if (Notification.permission === "denied") return Promise.resolve("blocked");
  else if (!tap) return Promise.resolve("ask");
  else { try { P = Promise.resolve(Notification.requestPermission()); } catch (e) { P = Promise.resolve("denied"); } }
  let made = false;
  return P.then((perm) => {
    if (perm !== "granted") throw new Error("blocked");
    return navigator.serviceWorker.register("sw.js").then(() => navigator.serviceWorker.ready);
  }).then((reg) => reg.pushManager.getSubscription().then((sub) => {
    if (sub) return sub;
    return fetch("push_key.json?t=" + Date.now(), { cache: "no-store" }).then((r) => { if (!r.ok) throw new Error("notready"); return r.json(); })
      .then((k) => reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: gxPushBytes278(k.key) }))
      .then((s) => { made = true; return s; }, (e) => { if (e && e.message === "notready") throw e; throw new Error(tap ? "fail" : "ask"); });
  })).then((sub) => {
    const day = new Date().toISOString().slice(0, 10);
    if (!made && gxLs329(GX_PUSH_CHK329) === day + "|" + sub.endpoint) return "on";
    const key = gxSyncKey();
    if (!key) return "nokey";
    const row = { endpoint: sub.endpoint, p256dh: gxPushStr278(sub.getKey("p256dh")), auth: gxPushStr278(sub.getKey("auth")), name: ios ? "iPhone" : "Computer", at: new Date().toISOString() };
    // read first: only save when GitHub does not have this sign-up (no new save every day)
    return fetch(GX_PUSH_API278 + "?ref=main&t=" + Date.now(), { headers: { Authorization: "Bearer " + key, Accept: "application/vnd.github+json" }, cache: "no-store" })
      .then((r) => (r.ok ? r.json() : null)).then((j) => {
        let cur = [];
        try { cur = (JSON.parse(gxUnB64(j.content)).subs) || []; } catch (e) {}
        if (j && cur.some((x) => x.endpoint === row.endpoint)) return true;
        return gxPushSave278((c) => c.filter((x) => x.endpoint !== row.endpoint).concat([row]).slice(-6));
      })
      .then(() => { gxLs329(GX_PUSH_CHK329, day + "|" + sub.endpoint); gxLs329(GX_PUSH_ON329, "1"); return "on"; });
  }).catch((e) => {
    const m = (e && e.message) || "";
    return m === "blocked" ? "blocked" : m === "ask" ? "ask" : m === "nokey" ? "nokey" : "fail";
  });
};
// the strip at the top: only for a device where alerts were on and are now off
function GxPushFix329() {
  const [st, setSt] = useState(""); // "", ask, blocked, nokey
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState("");
  const ios = /iPhone|iPad|iPod/.test(navigator.userAgent || "");
  useEffect(() => {
    let dead = false;
    const check = () => {
      if (document.visibilityState === "hidden" || !gxPushOk278()) return;
      if (gxLs329(GX_PUSH_ON329) !== "1") {
        // alerts turned on before this change: remember them once the sign-up is seen
        navigator.serviceWorker.getRegistration().then((reg) => (reg ? reg.pushManager.getSubscription() : null))
          .then((sub) => { if (sub && Notification.permission === "granted") gxLs329(GX_PUSH_ON329, "1"); }).catch(() => {});
        return;
      }
      gxPushFix329(false).then((r) => { if (!dead) setSt(r === "on" || r === "fail" ? "" : r); });
    };
    check();
    document.addEventListener("visibilitychange", check);
    return () => { dead = true; document.removeEventListener("visibilitychange", check); };
  }, []);
  if (!st) return null;
  const fix = () => {
    setBusy(true); setMsg("");
    gxPushFix329(true).then((r) => {
      if (r === "on") { setSt(""); return; }
      setSt(r === "fail" ? st : r);
      if (r === "fail") setMsg("That did not work. Try again in a minute.");
    }).then(() => setBusy(false));
  };
  const sub = msg || (st === "blocked" ? "Allow them in " + (ios ? "iPhone Settings, Notifications, Islands GM." : "your browser's site settings.")
    : st === "nokey" ? "Turn on Sync between devices first (Setup, More, Data and backup)." : "You will miss line and injury alerts until it is back on.");
  return (
    <div className="gx-pf329" data-gx="329">
      <i></i>
      <span>{"Alerts are off on this " + (ios ? "phone" : "device")}<em>{sub}</em></span>
      {st === "ask" ? <button type="button" className="on" disabled={busy} onClick={fix}>{busy ? "Working..." : "Turn on"}</button> : null}
      <button type="button" className="no" onClick={() => setSt("")}>Not now</button>
    </div>
  );
}
'''

ROOT = 'ReactDOM.createRoot(document.getElementById("root")).render(<App />);'

BAR_OLD = '''The automatic sync may have stopped.</div>
      )}
'''
BAR_NEW = '''The automatic sync may have stopped.</div>
      )}
      <GxPushFix329 />{/* change 329 */}
'''

ON_OLD = '''.then(() => { setSt("on"); setMsg("On. Tap Send a test to try it."); })'''
ON_NEW = '''.then(() => { setSt("on"); setMsg("On. Tap Send a test to try it."); gxLs329(GX_PUSH_ON329, "1"); /* change 329 */ })'''
OFF_OLD = '''.then(() => { setSt("off"); setMsg("Off on this device."); })'''
OFF_NEW = '''.then(() => { setSt("off"); setMsg("Off on this device."); gxLs329(GX_PUSH_ON329, null); /* change 329: he turned them off, no strip */ })'''


def app(t):
    t = lit(t, "329: styles", "</style>", NEW_CSS, "change 329 (install.py)")
    t = lit(t, "329: helpers", ROOT, HELPERS + ROOT, "change 329: phone alerts stay on")
    t = lit(t, "329: strip at the top", BAR_OLD, BAR_NEW, "<GxPushFix329 />")
    t = lit(t, "329: remember on", ON_OLD, ON_NEW, 'gxLs329(GX_PUSH_ON329, "1"); /* change 329 */')
    t = lit(t, "329: forget on turn off", OFF_OLD, OFF_NEW, "change 329: he turned them off")
    return t


edit(APP, app)
