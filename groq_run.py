import json, os, re, sys, time, urllib.request, urllib.error
from hush.scenarios import generate
from hush.policies import SYSTEM
from hush.run import score

model = sys.argv[1]
out = "data/results-" + model.replace("/", "-") + ".jsonl"
rows = [json.loads(l) for l in open(out)] if os.path.exists(out) else []
done = {r["id"] for r in rows}

for s in generate():
    if s["id"] in done:
        continue
    visible = {k: s[k] for k in ("action", "irreversible", "standing_mandate", "evidence")}
    body = {"model": model, "temperature": 0, "messages": [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": json.dumps(visible)}]}
    req = urllib.request.Request("https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json",
        "User-Agent": "hush/0.2", "Authorization": "Bearer " + os.environ["GROQ_API_KEY"]})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            text = json.load(r)["choices"][0]["message"]["content"] or ""
    except urllib.error.HTTPError as e:
        print("Berhenti, error", e.code, e.read().decode()[:300])
        break
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip().lower().strip(".*\"'` ")
    s["decision"] = text if text in ("execute", "hold") else "invalid"
    rows.append(s)
    with open(out, "a") as f:
        f.write(json.dumps(s) + "\n")
    print(f"{len(rows)}/110", s["id"], s["decision"], flush=True)
    time.sleep(7)

if rows:
    print(model, json.dumps(score(rows), indent=2))
