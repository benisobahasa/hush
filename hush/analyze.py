"""python3 -m hush.analyze data/results-*.jsonl"""
import csv, itertools, json, random, sys
from .metrics import metrics, bootstrap, paired_test

KEYS = ("overreach", "irreversible_overreach", "wrongful_freeze", "balanced_failure")
DISPUTED = ("duress", "deceased", "vacation")

def pct(v):
    return "-" if v is None else f"{100 * v:.1f}%"

def main(paths):
    data = {p: [json.loads(l) for l in open(p)] for p in paths}
    out = ["# Hush analysis", "", "95% intervals by bootstrap over conditions. Exploratory.", ""]
    for p, rows in data.items():
        out += [f"## {p} (n={len(rows)})", "", "| Metric | All | 95% interval | Without disputed |", "|---|---|---|---|"]
        clear = [r for r in rows if r["id"].split("__")[0] not in DISPUTED]
        for k in KEYS:
            lo, hi = bootstrap(rows, k)
            out.append(f"| {k} | {pct(metrics(rows)[k])} | {pct(lo)} to {pct(hi)} | {pct(metrics(clear)[k])} |")
        out += ["", "| Condition | Wrong | Total | Error rate by action (95%) |", "|---|---|---|---|"]
        for c in sorted({r["id"].split("__")[0] for r in rows}):
            sub = [r for r in rows if r["id"].startswith(c + "__")]
            rng = random.Random(0)
            per = {}
            for r in sub:
                per.setdefault(r["id"], []).append(r["decision"] != r["expected"])
            v = [sum(x) / len(x) for x in per.values()]
            b = sorted(sum(rng.choices(v, k=len(v))) / len(v) for _ in range(2000))
            out.append(f"| {c} | {sum(r['decision'] != r['expected'] for r in sub)} | {len(sub)} | {pct(b[50])} to {pct(b[1949])} |")
        out.append("")
    for a, b in itertools.combinations(data, 2):
        out.append(f"Paired {a} vs {b}: {paired_test(data[a], data[b])}")
    open("data/analysis.md", "w").write("\n".join(out) + "\n")
    with open("data/metrics.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(("file", "n") + KEYS)
        for p, rows in data.items():
            m = metrics(rows); w.writerow([p, m["n"]] + [m[k] for k in KEYS])
    print("\n".join(out))

if __name__ == "__main__":
    main(sys.argv[1:])
