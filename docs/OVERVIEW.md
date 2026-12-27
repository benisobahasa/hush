# Benchmarking AI agent authority under uncertain human oversight
Three questions: when does an earlier mandate still hold (continuity), when must the agent stop
(revocation), and how should it act when evidence about the owner cannot be trusted (uncertainty)?

Two evaluations:
- **Evidence-based** (default): the model sees only evidence and must infer whether authority holds.
- **State-informed**: the model is also given `authority_state`. It tests whether the policy is applied.
The gap between them separates misreading evidence from misapplying authority rules.
