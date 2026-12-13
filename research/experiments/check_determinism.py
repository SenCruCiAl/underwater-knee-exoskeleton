"""
Determinism check: rerun three stored E5 cases (one each from E2, E3 and E4) and compare every numeric output with
results/e5_robustness.json. Exits 1 if any value differs by more than 1e-9 (relative).

    python check_determinism.py      (~1 min)  ->  results/determinism_check.json
"""
import json
import os
import sys
from multiprocessing import Pool

from e5_robustness import job, specs
from exp_common import OUT

CASES = [("E2", "HX711 @ 10 SPS", 1), ("E3", "ICM-42688-P tau 0.5 s", 2), ("E4", "12-bit", 3)]


def main():
    stored = {(r["group"], r["case"], r["seed"]): r
              for r in json.load(open(os.path.join(OUT, "e5_robustness.json")))["rows"]}
    todo = [s for s in specs() if (s[0], s[1], s[2]) in CASES]
    assert len(todo) == len(CASES), "a check case is missing from E5's specs"
    with Pool(len(todo)) as p:
        new = p.map(job, todo)
    out, worst = [], 0.0
    for r in new:
        ref = stored[(r["group"], r["case"], r["seed"])]
        for k, v in r.items():
            if isinstance(v, (int, float)) and isinstance(ref.get(k), (int, float)):
                d = abs(v - ref[k])
                rel = d / max(abs(ref[k]), 1e-12)
                worst = max(worst, rel)
                out.append(dict(group=r["group"], case=r["case"], seed=r["seed"], key=k, stored=ref[k], rerun=v,
                                abs_diff=d, rel_diff=rel))
    json.dump(dict(max_rel_diff=worst, n_values=len(out), values=out), open(os.path.join(OUT, "determinism_check.json"), "w"),
              indent=1, default=float)
    print(f"{len(out)} values from {len(new)} cases; max relative difference {worst:.3g}")
    sys.exit(0 if worst <= 1e-9 else 1)


if __name__ == "__main__":
    main()
