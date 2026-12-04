#!/usr/bin/env python3
"""Re-score a recorded Agentic-75 sweep. Standard library only.  python3 score_sweep.py EVAL_RECORD.json"""
import json, sys
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "EVAL_RECORD.json"))
runs = [(p["sku"], x) for p in d["products"] for x in p["runs"]]
bad = [(s, x) for s, x in runs if x["verdict"] != x["expected"] or x["http"] != 200]
kinds = {x["expected"] for _, x in runs}
print(f"{len(d['products'])} engines, {len(runs)} live cases, {len(kinds)} distinct verdict kinds")
print(f"{len(runs) - len(bad)}/{len(runs)} live verdicts matched the published expectation")
for s, x in bad: print("  MISMATCH", s, x["case"], x["expected"], "->", x["verdict"], x["http"])
both = sum(len({x['expected'] for x in p['runs']}) >= 2 for p in d["products"])
print(f"{both}/{len(d['products'])} engines were tested on at least two different verdicts (a pass and a refusal)")
sys.exit(0 if not bad else 1)
