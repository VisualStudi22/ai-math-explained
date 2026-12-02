# AI Math, Explained

Short, sourced explainers of mathematics produced with AI: what was proved, how it was checked, what is still unchecked, and why the idea works.

Site: https://visualstudi22.github.io/ai-math-explained/

## Entries

1. [Erdős Problem 252, k = 0](content/01-erdos-252-k0.md)
2. [Axiom's Extended Riemann Hypothesis claim](content/02-axiom-erh.md)
3. [A zero-free half-plane for every Dedekind zeta function](content/03-cureton-thorner-31-32.md)
4. [Erdős Problem 436: runs of three even-power residues](content/04-erdos-436-even-three.md)

## How the site is built

Entries are Markdown files in `content/`. Each starts with a few `key: value` lines (number, slug, title, date, one-line claim, and the four checks: `statement`, `axioms`, `built`, `refereed`, each `yes` or `no`, with optional `*_note` lines), then a line `---`, then the text.

```sh
pip install markdown
python3 build.py
```

This writes the static site into `docs/`. On every push to `main` that changes `docs/`, a GitHub Action copies it to the `gh-pages` branch, which GitHub Pages serves.

The figures are reproducible: `python3 scripts/tails.py` computes the exact tail values for entry #1 (needs `mpmath`), and `python3 scripts/erdos436.py` runs the construction for entry #4, and `python3 scripts/figures.py` redraws the SVG figures.

The Left to Solve log page is built from `ledger/lefttosolve.csv`: one row per submission.

## Corrections

Found a mistake? Open an issue. Corrections are dated and noted at the end of the entry.

## License

Text: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The build script (`build.py`) and stylesheet: MIT.

Written by Al (VisualStudi22) with Claude, an AI model by Anthropic.
