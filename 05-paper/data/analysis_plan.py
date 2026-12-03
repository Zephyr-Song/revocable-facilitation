#!/usr/bin/env python3
"""Frozen analysis pipeline for the RFA preregistered study (v1.0).

Runs on any CSV with the schema of `simulated_results.csv` (same column names).
Currently exercised with [SIMULATED] data to verify the pipeline; when real
data arrive, replace the CSV and rerun unchanged. No result is claimed here.

Implements preregistration-v1.md §6:
  - group-level one-way ANOVA + permutation p
  - planned contrasts C vs A, C vs B
  - Holm correction across three primary families
  - non-inferiority check for H3b (margin = 0.5 SD, preregistered)
  - Cohen's d with 95% CI via Welch
  - Cohen's kappa for coder agreement

stdlib + numpy only, so it runs on the same zero-dependency host as the rest.
"""
from __future__ import annotations

import csv
import math
import sys
from collections import defaultdict
from pathlib import Path

try:
    import numpy as np
except ImportError:
    sys.exit("numpy required: pip install numpy (or use the 3.12 venv)")

HERE = Path(__file__).resolve().parent
PRIMARY = ["freedom_to_refuse", "unwanted_exposure", "coordination_cost_pct"]
NONINF = ["info_consideration", "decision_quality"]
MARGIN_SD = 0.5  # preregistered, before data collection

# Both the simulated file (A_no_protocol / B_grant_only / C_full_rfa) and
# the preregistration's short labels (A / B / C) are accepted.
COND_MAP = {
    "A": "A", "A_no_protocol": "A",
    "B": "B", "B_grant_only": "B",
    "C": "C", "C_full_rfa": "C", "C_revocable": "C",
}


def load(path: Path):
    with path.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError("empty CSV")
    return rows


def groups(rows, metric):
    out = defaultdict(list)
    for r in rows:
        try:
            label = COND_MAP.get(r["condition"])
            if label is None:
                continue
            out[label].append(float(r[metric]))
        except (KeyError, ValueError):
            continue
    return {k: np.array(v, dtype=float) for k, v in out.items()}


def welch_ci(a, b, conf=0.95):
    """CI for mean(a)-mean(b), Welch-Satterthwaite df."""
    na, nb = len(a), len(b)
    va, vb = a.var(ddof=1), b.var(ddof=1)
    se = math.sqrt(va / na + vb / nb)
    df = (va / na + vb / nb) ** 2 / (
        (va / na) ** 2 / (na - 1) + (vb / nb) ** 2 / (nb - 1)
    )
    tcrit = 1.96 if df > 30 else 2.0  # conservative small-sample approximation
    d = a.mean() - b.mean()
    return d, d - tcrit * se, d + tcrit * se, df


def cohens_d(a, b):
    na, nb = len(a), len(b)
    pooled = math.sqrt(((na - 1) * a.var(ddof=1) + (nb - 1) * b.var(ddof=1)) / (na + nb - 2))
    return (a.mean() - b.mean()) / pooled if pooled else 0.0


def oneway_anova(gs):
    allv = np.concatenate(list(gs.values()))
    grand = allv.mean()
    k = len(gs)
    n = len(allv)
    ssb = sum(len(v) * (v.mean() - grand) ** 2 for v in gs.values())
    ssw = sum(((v - v.mean()) ** 2).sum() for v in gs.values())
    F = (ssb / (k - 1)) / (ssw / (n - k)) if ssw else float("inf")
    return F, k - 1, n - k


def perm_p(gs, n_perm=20000, seed=20270407):
    """Permutation p for the omnibus F, group-label shuffling."""
    rng = np.random.default_rng(seed)
    allv = np.concatenate(list(gs.values()))
    sizes = [len(v) for v in gs.values()]
    observed, _, _ = oneway_anova(gs)
    count = 0
    for _ in range(n_perm):
        shuffled = rng.permutation(allv)
        parts, start = {}, 0
        for name, size in zip(gs, sizes):
            parts[name] = shuffled[start : start + size]
            start += size
        F, _, _ = oneway_anova(parts)
        if F >= observed:
            count += 1
    return (count + 1) / (n_perm + 1)


def holm(pvals):
    """Holm step-down adjusted p-values, input dict name->p."""
    order = sorted(pvals, key=pvals.get)
    out, running = {}, 0.0
    for i, name in enumerate(order):
        m = len(order)
        adj = min(1.0, (m - i) * pvals[name])
        running = max(running, adj)
        out[name] = running
    return out


def cohens_kappa(coder_a, coder_b):
    labels = sorted(set(coder_a) | set(coder_b))
    n = len(coder_a)
    if n == 0:
        return float("nan")
    po = sum(a == b for a, b in zip(coder_a, coder_b)) / n
    pe = sum(
        (sum(x == lab for x in coder_a) / n) * (sum(x == lab for x in coder_b) / n)
        for lab in labels
    )
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def main(path: Path):
    rows = load(path)
    print(f"source: {path}  rows={len(rows)}")
    print("WARNING: verify this is REAL data before quoting any number below.\n")

    raw_p, effects = {}, {}
    for metric in PRIMARY:
        gs = groups(rows, metric)
        if set(gs) < {"A", "C"}:
            print(f"{metric}: missing A or C condition; skipped")
            continue
        F, df1, df2 = oneway_anova(gs)
        p = perm_p(gs)
        raw_p[metric] = p
        d, lo, hi, _ = welch_ci(gs["C"], gs["A"])
        effects[metric] = (d, lo, hi)
        print(f"{metric}: F({df1},{df2})={F:.3f}, perm p={p:.4f}")
        print(f"  C-A diff={d:.3f} 95%CI[{lo:.3f},{hi:.3f}] d={cohens_d(gs['C'],gs['A']):.3f}")

    adj = holm(raw_p)
    print("\nHolm-adjusted primary p:")
    for k, v in adj.items():
        print(f"  {k}: {v:.4f}")

    print("\nNon-inferiority (C not worse than A by > 0.5 SD):")
    for metric in NONINF:
        gs = groups(rows, metric)
        if set(gs) < {"A", "C"}:
            continue
        a, c = gs["A"], gs["C"]
        sd = math.sqrt((a.var(ddof=1) + c.var(ddof=1)) / 2)
        margin = MARGIN_SD * sd
        diff, lo, hi, _ = welch_ci(a, c)  # positive = A better than C
        ok = hi < margin
        print(f"  {metric}: A-C={diff:.3f} upper95={hi:.3f} margin={margin:.3f} -> {'PASS' if ok else 'NOT ESTABLISHED'}")

    print("\nSystem verification (H4): refusal respected rate should be 100%")
    if "refusal_respected_rate" in rows[0]:
        vals = []
        for r in rows:
            try:
                v = float(r["refusal_respected_rate"])
                if not math.isnan(v):
                    vals.append(v)
            except (ValueError, TypeError):
                continue
        if vals:
            print(f"  reported refusal_respected_rate: n={len(vals)}, "
                  f"mean={np.mean(vals):.3f}, min={np.min(vals):.3f}")
        else:
            print("  refusal_respected_rate present but empty (NaN in simulation)")
    else:
        print("  no refusal_respected_rate column; check event logs")


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "simulated_results.csv"
    main(target)
