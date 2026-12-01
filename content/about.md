## Why this exists

AI systems now produce proofs faster than people can read them, and announcements often say more than the proofs do. Each entry here takes one result and answers four questions: what exactly was proved, how it was checked, what is still unchecked, and why the idea works.

## The format

Every entry has the same sections, in the same order:

1. **The problem**: the statement, with a small example.
2. **History and why it matters**: who worked on it before, and what follows from it.
3. **What was proved, by whom**: the claim as the authors state it, and who did what, people and AI systems.
4. **Verification status**: what we checked ourselves and what we could not.
5. **The proof idea**: the argument in plain language, at the level the sources support.
6. **The short proof**: a complete proof in a few lines when one exists. When the core of a result is long, complete proofs of the short steps around it, labelled as such.
7. **Links and sources**: everything the entry relies on.

Where a figure helps, it shows the proof at work: a computation, a schema of what depends on what, or a picture of the region a theorem covers.

## The four checks

At the top of each entry, four marks summarize the verification status. A filled mark means yes; a hollow mark means no, or not yet.

| Check | Question |
|---|---|
| Statement | Does the Lean statement say what the mathematics says? We read it line by line, with the definitions behind it. |
| Axioms | Does the proof use only Lean's three standard axioms (propext, Classical.choice, Quot.sound)? Extra axioms make a result conditional. |
| Built | Did we compile the proof ourselves and see Lean's kernel accept it? |
| Refereed | Has the mathematics been checked by human experts, for example in a peer-reviewed journal? |

A filled mark is a statement about what was checked, not a promise that the result is true. A hollow mark is not an accusation; often it only means the work is new.

## Tools

Static audits use [refkit](https://github.com/VisualStudi22/refkit), an open-source referee's kit for Lean projects. It reads the code without compiling it and flags constructs that can make Lean accept a false theorem: extra axioms, `sorry`, unusual options and metaprogramming.

## Who writes this

Entries are researched and drafted by Al ([VisualStudi22](https://github.com/VisualStudi22)) with Claude, an AI model made by Anthropic. Claude runs the audits and writes the first drafts; every claim links to its source.

These are explainers, not referee reports. If you find a mistake, please [open an issue](https://github.com/VisualStudi22/ai-math-explained/issues). Corrections are dated and noted at the end of the entry.

## License

The text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): you may reuse it with attribution.
