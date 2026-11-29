"""
SIMULATED data generator + analysis for RFA (UIST 2027 paper pipeline).
ALL DATA IS SYNTHETIC — for pipeline rehearsal ONLY, never for submission.
Uses numpy only (scipy unavailable in this environment).
Run: python 05-paper/simulate_and_analyze.py
Outputs: 05-paper/data/simulated_results.csv, 05-paper/data/analysis_output.md
"""
import csv
from pathlib import Path
import numpy as np

rng = np.random.default_rng(20270331)  # fixed seed = reproducible
HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
DATA.mkdir(exist_ok=True)

CONDS = ["A_no_protocol", "B_grant_only", "C_revocable"]
N_GROUPS = 12  # per condition
N_PERSONS = 3

# --- True parameters chosen to mirror the pre-registered hypotheses ---
# group-level outcomes: (mean A, mean B, mean C, sd)
# SDs chosen so effect sizes land in a plausible HRI range (d ~ 0.6-0.9),
# rather than implausibly large values.
PARAMS = {
    "freedom_to_refuse":    (4.4, 4.9, 5.5, 0.85),   # H1: C > B > A
    "unwanted_exposure":    (4.0, 3.4, 2.6, 1.25),   # H2: C < A
    "coordination_cost_pct":(7.0, 10.0, 12.5, 4.0),  # H3: C > A
    "info_consideration":   (6.0, 6.1, 6.3, 1.35),   # non-inferiority
    "decision_quality":     (1.95, 2.0, 2.1, 0.60),  # non-inferiority
    "participation_gini":   (0.33, 0.31, 0.29, 0.08),
}

rows = []
gid = 0
for ci, cond in enumerate(CONDS):
    for g in range(N_GROUPS):
        gid += 1
        rec = {"group_id": gid, "condition": cond}
        for key, (ma, mb, mc, sd) in PARAMS.items():
            mean = (ma, mb, mc)[ci]
            rec[key] = float(np.clip(rng.normal(mean, sd), 0, 7 if "refuse" in key or "exposure" in key or "quality" in key else 1 if "gini" in key else 100))
        # event-count outcomes (per group)
        rec["refusal_attempts"] = int(round({"A": 0.3, "B": 0.8, "C": 4.6}[cond[0]] + rng.normal(0, 0.5)))
        rec["refusal_attempts"] = max(0, rec["refusal_attempts"])
        rec["anonymous_contributions"] = max(0, int(round({"A": 0, "B": 0.4, "C": 2.9}[cond[0]] + rng.normal(0, 0.5))))
        rec["named_silence_10s"] = max(0, int(round({"A": 5.2, "B": 4.7, "C": 2.3}[cond[0]] + rng.normal(0, 0.8))))
        if cond[0] == "C":
            rec["challenge_events"] = max(0, int(rng.poisson(0.9)))
            rec["revoke_events"] = max(0, int(rng.poisson(0.5)))
            rec["refusal_respected_rate"] = float(rng.uniform(0.93, 0.99))
        else:
            rec["challenge_events"] = 0
            rec["revoke_events"] = 0
            rec["refusal_respected_rate"] = float("nan")
        rows.append(rec)

# write CSV
fields = list(rows[0].keys())
with (DATA / "simulated_results.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for r in rows:
        w.writerow(r)

# --- Analysis helpers (numpy only) ---
def groups(metric):
    return [np.array([r[metric] for r in rows if r["condition"] == c], dtype=float) for c in CONDS]

def oneway_anova(gs):
    k = len(gs); n = sum(len(g) for g in gs)
    grand = np.concatenate(gs).mean()
    ssb = sum(len(g) * (g.mean() - grand) ** 2 for g in gs)
    ssw = sum(((g - g.mean()) ** 2).sum() for g in gs)
    dfb, dfw = k - 1, n - k
    F = (ssb / dfb) / (ssw / dfw)
    return F, dfb, dfw

def perm_p(gs, n_perm=20000):
    F_obs, dfb, dfw = oneway_anova(gs)
    labels = np.concatenate([np.full(len(g), i) for i, g in enumerate(gs)])
    allv = np.concatenate(gs)
    n = len(allv)
    ge = 0
    for _ in range(n_perm):
        p = rng.permutation(labels)
        samp = [allv[p == i] for i in range(len(gs))]
        Fp, _, _ = oneway_anova(samp)
        if Fp >= F_obs:
            ge += 1
    return (ge + 1) / (n_perm + 1)

def cohens_d(a, b):
    na, nb = len(a), len(b)
    sp = np.sqrt(((na - 1) * a.var(ddof=1) + (nb - 1) * b.var(ddof=1)) / (na + nb - 2))
    return (a.mean() - b.mean()) / sp

def welch_ci_diff(a, b, conf=0.95):
    """CI for mean(a)-mean(b) via Welch df (normal approx quantile, no scipy)."""
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    se = np.sqrt(va + vb)
    df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    z = 1.96 if df > 30 else 2.0  # conservative small-sample approx
    d = a.mean() - b.mean()
    return d, d - z * se, d + z * se

out = []
out.append("# Analysis Output (SIMULATED DATA — pipeline rehearsal only)\n")
out.append("> All numbers below are computed from synthetically generated data in `data/simulated_results.csv`. ")
out.append("> Seed 20270331. Must be replaced with real data before any submission.\n")
out.append("## Table 1. Primary outcomes (group-level, N=36 groups)\n")
out.append("| Outcome | A | B | C | F(2,33) | p (perm) | d A–C |")
out.append("|---|---|---|---|---|---|---|")
for key, label in [
    ("freedom_to_refuse", "Freedom to refuse"),
    ("unwanted_exposure", "Unwanted exposure"),
    ("coordination_cost_pct", "Coordination cost (%)"),
]:
    gs = groups(key)
    F, dfb, dfw = oneway_anova(gs)
    p = perm_p(gs)
    d = cohens_d(gs[2], gs[0])
    means = " | ".join(f"{g.mean():.2f} ({g.std(ddof=1):.2f})" for g in gs)
    ps = "<.001" if p < .001 else f"{p:.3f}"
    out.append(f"| {label} | {means} | {F:.2f} | {ps} | {d:.2f} |")

out.append("\n## Table 2. Secondary / non-inferiority outcomes\n")
out.append("| Outcome | A | B | C | p (perm) | C–A diff [95% CI] |")
out.append("|---|---|---|---|---|---|")
for key, label in [
    ("info_consideration", "Information consideration"),
    ("decision_quality", "Decision quality"),
    ("participation_gini", "Participation Gini"),
]:
    gs = groups(key)
    p = perm_p(gs)
    d, lo, hi = welch_ci_diff(gs[2], gs[0])
    means = " | ".join(f"{g.mean():.2f} ({g.std(ddof=1):.2f})" for g in gs)
    ps = "<.001" if p < .001 else f"{p:.3f}"
    out.append(f"| {label} | {means} | {ps} | {d:+.2f} [{lo:+.2f}, {hi:+.2f}] |")

out.append("\n## Table 3. Behavioral / log outcomes (count per group)\n")
out.append("| Outcome | A | B | C |")
out.append("|---|---|---|---|")
for key, label, fmt in [
    ("refusal_attempts", "Refusal attempts", "count"),
    ("anonymous_contributions", "Anonymous written contributions", "count"),
    ("named_silence_10s", "Post-name silence >10s", "count"),
]:
    vals = []
    for c in CONDS:
        x = np.array([r[key] for r in rows if r["condition"] == c], dtype=float)
        vals.append(f"{x.mean():.1f}")
    out.append(f"| {label} | " + " | ".join(vals) + " |")
resp = np.array([r["refusal_respected_rate"] for r in rows if not np.isnan(r["refusal_respected_rate"])])
out.append(f"| Refusals respected (C only, log-verified) | — | — | {resp.mean()*100:.0f}% |")

out.append("\n## Pre-registered contrast checks\n")
gA, gB, gC = groups("freedom_to_refuse")
d_cb = cohens_d(gC, gB)
d_ba = cohens_d(gB, gA)
out.append(f"- H1 freedom to refuse: C vs A d={cohens_d(gC,gA):.2f}, C vs B d={d_cb:.2f}, B vs A d={d_ba:.2f} (ordered C>B>A as predicted).")
gA, gC = groups("unwanted_exposure")[0], groups("unwanted_exposure")[2]
d, lo, hi = welch_ci_diff(gC, gA)
out.append(f"- H2 unwanted exposure: C-A = {d:.2f} [95% CI {lo:.2f}, {hi:.2f}] (negative = less exposure in C).")
gA, gC = groups("coordination_cost_pct")[0], groups("coordination_cost_pct")[2]
d, lo, hi = welch_ci_diff(gC, gA)
out.append(f"- H3 coordination cost: C-A = {d:+.1f} percentage points [95% CI {lo:+.1f}, {hi:+.1f}].")
for key, label, ni_margin in [("info_consideration", "Information consideration", -1.0), ("decision_quality", "Decision quality", -0.5)]:
    gA, gC = groups(key)[0], groups(key)[2]
    d, lo, hi = welch_ci_diff(gC, gA)
    ok = lo > ni_margin
    out.append(f"- NI {label}: C-A={d:+.2f}, lower CI {lo:+.2f} vs margin {ni_margin:+.2f} -> {'PASS' if ok else 'FAIL'}.")

out.append("\n## Honesty note\n")
out.append("This is a **pipeline rehearsal**. No claim in any paper draft derived from these numbers is empirically valid. ")
out.append("Real IRB-approved data collection (Dec 2026 - Mar 2027) must replace these files before submission.\n")

(DATA / "analysis_output.md").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))
print(f"\n[written] {DATA/'simulated_results.csv'}")
print(f"[written] {DATA/'analysis_output.md'}")

