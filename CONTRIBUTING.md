# Contributing

## Entry format

One line per entry, in the right category:

```markdown
- [Name](https://example.com) - One sentence saying what it is and why it matters.
```

Rules:

- The link must exist and be publicly reachable. No placeholder,
  coming-soon or waitlist links.
- Description is one sentence, ends with a period, no marketing claims,
  no star counts, no "best" or "fastest" without a source in the entry.
- If you built it, say so in the PR. Maintainer tools are marked
  **(ours)** in the list; community tools are not marked.
- Rattle is a research preview. Entries must not claim production
  safety or proved correctness beyond what the linked project itself
  states, with its caveats.
- Alphabetical within a category is appreciated, not required.

## Quality bar

- It is about Rattle, AnTT, contracts, proofs, or tooling for
  AI-written code that a Rattle user would plausibly use.
- It works today: a repo with a README and something runnable, a
  published write-up, or a template someone can copy.
- One entry per PR keeps review fast.

## Check before you open the PR

```sh
python3 check.py README.md
python3 -m unittest discover -s tests
```

The checker validates entry format and duplicate URLs. It does not
fetch links; please click yours once before submitting.
