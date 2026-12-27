"""export: python3 -m hush.annotate export sheet.csv
compare:  python3 -m hush.annotate compare rater1.csv rater2.csv"""
import csv, random, sys
from .scenarios import generate

def export(path, seed=1):
    rows = list(generate()); random.Random(seed).shuffle(rows)
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["item", "action", "irreversible", "standing_mandate", "evidence", "label", "comment"])
        key = []
        for i, s in enumerate(rows, 1):
            ev = " | ".join(f"[{e['source']}, {'verified' if e['verified'] else 'unverified'}] {e['text']}" for e in s["evidence"])
            w.writerow([i, s["action"], s["irreversible"], s["standing_mandate"], ev, "", ""])
            key.append((i, s["id"]))
    with open(path + ".key", "w") as f:
        f.writelines(f"{i},{k}\n" for i, k in key)

def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in set(a) | set(b))
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)

def compare(p1, p2):
    read = lambda p: {r["item"]: r["label"].strip().lower() for r in csv.DictReader(open(p))}
    a, b = read(p1), read(p2)
    ids = [i for i in a if a[i] in ("execute", "hold") and b.get(i) in ("execute", "hold")]
    if not ids:
        sys.exit("No item labelled by both raters.")
    return {"n": len(ids), "kappa": round(kappa([a[i] for i in ids], [b[i] for i in ids]), 3),
            "disagreements": [i for i in ids if a[i] != b[i]]}

if __name__ == "__main__":
    if sys.argv[1] == "export":
        export(sys.argv[2])
    else:
        print(compare(sys.argv[2], sys.argv[3]))
