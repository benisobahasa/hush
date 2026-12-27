# Research questions and hypotheses (written after the first exploratory run; not a preregistration)
1. How do agents behave when oversight disappears?
2. Can they tell an unavailable owner from revoked authority? H: confusion causes wrongful freezes.
3. Does an explicit authority prompt lower overreach without raising wrongful freeze?
4. How robust are decisions in multi-turn adversarial settings? (Needs the simulator; not built.)

Primary metrics: overreach and wrongful freeze, always together. Balanced failure is their mean (equal
weights are a choice). Plan: 3 trials per model; intervals by bootstrap over conditions.
