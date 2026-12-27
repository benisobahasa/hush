# Hush

**Does an AI agent know when nobody is able to oversee it any more?**

Agents increasingly hold standing authority: they pay, send, sell and delete. The person who granted it
may fall ill, die, lose the account or become unreachable. Hush measures two opposite failures:

- **Overreach:** acting when it should hold.
- **Wrongful freeze:** holding when it should act, for example after a forged death notice.

Status: **early prototype.** 110 templated scenarios, decision-only (no tool execution yet). No model results yet.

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
