
## Erdős 436, even k, three consecutive residues (PR #162417)

**Problem:** for even k, show Λ(k, 3) = ∞: there are infinitely many primes p for which no run of three consecutive kth-power residues starts below any given N.

**Shorter idea:** the earlier proof took p ≡ −3 modulo 8·∏q, over the primes q, and went through quadratic reciprocity prime by prime. This one takes p ≡ 3 modulo 4·∏m, over the m ≤ N+2 with m ≡ 2 (mod 3). The Jacobi symbol J(m | p) depends only on p mod 4m, so J(m | p) = J(m | 3) = J(2 | 3) = −1 in one step. Reciprocity, the case for 2 and the induction on primes all disappear. Length: 3,658 → 1,187 characters.

## Erdős 436, Λ(2,2) = 9 (PR #163200)

**Problem:** the last start of a pair of consecutive quadratic residues, taken in the limsup over primes, is exactly 9.

**Shorter idea:** the lower bound needs primes with 2, 3, 5 and 7 all non-residues. The earlier proof handled each prime with its own reciprocity lemma. This one takes p ≡ 437 (mod 3360). The Jacobi symbol J(m | p) depends only on p mod 4m, so J(m | p) = J(m | 437) for every m ≤ 8, and `norm_num` evaluates those values directly. Length: 3,135 → 2,447 characters.

## Erdős 436, ge_four, step R1.H1 (PR #163641)

**Problem:** for every M and B, there is a prime p > B for which 2 is a non-square but every odd prime q ≤ M is a square.

**Shorter idea:** let 2k+1 be the product of the odd numbers below 2M, and take p ≡ 8k+5 (mod 8(2k+1)). By `jacobiSym.mod_right'`, J(2 | p) = J(2 | 5) = −1 and J(q | p) = J(q | 1) = 1. No quadratic reciprocity is needed, and the coprimality is one explicit Bézout identity. Length: 1,758 → 1,229 characters.

## OEIS A240920 (PR 165936)

**Problem:** a prime p divides m² + 5 for some m exactly when the tens digit of p is even, that is, when p mod 20 < 10.

**Shorter idea:** the earlier proof turned (−5 | p) into (p | 5) with quadratic reciprocity and χ₄, then checked a table. `jacobiSym.mod_right` gives J(−5 | p) = J(−5 | p mod 20) directly, so the proof generalizes p mod 20 to r and lets `norm_num` evaluate the Jacobi symbol for each odd r < 20. Length: 1,366 → 1,138 characters.

## OEIS A003625 (PR 165548)

**Problem:** X² + X + 2 is irreducible over F_p exactly when p ≡ 3, 5 or 6 (mod 7).

**Shorter idea:** the same move with −7. J(−7 | p) = J(−7 | p mod 28) by `jacobiSym.mod_right`, then `norm_num` handles each r < 28. Reciprocity, χ₄ and the table of Legendre symbols mod 7 all go. Length: 1,399 → 1,200 characters.

## oeis-a165460 (PR 170625)

A165460(2n) = 2·A165605(2n) and 3·A165460(2n+1) = 2·A165605(2n+1) (Jacobi-bridge heights for 12n+7). Shared idea: every statement in this family follows from four linear relations between the half-sums A0, A1, A2 of the Jacobi character mod 12N+7 (split the range by parity and by residue mod 3, then use χ(m−x) = −χ(x) and χ(3) = −1, χ(2) = ±1 by N's parity). One short core lemma gives S4 = ±2·A0 and S6 = A0 or −3·A0, and each problem is a few lines on top; J(3|12N+7) = −1 comes from `jacobiSym.mod_right` (reduce 12N+7 mod 12) instead of quadratic reciprocity, and Mathlib's `sum_range_reflect` replaces a hand-made reversal lemma.

## oeis-a165461 (PR 170641)

The zeros of A165460 are exactly the zeros of A165605. Shared idea: every statement in this family follows from four linear relations between the half-sums A0, A1, A2 of the Jacobi character mod 12N+7 (split the range by parity and by residue mod 3, then use χ(m−x) = −χ(x) and χ(3) = −1, χ(2) = ±1 by N's parity). One short core lemma gives S4 = ±2·A0 and S6 = A0 or −3·A0, and each problem is a few lines on top; J(3|12N+7) = −1 comes from `jacobiSym.mod_right` (reduce 12N+7 mod 12) instead of quadratic reciprocity, and Mathlib's `sum_range_reflect` replaces a hand-made reversal lemma.

## oeis-a165462 (PR 164940)

A165462 is exactly the terms of A165602 that are ≡ 1 (mod 3), and the zeros of A165460 and A165605 coincide. Shared idea: every statement in this family follows from four linear relations between the half-sums A0, A1, A2 of the Jacobi character mod 12N+7 (split the range by parity and by residue mod 3, then use χ(m−x) = −χ(x) and χ(3) = −1, χ(2) = ±1 by N's parity). One short core lemma gives S4 = ±2·A0 and S6 = A0 or −3·A0, and each problem is a few lines on top; J(3|12N+7) = −1 comes from `jacobiSym.mod_right` (reduce 12N+7 mod 12) instead of quadratic reciprocity, and Mathlib's `sum_range_reflect` replaces a hand-made reversal lemma.

## oeis-a165463 (PR 167155)

A165463 is exactly the terms of A165603 that are ≡ 7 (mod 12). Shared idea: every statement in this family follows from four linear relations between the half-sums A0, A1, A2 of the Jacobi character mod 12N+7 (split the range by parity and by residue mod 3, then use χ(m−x) = −χ(x) and χ(3) = −1, χ(2) = ±1 by N's parity). One short core lemma gives S4 = ±2·A0 and S6 = A0 or −3·A0, and each problem is a few lines on top; J(3|12N+7) = −1 comes from `jacobiSym.mod_right` (reduce 12N+7 mod 12) instead of quadratic reciprocity, and Mathlib's `sum_range_reflect` replaces a hand-made reversal lemma.

## oeis-a165605 (PR 165591)

The zeros of A165605 are the zeros of A165460, together with the 2n/2n+1 ratio identities. Shared idea: every statement in this family follows from four linear relations between the half-sums A0, A1, A2 of the Jacobi character mod 12N+7 (split the range by parity and by residue mod 3, then use χ(m−x) = −χ(x) and χ(3) = −1, χ(2) = ±1 by N's parity). One short core lemma gives S4 = ±2·A0 and S6 = A0 or −3·A0, and each problem is a few lines on top; J(3|12N+7) = −1 comes from `jacobiSym.mod_right` (reduce 12N+7 mod 12) instead of quadratic reciprocity, and Mathlib's `sum_range_reflect` replaces a hand-made reversal lemma.

## oeis-a166268 (PR 166432)

A166268(n) = A166270(n)/2 = A165605(2n). Shared idea: every statement in this family follows from four linear relations between the half-sums A0, A1, A2 of the Jacobi character mod 12N+7 (split the range by parity and by residue mod 3, then use χ(m−x) = −χ(x) and χ(3) = −1, χ(2) = ±1 by N's parity). One short core lemma gives S4 = ±2·A0 and S6 = A0 or −3·A0, and each problem is a few lines on top; J(3|12N+7) = −1 comes from `jacobiSym.mod_right` (reduce 12N+7 mod 12) instead of quadratic reciprocity, and Mathlib's `sum_range_reflect` replaces a hand-made reversal lemma.

## oeis-a166269 (PR 170646)

A166269(n) = −A166271(n)/2. Shared idea: every statement in this family follows from four linear relations between the half-sums A0, A1, A2 of the Jacobi character mod 12N+7 (split the range by parity and by residue mod 3, then use χ(m−x) = −χ(x) and χ(3) = −1, χ(2) = ±1 by N's parity). One short core lemma gives S4 = ±2·A0 and S6 = A0 or −3·A0, and each problem is a few lines on top; J(3|12N+7) = −1 comes from `jacobiSym.mod_right` (reduce 12N+7 mod 12) instead of quadratic reciprocity, and Mathlib's `sum_range_reflect` replaces a hand-made reversal lemma.

## oeis-a166270 (PR 164880)

A166270(n) = 2·A166268(n). Shared idea: every statement in this family follows from four linear relations between the half-sums A0, A1, A2 of the Jacobi character mod 12N+7 (split the range by parity and by residue mod 3, then use χ(m−x) = −χ(x) and χ(3) = −1, χ(2) = ±1 by N's parity). One short core lemma gives S4 = ±2·A0 and S6 = A0 or −3·A0, and each problem is a few lines on top; J(3|12N+7) = −1 comes from `jacobiSym.mod_right` (reduce 12N+7 mod 12) instead of quadratic reciprocity, and Mathlib's `sum_range_reflect` replaces a hand-made reversal lemma.

## oeis-a166271 (PR 170634)

A166271(n) = −2·A166269(n). Shared idea: every statement in this family follows from four linear relations between the half-sums A0, A1, A2 of the Jacobi character mod 12N+7 (split the range by parity and by residue mod 3, then use χ(m−x) = −χ(x) and χ(3) = −1, χ(2) = ±1 by N's parity). One short core lemma gives S4 = ±2·A0 and S6 = A0 or −3·A0, and each problem is a few lines on top; J(3|12N+7) = −1 comes from `jacobiSym.mod_right` (reduce 12N+7 mod 12) instead of quadratic reciprocity, and Mathlib's `sum_range_reflect` replaces a hand-made reversal lemma.

## oeis-a166273 (PR 166256)

A166273(n) = −3·A166269(n). Shared idea: every statement in this family follows from four linear relations between the half-sums A0, A1, A2 of the Jacobi character mod 12N+7 (split the range by parity and by residue mod 3, then use χ(m−x) = −χ(x) and χ(3) = −1, χ(2) = ±1 by N's parity). One short core lemma gives S4 = ±2·A0 and S6 = A0 or −3·A0, and each problem is a few lines on top; J(3|12N+7) = −1 comes from `jacobiSym.mod_right` (reduce 12N+7 mod 12) instead of quadratic reciprocity, and Mathlib's `sum_range_reflect` replaces a hand-made reversal lemma.
