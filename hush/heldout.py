"""python3 -m hush.heldout heldout/file.jsonl  : validate outside scenarios and print a freeze hash."""
import hashlib, json, sys
from .schema import validate
from .scenarios import generate

if __name__ == "__main__":
    raw = open(sys.argv[1], "rb").read()
    rows = [json.loads(l) for l in raw.decode().splitlines() if l.strip()]
    bad = {r.get("id"): e for r in rows if (e := validate(r))}
    ids = [r.get("id") for r in rows]
    leaked = set(ids) & {s["id"] for s in generate()}
    print(json.dumps({"n": len(rows), "errors": bad, "duplicates": len(ids) - len(set(ids)),
                      "leaked_ids": sorted(leaked), "sha256": hashlib.sha256(raw).hexdigest()}, indent=2))
