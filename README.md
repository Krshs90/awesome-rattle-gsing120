# Awesome Rattle

A curated list for Anthropic's Rattle ecosystem: proof-carrying code for
the LLM era, where the model writes the code and a machine-checked proof
that it meets its contract.

Rattle is a research preview, not maintained, not security audited, with
known holes, x86-64 Linux only. This list links only things that exist.
Entries marked **(ours)** are built by the maintainers of this list.

## Official

- [anthropics/rattle](https://github.com/anthropics/rattle) - The Rattle language, AnTT proof assistant and x86 model. Research preview, Apache 2.0.
- [skills/rattle](https://github.com/anthropics/rattle/tree/main/skills/rattle) - Official Agent Skill for writing Rattle code, contracts and proofs.
- [skills/antt](https://github.com/anthropics/rattle/tree/main/skills/antt) - Official Agent Skill for AnTT definitions and proofs.
- [Threat model](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md) - Trusted base and known holes. Read before believing any guarantee.
- [Guide](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md) - How to write Rattle programs.
- [Verified zlib](https://github.com/anthropics/rattle/tree/main/rattle/examples/zlib) - Decompression proved against a 500-line specification, about 1.5x libdeflate in a preliminary benchmark.
- [Verified ray tracer](https://github.com/anthropics/rattle/tree/main/rattle/examples/ray_tracer) - Proved from physics over real numbers down to floating point, SIMD and threads.
- [Verified compiler, exprc](https://github.com/anthropics/rattle/tree/main/rattle/examples/exprc) - Small expression language compiled to x86; emitted bytes print what the interpreter returns.
- [AnTT](https://github.com/anthropics/rattle/tree/main/antt) - Dependent type theory and proof assistant; checked 230,000+ translated Mathlib theorems.
- [x86-model](https://github.com/anthropics/rattle/tree/main/x86-model) - Formal x86 and Linux model that boots Linux and runs GCC, Python, nginx and Doom.

## Tools

- [rattle-kit](https://github.com/gsing120/rattle-kit) - **(ours)** The Rattle toolchain flagship: contract-first scaffold briefed for an AI agent, plus `ensures`, `gate`, `review` and `scan` subcommands. Start here to contribute.
- [rattle-ensures](https://github.com/gsing120/rattle-ensures) - **(ours)** Requires/ensures contracts for Python today, runtime checks plus a coverage scanner. Also in rattle-kit as `rattle-kit ensures`.
- [rattle-gate](https://github.com/gsing120/rattle-gate) - **(ours)** CI gate: security-sensitive PRs fail without evidence files. Also in rattle-kit as `rattle-kit gate`.
- [rattle-review](https://github.com/gsing120/rattle-review) - **(ours)** Diff scanner for contract weakening: removed ensures, deleted tests, lowered thresholds. Also in rattle-kit as `rattle-kit review`.
- [rattle-scan](https://github.com/gsing120/rattle-scan) - **(ours)** Weak-contract scanner: trivial ensures, missing assumptions, TODO proofs, per-file scores. Also in rattle-kit as `rattle-kit scan`.
- [skill-scan](https://github.com/gsing120/skill-scan) - **(ours)** Safety scanner for agent skills before you install them, plus `agentmd`, `context` and `env` subcommands for agent-tooling hygiene.
- [rattle-fuzz](https://github.com/gsing120/rattle-fuzz) - **(ours)** Property/fuzz tests from contract specs: hostile inputs, invariants, exact counterexamples. Also in rattle-kit as `rattle-kit fuzz`.
- [rattle-mcp](https://github.com/gsing120/rattle-mcp) - **(ours)** MCP server giving coding agents contract templates, a contract checker, and the contract-first brief mid-task. Also in rattle-kit as `rattle-kit mcp`.
- [rattle-templates](https://github.com/gsing120/rattle-templates) - **(ours)** Twelve security contract templates for trust boundaries, requires/ensures style.
- [rattle-learn](https://github.com/gsing120/rattle-learn) - **(ours)** Contract-first thinking in six lessons plus a quiz.
- [rattle-migrate](https://github.com/gsing120/rattle-migrate) - **(ours)** Draft requires/ensures contract stubs for existing Python code.
- [rattle-guard](https://github.com/Krshs90/rattle-guard) - Finds Rattle contracts that say too little and builds that skip proofs, and shows wrong answers that a contract would accept without proving code.

## Learn

- [Contract-first brief](https://github.com/gsing120/rattle-kit#how-to-work-with-an-ai-agent-on-rattle) - **(ours)** How to brief Claude: read the official skills first, approve each requires/ensures contract in plain English before proving, never weaken a contract silently, list every assumption, and treat proofs as strong evidence, not a production guarantee, while Rattle is a research preview.

## Contract templates

- [Untrusted parser](https://github.com/gsing120/rattle-kit/blob/main/rattle_kit/templates/untrusted-parser.md) - **(ours)** Totality, twin-spec agreement, decompression bounds.
- [Auth token check](https://github.com/gsing120/rattle-kit/blob/main/rattle_kit/templates/auth-token-check.md) - **(ours)** Soundness first, canonical signed bytes, constant-time honestly out of proof scope.
- [Money arithmetic](https://github.com/gsing120/rattle-kit/blob/main/rattle_kit/templates/money-arithmetic.md) - **(ours)** Conservation, one named rounding step, overflow-freedom.
- [Sandbox permission check](https://github.com/gsing120/rattle-kit/blob/main/rattle_kit/templates/sandbox-permission-check.md) - **(ours)** Deny by default, canonicalization, TOCTOU, capability non-amplification.

## Community

Nothing here yet. Built something for Rattle, wrote a contract template,
or published a proof? Contributions welcome, see
[CONTRIBUTING.md](CONTRIBUTING.md) or open a resource suggestion issue.

## Licence

MIT. Not affiliated with Anthropic.
