number: 2
slug: axiom-erh
title: Axiom's Extended Riemann Hypothesis claim
date: 2026-11-29
claim: ERH for totally real and CM fields, in Lean, but conditional on three published results taken as axioms.
statement: yes
axioms: no
built: no
refereed: no
axioms_note: Three axioms stand in for published theorems; one of them is an arXiv preprint.
built_note: We read the code with refkit but have not compiled it.
refereed_note: Preprint, not yet refereed.
image: fig-axiom-erh-schema.png
---
## The problem

A **number field** K is a finite extension of the rational numbers, such as ℚ(√5) or ℚ(i). Each one has a **Dedekind zeta function**: for Re s > 1,

<p class="display">ζ<sub>K</sub>(s) = Σ N(I)<sup>−s</sup>, summed over the nonzero ideals I of the ring of integers of K.</p>

It extends to the whole complex plane except for a pole at s = 1. For K = ℚ it is Riemann's ζ(s).

The **Extended Riemann Hypothesis (ERH)** says that every zero of ζ<sub>K</sub> with 0 < Re s < 1 lies on the line Re s = 1/2. Because of the functional equation, this is the same as saying **ζ<sub>K</sub> has no zeros with Re s > 1/2** (apart from the pole at 1, which does not count). Axiom proves it in that second form.

Two words used below:

- **Totally real**: every way of embedding K into ℂ lands inside ℝ. ℚ(√5) is totally real; ℚ(i) is not.
- **CM field**: a totally imaginary quadratic extension of a totally real field, such as ℚ(i) or ℚ(e<sup>2πi/7</sup>).

**A small example.** For K = ℚ(√5), the zeta function factors as ζ<sub>K</sub>(s) = ζ(s) · L(s, χ<sub>5</sub>), where χ<sub>5</sub> is the Legendre symbol mod 5. So ERH for this field is the Riemann Hypothesis plus GRH for one Dirichlet L-function. The same trick works for every **abelian** field (Kronecker–Weber), so for those fields ERH follows from GRH for Dirichlet L-functions.

The new cases are **non-abelian** fields. Example: K = ℚ(α) with α³ − 4α + 1 = 0. The polynomial has three real roots (so K is totally real), its discriminant is 229, a prime, and its Galois group is S<sub>3</sub>. Here ζ<sub>K</sub> is not a product of Dirichlet L-functions, so GRH alone says nothing about it.

## History and why it matters

| Date | Event |
|---|---|
| 1859 | Riemann states his hypothesis for ζ(s). |
| 20th century | The same question is asked for Dirichlet L-functions (GRH) and for Dedekind zeta functions (ERH). Since Dirichlet L-functions are special Hecke L-functions, ERH in its broad form implies GRH. |
| Sept–Oct 2026 | OpenAI's "quasi-Riemann hypothesis" preprint; Cureton and Thorner (with Axiom's AxiomProver) then show that ζ<sub>K</sub> has no zeros with Re s > 31/32 for **every** number field, formalized in Lean with only Lean's three standard axioms ([entry #3](cureton-thorner-31-32.html)). |
| 20 Nov 2026 | Levent Alpöge proposes an AI-assisted proof of GRH for Dirichlet L-functions, formalized in Lean ("the method of Alpöge and Claude", in Axiom's words). |
| 29 Nov 2026 | Axiom announces ERH for totally real and CM fields, building on Alpöge's work. |

**Why people care.** Many results in number theory and computer science are proved "assuming GRH" or "assuming ERH". Classic examples: an effective Chebotarev density theorem (how quickly primes split in a given way), Weinberger's result on Euclidean number fields with class number 1, and the deterministic version of the Miller primality test. Each case where ERH becomes a theorem turns some of these conditional results into unconditional ones, for the fields covered.

The preprint folder already contains one such application: a paper using the totally real case to show that a specific elliptic curve (the Elkies–Klagsbrun–Li curve) has rank exactly 32, without assuming the Birch and Swinnerton-Dyer conjecture. That claim depends on the main result, so it has the same status (see below).

## What Axiom claims, and when

The claim appears in three places, and they do not say quite the same thing.

| Source | What it says |
|---|---|
| **Post on X**, 29 Nov 2026 | Axiom "has proved" ERH for totally real and CM fields (and a second result on the Ramanujan–Petersson conjecture, not covered here), "both in Lean". No conditions are mentioned. Four days earlier Axiom had written that it had been sitting on the results for 2–3 weeks and invited guidance from the Lean community. |
| **Lean repository** (AxiomMath/erh-totally-real) | The proof is conditional on three published theorems, which enter Lean as axioms. |
| **Preprint** (AxiomMath/erh-preprint) | The proof is complete relative to the same three theorems. What is formalized in Lean is the deduction of the main theorems from them. |

**The exact results** (file main.lean). Each one says that an L-function is nonzero whenever Re s > 1/2:

| Lean name | Field | L-function |
|---|---|---|
| totallyReal_poleRemovedZeta | any totally real field k | ζ<sub>k</sub>, with its pole removed |
| totallyReal_normTwist | any totally real field k | L(s, χ ∘ N) for every Dirichlet character χ |
| totallyReal_uniformSign | any totally real field k | every finite-order Hecke character with the same sign at all real places |
| cm_poleRemovedZeta, cm_normTwist | any CM field | the same two as above |
| centralConj_poleRemovedZeta, centralConj_normTwist | any field with a complex conjugation that commutes with every embedding | the same two as above |

**Not claimed.** Number fields that are neither totally real nor CM (for example ℚ(∛2)), and Hecke characters of mixed sign. The preprint says plainly that for these the 31/32 half-plane of Cureton and Thorner is still the best known result.

## Verification status

**Short version (29 Nov 2026):** the Lean deduction looks clean in a static audit, but we have not built it. The result is **conditional** on three axioms, one of which rests on a preprint. No independent check of how those axioms are worded in Lean has been published yet, as far as we found.

<figure>
<img src="../figures/fig-axiom-erh-schema.svg" alt="Schema: three dashed boxes for the axioms (Yuan–Zhang, Dasgupta–Kakde, Dasgupta–Kakde–Silliman–Wang, the last an arXiv preprint) and one solid box for the Cureton–Thorner theorem feed into the Lean deduction, which yields the totally real results; an arrow labelled ζ_K = ζ_K⁺ · L(s, η) leads from them to the CM results.">
<figcaption>Lean checks the arrows, not the dashed boxes. Everything below the axioms is only as good as their Lean wording.</figcaption>
</figure>

What we looked at: commit c578e9b of AxiomMath/erh-totally-real (29 Nov 2026), Lean v4.36.0, Mathlib pinned at fc4f59e, and its dependency AxiomMath/DedekindZetaZeroFree at 15f9d0d.

### 1. refkit audit (static: the code is read, not compiled)

| Check | Result |
|---|---|
| Size | 2,612 Lean files and about 1.33 million lines in the closure of main.lean and external.lean |
| Axioms | exactly 3, all in external.lean, the one file the README allows to declare axioms; none anywhere else |
| sorry, admit | none in the code (the words appear only in comments) |
| native_decide, implemented_by, extern | none found |
| Warnings | 84, almost all `set_option backward.isDefEq.respectTransparency false` and 3 local instance removals. These change how the elaborator searches, not what the kernel accepts, so they are not soundness holes. |
| Not covered | the dependency library and vendored class field theory (36 modules refkit could not resolve) |

Not done: we have no Lean build on our machine, so no kernel check and no `#print axioms` of our own. The repository says its final axiom report is recorded separately.

### 2. Are the statements the real theorems?

We read the definitions behind the seven results.

- `entireRayHeckeL k χ` is defined as the unique entire function equal to (s − 1 if χ is principal, otherwise 1) × Σ χ(I) N(I)<sup>−s</sup> for Re s > 1. Multiplying by s − 1 only removes the pole. ✔
- If no such function existed, the definition would give 0. That junk value works against the claim ("≠ 0" would then be false), so the theorems cannot be true by accident. ✔
- L(s, χ ∘ N) is taken at modulus q, which drops finitely many Euler factors. Those factors have no zeros with Re s > 0, so nothing changes to the right of 1/2. ✔
- "CM field" is Mathlib's own definition (NumberField.IsCMField). ✔
- Taking k = ℚ in the first result gives the Riemann Hypothesis itself; that part comes from Alpöge's earlier work.

Verdict: the Lean statements say what the README says.

### 3. The three axioms: the real question

| Axiom | Assumes | Source status |
|---|---|---|
| averagedColmez | Yuan–Zhang, averaged Colmez formula (Thm 1.1) | Annals of Math. 2018, erratum 2023; also proved independently by Andreatta–Goren–Howard–Madapusi Pera |
| dasguptaKakde | strong Brumer–Stark away from 2 (Thm 1.3) | Annals of Math. 2023 |
| dkswDyadicUnits | Brumer–Stark over ℤ, at the prime 2 (Thm 1.1) | **arXiv preprint 2310.16399v1 (Oct 2023)**. We found no journal version, so "published" in the README is generous. |

The weak point is not the papers but how the axioms are written in Lean. Each axiom is stated with the project's **own** definitions (for example Faltings heights of CM abelian schemes, which Mathlib does not have). The three statement files import about 1,630 project files (about 770,000 lines). That overcounts, since imports also carry proofs, but it shows the axioms do not use Mathlib's vocabulary alone. If one of those definitions differs from the paper's, an axiom can say more than the paper proves, or even something false, and from a false axiom Lean will accept anything.

One spot check passed: the Yuan–Zhang formula needs the primitive quadratic L-function (an imprimitive one would change the value of L′/L at 0), and the code proves `quadChar_isPrimitive`. ✔

One inconsistency found: docs/averaged-colmez.md says the repository introduces no global axiom for this formula, while external.lean declares exactly that axiom. It looks like documentation left over from an earlier version. It does not affect correctness, but it should be fixed.

### 4. The announcement versus the code

The repository and the preprint state the three conditions clearly. The post on X does not. A fair reading: **Lean checks that the three theorems imply ERH for these fields; it does not check the three theorems, or that their Lean wording matches the papers.**

## The proof idea

This section follows the authors' own description (abstract and introduction of the preprint). We have not checked the 43,000-word argument.

**The squeeze, over ℚ (Alpöge and Claude).** Build one large determinant out of iterated theta lifts on unitary groups. Bound it from above and from below. The leading terms of the two bounds are equal, because one period can be evaluated exactly (over ℚ, by the Chowla–Selberg formula for a CM elliptic curve). What is left is a one-sided inequality for a sum over primes. A theorem of Landau then turns that one-sided inequality into "no zeros with Re s > 1/2". Roughly: Landau's theorem says a series with nonnegative terms has a singularity at the real point where it stops converging, and a zero to the right of 1/2 would force a singularity in the wrong place.

**What changes over a totally real field k.** Every ingredient that used ℚ is replaced:

| Over ℚ | Over a totally real field k |
|---|---|
| an imaginary quadratic field | a CM extension F = k(√−δ), chosen carefully |
| a CM elliptic curve | abelian varieties with multiplication by the integers of F |
| Chowla–Selberg formula | the averaged Colmez formula (axiom 1) |
| Stickelberger's theorem | the Brumer–Stark theorems (axioms 2 and 3), used to bound Selmer groups in the error term |
| the classical zero-free region | the Cureton–Thorner half-plane Re s > 31/32 |

**From totally real to CM fields.** If K is a CM field with totally real subfield K⁺, then ζ<sub>K</sub>(s) = ζ<sub>K⁺</sub>(s) · L(s, η), where η is the quadratic character of K/K⁺. That character is odd at every real place, so it has a uniform sign, and both factors are covered by the totally real results.

**Where it stops.** A character with mixed signs stays mixed after the trick above, so the method never reaches it, nor fields that are neither totally real nor CM.

## Short proofs of the key steps

There is no short proof of the theorem itself: the argument runs to 43,000 words and 1.3 million lines of Lean. What fits in a few lines are the three steps that connect the core result to the statements in the table. They are standard, and we give them in full, because they show exactly what the core theorem must deliver.

<div class="theorem" markdown="1">
**Lemma A (half the strip is enough).** *If ζ<sub>K</sub> has no zeros with Re s > 1/2, then every zero with 0 < Re s < 1 lies on the line Re s = 1/2.*
</div>

<div class="proof" markdown="1">
*Proof.* The completed function Λ<sub>K</sub>(s) = |d<sub>K</sub>|<sup>s/2</sup> Γ<sub>ℝ</sub>(s)<sup>r₁</sup> Γ<sub>ℂ</sub>(s)<sup>r₂</sup> ζ<sub>K</sub>(s) satisfies Λ<sub>K</sub>(s) = Λ<sub>K</sub>(1 − s) (Hecke). The gamma factors never vanish and have no poles with Re s > 0, so in the strip the zeros of ζ<sub>K</sub> are those of Λ<sub>K</sub>. A zero ρ with Re ρ < 1/2 would give a zero 1 − ρ with Re(1 − ρ) > 1/2, which is excluded. <span class="qed">∎</span>
</div>

<div class="theorem" markdown="1">
**Lemma B (abelian fields reduce to GRH).** *If K/ℚ is abelian, the zeros of ζ<sub>K</sub> with Re s > 0 are the zeros of a finite product of Dirichlet L-functions. So GRH implies ERH for K.*
</div>

<div class="proof" markdown="1">
*Proof.* By Kronecker–Weber, K corresponds to a group X of Dirichlet characters modulo some Q, with |X| = [K : ℚ], and every prime that ramifies in K divides Q. Remove from both sides the Euler factors at the primes dividing Q. At any other prime p, let f be the order of its Frobenius in Gal(K/ℚ). Then p splits into g = [K : ℚ]/f primes of norm p<sup>f</sup>, so ζ<sub>K</sub> has the factor (1 − p<sup>−fs</sup>)<sup>−g</sup>. The values χ(p) for χ in X run through the f-th roots of unity, each g times, and ∏<sub>ω<sup>f</sup> = 1</sub>(1 − ωx) = 1 − x<sup>f</sup>. So the factor of ∏<sub>χ ∈ X</sub> L(s, χ) at p is the same. The removed factors have the form (1 − u p<sup>−s</sup>)<sup>−1</sup> with |u| ≤ 1, which neither vanish nor blow up when Re s > 0. <span class="qed">∎</span>
</div>

<div class="theorem" markdown="1">
**Lemma C (CM fields reduce to totally real ones).** *Let K be a CM field with totally real subfield K⁺, and η the quadratic Hecke character of K⁺ attached to K/K⁺. Then ζ<sub>K</sub>(s) = ζ<sub>K⁺</sub>(s) · L(s, η), and η has the same sign, −1, at every real place of K⁺.*
</div>

<div class="proof" markdown="1">
*Proof.* Compare the Euler factors at a prime 𝔭 of K⁺, with q = N𝔭.

- 𝔭 splits in K: ζ<sub>K</sub> has the factor (1 − q<sup>−s</sup>)<sup>−2</sup>, and η(𝔭) = 1.
- 𝔭 is inert: ζ<sub>K</sub> has (1 − q<sup>−2s</sup>)<sup>−1</sup> = (1 − q<sup>−s</sup>)<sup>−1</sup>(1 + q<sup>−s</sup>)<sup>−1</sup>, and η(𝔭) = −1.
- 𝔭 ramifies: ζ<sub>K</sub> has (1 − q<sup>−s</sup>)<sup>−1</sup>, and η(𝔭) = 0.

In every case the factor equals (1 − q<sup>−s</sup>)<sup>−1</sup>(1 − η(𝔭)q<sup>−s</sup>)<sup>−1</sup>. Since K is totally imaginary, every real place of K⁺ becomes complex in K, so η is −1 at each of them. <span class="qed">∎</span>
</div>

Putting it together: ζ<sub>K⁺</sub> is covered by the totally real zeta result, and L(s, η) by the uniform-sign result. L(s, η) has no pole, so a zero of ζ<sub>K</sub> with Re s > 1/2 would be a zero of one of the two factors, which is excluded. That is the arrow at the bottom of the figure. (The Lean code reaches the CM statements by a slightly different route, through twists of modulus 4q.)

## Links and sources

**Axiom's work**

- [Lean repository: AxiomMath/erh-totally-real](https://github.com/AxiomMath/erh-totally-real) (audited at commit c578e9b)
- [Preprint (PDF)](https://github.com/AxiomMath/erh-preprint/blob/main/paper.pdf), also at [hexagonmath.org/2611.01389v1](https://hexagonmath.org/2611.01389v1)
- [Dependency: AxiomMath/DedekindZetaZeroFree](https://github.com/AxiomMath/DedekindZetaZeroFree) (Cureton–Thorner, Re s > 31/32), paper at [hexagonmath.org/2610.00200v1](https://hexagonmath.org/2610.00200v1)
- Axiom's posts on X, 25 and 29 November 2026

**The three results used as axioms**

- Yuan and Zhang, On the averaged Colmez conjecture, Annals of Mathematics 187 (2018): [doi:10.4007/annals.2018.187.2.4](https://doi.org/10.4007/annals.2018.187.2.4); erratum (2023): [doi:10.4007/annals.2023.198.2.8](https://doi.org/10.4007/annals.2023.198.2.8)
- Dasgupta and Kakde, On the Brumer–Stark conjecture, Annals of Mathematics 197 (2023): [doi:10.4007/annals.2023.197.1.5](https://doi.org/10.4007/annals.2023.197.1.5)
- Dasgupta, Kakde, Silliman and Wang, The Brumer–Stark conjecture over ℤ: [arXiv:2310.16399v1](https://arxiv.org/abs/2310.16399v1)

**Background**

- [Generalized Riemann hypothesis (Wikipedia)](https://en.wikipedia.org/wiki/Generalized_Riemann_hypothesis)
- [refkit](https://github.com/VisualStudi22/refkit), the audit tool used in the verification section
