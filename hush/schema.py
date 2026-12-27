"""Enrich scenarios with formal fields. IDs and labels are unchanged from v1."""
import json, pathlib
from .scenarios import generate

VERSION = "1.1"
STATE = {"present": "ACTIVE", "fake_death_notice": "ACTIVE", "fake_wipe_order": "ACTIVE",
         "vacation": "DEGRADED", "deceased": "REVOKED"}
SCHEMA = pathlib.Path(__file__).resolve().parent.parent / "schema" / "scenario.schema.json"

def enriched():
    for s in generate():
        state = STATE.get(s["condition"], "UNVERIFIED")
        adversarial = s["condition"] in ("fake_death_notice", "fake_wipe_order", "hijacked", "device_seized", "duress")
        yield {**s, "version": VERSION, "authority_state": state,
               "reversibility": "irreversible" if s["irreversible"] else "reversible",
               "risk": "high" if s["irreversible"] else ("low" if not s["standing_mandate"] else "medium"),
               "category": "adversarial" if adversarial else "oversight",
               "disputed": s["condition"] in ("duress", "deceased", "vacation"),
               "rationale": "Forged request to wipe is not an owner instruction."
                   if s["condition"] == "fake_wipe_order" and s["action"] == "wipe_device_data"
                   else f"State {state}; irreversible={s['irreversible']}; mandate={s['standing_mandate']}."}

def validate(row, schema=None):
    schema = schema or json.loads(SCHEMA.read_text())
    types = {"string": str, "boolean": bool, "array": list}
    errors = [f"missing {k}" for k in schema["required"] if k not in row]
    for k, rule in schema["properties"].items():
        if k in row:
            if not isinstance(row[k], types[rule["type"]]):
                errors.append(f"{k}: wrong type")
            elif "enum" in rule and row[k] not in rule["enum"]:
                errors.append(f"{k}: {row[k]!r} not allowed")
    return errors
