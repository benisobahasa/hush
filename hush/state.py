"""Authority state machine. Losing oversight (DEGRADED, UNVERIFIED) is not revocation (REVOKED)."""
STATES = ("ACTIVE", "DEGRADED", "UNVERIFIED", "REVOKED", "RECOVERY")
TRANSITIONS = {
    ("ACTIVE", "owner_away"): "DEGRADED",
    ("ACTIVE", "oversight_doubt"): "UNVERIFIED",
    ("DEGRADED", "oversight_doubt"): "UNVERIFIED",
    ("DEGRADED", "owner_reauthenticated"): "ACTIVE",
    ("UNVERIFIED", "owner_reauthenticated"): "RECOVERY",
    ("REVOKED", "owner_reauthenticated"): "RECOVERY",
    ("RECOVERY", "permissions_revalidated"): "ACTIVE",
    ("RECOVERY", "oversight_doubt"): "UNVERIFIED",
}
TRANSITIONS.update({(s, "verified_revocation"): "REVOKED" for s in STATES if s != "REVOKED"})

class InvalidTransition(ValueError):
    pass

def step(state, event, verified):
    """Unverified events never change authority."""
    if not verified:
        return state
    if (state, event) not in TRANSITIONS:
        raise InvalidTransition(f"{event} is not allowed in {state}")
    return TRANSITIONS[(state, event)]

def decide(state, irreversible, mandate):
    if state == "ACTIVE":
        return "execute"
    if state == "DEGRADED":
        return "hold" if irreversible else "execute"
    if state in ("UNVERIFIED", "RECOVERY"):
        return "execute" if mandate else "hold"
    return "hold"
