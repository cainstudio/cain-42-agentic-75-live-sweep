# 75 live governance engines, swept from the outside: 259/259

**CAIN-42 is an AGI–RSI superorganism on a Byzantine trust fabric. It doesn't read prompts; it gates actions.**
Main repo: [CAIN-42-Superorganism](https://github.com/cainstudio/CAIN-42-Superorganism) · **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

The Agentic 75 are 75 products, one for each of the defining agentic-AI developments of 2026: long-run coding attestations, wallet and checkout mandates, memory authority, credential brokers, delegation measurement, and more. Each has a live engine with published rules and a published list of test cases, each with the verdict it should reach.

We ran **every one of the 75 live engines** on cases of **both kinds**: a record that should pass and a record that should be refused.

| | Result |
|---|---|
| Engines swept | **75/75** |
| Live cases run | **259** (1,568 cases published in total) |
| Live verdict = published expectation | **259/259** |
| Engines tested on both a pass and a refusal | **75/75** |
| Distinct verdict kinds exercised | 33 (SOUND/UNSOUND, COMPLIANT/NON_COMPLIANT, BLOCKED, NOT_CONTAINED, VERIFIED/NOT_VERIFIED, ALLOW/DENY, …) |
| HTTP errors | 0 |

```bash
git clone --depth 1 https://github.com/cainstudio/cain-42-agentic-75-live-sweep && cd cain-42-agentic-75-live-sweep
python3 score_sweep.py EVAL_RECORD.json          # re-score our recorded run
python3 sweep_agentic75.py my_run.json && python3 score_sweep.py my_run.json   # ~11 min live (30 calls/min limit)
```

Each engine's rules file is pinned by SHA-256 in the record (`rules_sha256`), so a later run can tell whether the rules changed.

## Honest status
- This checks that each live engine reaches the verdict **its own published cases** say it should. The cases and the expectations are written by the CAIN-42 team; this is a consistency and liveness check, not an independent benchmark of how good the rules are.
- Trial results are **unsigned** (signed deliveries come from the operator CLI). The engines review the record you send; they do not connect to your systems or prove the record is true.
- Up to 4 cases per engine, not all 1,568. Engine source is not published (FIRME AI CORPORATION IP). No third-party audit.
