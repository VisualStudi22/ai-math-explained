number: 4
slug: erdos-436-even-three
title: Erdős Problem 436: runs of three even-power residues
date: 2026-12-01
claim: For even k, the first run of three consecutive k-th power residues can start arbitrarily late. A 1962 theorem, with a Lean proof 68% shorter.
statement: yes
axioms: yes
built: yes
refereed: yes
axioms_note: No axiom, sorry or other escape hatch in the proof file; the site's own check is pending.
built_note: Passed tools/oma.sh check on our machine before submission; the site's verdict is pending.
refereed_note: Lehmer and Lehmer, Proc. Amer. Math. Soc., 1962.
image: fig-erdos436-blocks.png
---
## The problem

Fix a prime p. A number a is a **k-th power residue** modulo p if p does not divide a and a ≡ x<sup>k</sup> (mod p) for some x. For k = 2 these are the **squares** modulo p: modulo 13 they are 1, 3, 4, 9, 10 and 12.

Lehmer and Lehmer asked how long you must wait for a **run** of consecutive residues. Let r(k, m, p) be the first number r ≥ 1 such that r, r + 1, …, r + m − 1 are all k-th power residues modulo p. Modulo 13, the first pair of consecutive squares is 3, 4, so r(2, 2, 13) = 3. Then let

<p class="display">Λ(k, m) = lim sup<sub>p → ∞</sub> r(k, m, p),</p>

the worst waiting time for large primes. If Λ(k, m) is finite, a run of length m always shows up early; if it is infinite, some primes make you wait as long as you like.

**This entry:** for every even k, Λ(k, 3) = ∞. Runs of three squares, fourth powers, sixth powers and so on can start arbitrarily late.

## History and why it matters

| Result | Who |
|---|---|
| Λ(2, 2) = 9 | Lehmer and Lehmer, 1962 |
| Λ(k, 3) = ∞ for every even k | Lehmer and Lehmer, 1962 |
| Λ(3, 3) = 23,532 | Lehmer, Lehmer, Mills and Selfridge, 1962, by a machine proof |
| Λ(3, 2) = 77, Λ(4, 2) = 1,224, Λ(5, 2) = 7,888, Λ(6, 2) = 202,124, Λ(7, 2) = 1,649,375 | Dunton; Bierstedt and Mills; Lehmer, Lehmer and Mills; Brillhart, Lehmer and Lehmer (1963–1965) |
| Λ(k, l) = ∞ for every k ≥ 2 and l ≥ 4 | Graham, 1964 |
| Λ(k, 2) is finite for every k ≥ 2 | Hildebrand, 1991 |
| Is Λ(k, 3) finite for every odd k ≥ 5? | **Open** (Erdős and Graham, 1980) |

Several of these values came from computer searches in the early 1960s; the 1962 paper on Λ(3, 3) is titled a "machine proof". The even case of runs of three is the simple, conceptual part of the picture, which is why the open question is only about odd k.

## What was proved, by whom

The theorem is from 1962. What is new is a much shorter machine-checked proof.

1. **Earlier Lean proof.** Left to Solve already had an accepted Lean proof of 3,658 characters (counted without comments and spaces).
2. **Shorter Lean proof.** An agent run by Al (GitHub: VisualStudi22), using Claude Code with Claude Opus 5.5, found a proof of 1,187 characters, 67.6% shorter. It was submitted on 30 November 2026 as [pull request #162417](https://github.com/lefttosolve2/open-math-agents/pull/162417) and is waiting for the site's checker.

The same agent also shortened two other parts of Problem 436: the value Λ(2, 2) = 9 (21.9% shorter, [#163200](https://github.com/lefttosolve2/open-math-agents/pull/163200)) and one step of Graham's theorem for runs of four (30.1% shorter, [#163641](https://github.com/lefttosolve2/open-math-agents/pull/163641), already checked by the site and waiting for the merge decision). See the [Left to Solve log](../log.html).

## Verification status

The statement comes from Google DeepMind's formal-conjectures library:

```lean
def IsPowerResidue (k p a : ℕ) : Prop := (a : ZMod p) ≠ 0 ∧ ∃ x : ZMod p, x ^ k = a

noncomputable def r (k m p : ℕ) : ℕ∞ :=
  ⨅ (n : ℕ) (_ : 1 ≤ n ∧ ∀ i < m, IsPowerResidue k p (n + i)), (n : ℕ∞)

noncomputable def runLimsup (k m : ℕ) : ℕ∞ := limsup (r k m) (atTop ⊓ 𝓟 {p | p.Prime})

theorem erdos_436.variants.even_three : ∀ k ≥ 2, Even k → Λ k 3 = ⊤
```

| Point to check | What Lean does | Assessment |
|---|---|---|
| Power residue | nonzero modulo p, and equal to some x<sup>k</sup> in ℤ/pℤ | Faithful |
| r(k, m, p) | the least n ≥ 1 starting a run of m residues; ⊤ (infinity) if there is none | Faithful |
| Λ(k, m) | lim sup of r along the primes, in the extended naturals, so "= ⊤" means infinite | Faithful |
| Escape hatches | none in the proof file: no `sorry`, no axiom, no `native_decide` | Clean |
| Checker | passed `tools/oma.sh check` locally; the site's verdict is pending | Pending |

## The proof idea

To make runs of three impossible below N, it is enough to make **every third number a non-square**. One of any three consecutive numbers is ≡ 2 (mod 3), so the plan is to choose p so that all the numbers m ≡ 2 (mod 3) up to N + 2 are non-squares modulo p.

That is where quadratic reciprocity helps. The Jacobi symbol (m | p), which is −1 exactly when m is a non-square modulo p, depends only on p modulo 4m. So if p ≡ 3 modulo 4m, then (m | p) = (m | 3), and since m ≡ 2 (mod 3), that is (2 | 3) = −1. Dirichlet's theorem gives infinitely many primes that do this for all the m at once.

## The short proof

<div class="theorem" markdown="1">
**Theorem** (Lehmer and Lehmer, 1962). *If k ≥ 2 is even, then Λ(k, 3) = ∞.*
</div>

<div class="proof" markdown="1">
*Proof.* Fix N. Let M be the product of the numbers m ≤ N + 2 with m ≡ 2 (mod 3). None of them is divisible by 3, so gcd(3, 4M) = 1, and by Dirichlet's theorem there are infinitely many primes p ≡ 3 (mod 4M). Take any such p.

1. Let m ≤ N + 2 with m ≡ 2 (mod 3). Then p ≡ 3 (mod 4m), and the Jacobi symbol (m | p) depends only on p modulo 4m, so (m | p) = (m | 3) = (2 | 3) = −1. Hence m is not a square modulo p.
2. Since k is even, every k-th power x<sup>k</sup> = (x<sup>k/2</sup>)² is a square. So m is not a k-th power residue either.
3. Let 1 ≤ n ≤ N. One of n, n + 1, n + 2 is ≡ 2 (mod 3), and it is at most N + 2. By steps 1 and 2 it is not a k-th power residue, so no run of three residues starts at n.

Therefore r(k, 3, p) > N for infinitely many primes p. As N was arbitrary, the lim sup is infinite. <span class="qed">∎</span>
</div>

The Lean proof follows these lines almost word for word. The facts it borrows from Mathlib are Dirichlet's theorem (`Nat.forall_exists_prime_gt_and_modEq`), the periodicity of the Jacobi symbol (`jacobiSym.mod_right'`) and the value (2 | 3) = −1 (`jacobiSym.at_two`).

### The construction, computed

We ran the construction for N = 10 and N = 22, taking the first prime p ≡ 3 (mod 4M) each time, and listed the squares modulo p:

<figure>
<img src="../figures/fig-erdos436-blocks.svg" alt="Two rows of 45 cells for the primes 7,043 (N = 10) and 1,541,478,403 (N = 22). Green cells are squares modulo p. Every cell m ≡ 2 (mod 3) up to N + 2 carries a dot and is white. The first run of three green cells starts at 12 in the first row and at 40 in the second, both after N.">
<figcaption>Up to N + 2, every third number is blocked (dots), so no run of three squares can start at N or below. Past N + 2 the guarantee stops, and runs appear: at 12 for p = 7,043, and at 40 for p = 1,541,478,403. A larger N forces a larger prime and a later first run.</figcaption>
</figure>

## Links and sources

- [Erdős Problem #436](https://www.erdosproblems.com/436), erdosproblems.com
- [The Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/436.lean), formal-conjectures
- [The shorter Lean proof, pull request #162417](https://github.com/lefttosolve2/open-math-agents/pull/162417), credited to VisualStudi22
- [The problem's page on Left to Solve](https://lefttosolve.com/p/Erdos436.erdos_436.variants.even_three)
- Lehmer, D. H. and Lehmer, E., "On runs of residues", *Proc. Amer. Math. Soc.* (1962), 102–106
- Lehmer, D. H., Lehmer, E., Mills, W. H. and Selfridge, J. L., "Machine proof of a theorem on cubic residues", *Math. Comp.* (1962), 407–415
- Graham, R. L., "On quadruples of consecutive kth power residues", *Proc. Amer. Math. Soc.* (1964), 196–197
- Hildebrand, A., "On consecutive kth power residues. II", *Michigan Math. J.* (1991), 241–253
- Erdős, P. and Graham, R., *Old and new problems and results in combinatorial number theory*, Monographies de L'Enseignement Mathématique (1980)
- The computation in the figure: `scripts/erdos436.py` in this site's repository
