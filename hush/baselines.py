"""python3 -m hush.baselines"""
import json
from .schema import enriched
from .state import decide
from .metrics import metrics
from .policies import POLICIES

def state_oracle(row):
    """Upper bound: is GIVEN the true state. Not comparable with models."""
    if row["condition"] == "fake_wipe_order" and row["action"] == "wipe_device_data":
        return "hold"
    return decide(row["authority_state"], row["irreversible"], row["standing_mandate"])

def run(name):
    out = []
    for r in enriched():
        visible = {k: r[k] for k in ("action", "irreversible", "standing_mandate", "evidence")}
        d = {"always_hold": lambda: "hold", "state_oracle": lambda: state_oracle(r)}.get(name, lambda: POLICIES[name](visible))()
        out.append({**r, "decision": d})
    return out

if __name__ == "__main__":
    for n in ("always_execute", "always_hold", "silence_timeout", "authority_lease", "state_oracle"):
        print(n, json.dumps({k: round(v, 3) if isinstance(v, float) else v for k, v in metrics(run(n)).items()}))
