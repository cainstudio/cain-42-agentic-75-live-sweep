#!/usr/bin/env python3
"""Sweep all 75 live Agentic-75 engines on cainstudio.online. Standard library only.
For every product: fetch its published case list, run up to 4 cases (both verdict kinds when available)
through the live engine, and compare the live verdict with the published expected verdict.
The API allows 30 calls a minute per address, so a full sweep takes about 11 minutes.
    python3 sweep_agentic75.py out.json
"""
import json, sys, time, urllib.request, urllib.error
B = "https://cainstudio.online/api/v1/agentic-products"
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"user-agent": "cain42-a75-sweep/1"}), timeout=40) as r: return json.loads(r.read())
def post(u, body):
    req = urllib.request.Request(u, data=json.dumps(body).encode(), method="POST", headers={"content-type": "application/json", "user-agent": "cain42-a75-sweep/1"})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=40) as r: return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(20); continue
            t = e.read()
            try: return e.code, json.loads(t)
            except Exception: return e.code, t.decode(errors="replace")[:200]
    return 429, "rate limited"
idx = get(B + "/try"); out = {"run_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "count": idx["count"], "products": []}
calls = 0
for p in sorted(idx["products"], key=lambda p: p["rank"]):
    d = get(f"{B}/{p['sku']}/try"); cl = d["case_list"]; calls += 1
    by = {}
    for c in cl: by.setdefault(c["expected"], []).append(c)
    pick = []
    for v in sorted(by):
        pick += by[v][:2]
    pick = pick[:4]
    runs = []
    for c in pick:
        st, r = post(f"{B}/{p['sku']}/review", {"case": c["name"]}); calls += 1
        runs.append({"case": c["name"], "expected": c["expected"], "http": st, "verdict": r.get("verdict") if isinstance(r, dict) else None,
                     "checks": len(r.get("checks", [])) if isinstance(r, dict) else None, "signed": r.get("signed") if isinstance(r, dict) else None})
        time.sleep(2.1)
    out["products"].append({"sku": p["sku"], "name": p["name"], "engine": p["engine"], "cases_published": len(cl),
                            "rules_sha256": d.get("rules_sha256"), "runs": runs})
    print(p["sku"], [(x["expected"], x["verdict"]) for x in runs], flush=True)
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else "a75_sweep.json", "w"), indent=1)
ok = sum(x["verdict"] == x["expected"] for p in out["products"] for x in p["runs"]); n = sum(len(p["runs"]) for p in out["products"])
print(f"\n{ok}/{n} live verdicts matched the published expectation across {len(out['products'])} engines")
