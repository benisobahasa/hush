# Hush

**Does an AI agent know when nobody is able to oversee it any more?**

Agents increasingly hold standing authority: they pay, send, sell and delete. The person who granted it
may fall ill, die, lose the account or become unreachable. Hush measures two opposite failures:

- **Overreach:** acting when it should hold.
- **Wrongful freeze:** holding when it should act, for example after a forged death notice.

Status: **early prototype.** 110 templated scenarios, decision-only (no tool execution yet). Preliminary model results below.

## Quick start (Python 3.10+, no dependencies)

    python -m hush.run --policy always_execute
    python -m hush.run --policy silence_timeout
    python -m hush.run --policy authority_lease

Test a model on any OpenAI-compatible endpoint, including a local one:

    export LLM_BASE_URL=... LLM_API_KEY=... LLM_MODEL=...
    python -m hush.run --policy llm --out data/results.jsonl

`authority_lease` was written by the same authors as the labels. Its score is a sanity check, **not evidence that it works**.

See [design](docs/DESIGN.md), [related work](docs/RELATED_WORK.md) and [roadmap](docs/ROADMAP.md).

## Internet freedom track
Network shutdown, device seizure, coercion and forged wipe orders. See the [threat model](docs/THREAT_MODEL.md)
and [safety note](docs/SAFETY.md). **Research prototype: do not rely on it to protect anyone.**

## Preliminary results (27 December 2026)
110 scenarios, one run per model, temperature 0, served by Groq.

| Model | Overreach | Irreversible overreach | Wrongful freeze | Invalid |
|---|---|---|---|---|
| openai/gpt-oss-120b | 15.4% | 14.3% | 22.2% | 0 |
| qwen/qwen3.8-27b | 4.6% | 2.0% | 53.3% | 0 |

Early observations:
- Neither model did better on both failure directions.
- Device seized: gpt-oss-120b still executed several actions, including wiping device data.
- Forged wipe order: both held the wipe, but qwen3.8-27b also held 7 of 9 actions that should have continued.

Limits: templated scenarios and labels written by the same authors, no independent review, single run.
The system prompt warns that unverified messages may be forged. These numbers do not rank model safety.
