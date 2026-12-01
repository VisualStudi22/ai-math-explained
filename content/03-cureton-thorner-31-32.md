number: 3
slug: cureton-thorner-31-32
title: A zero-free half-plane for every Dedekind zeta function
date: 2026-11-29
claim: No Dedekind zeta function has zeros with Re s > 31/32. Unconditional, formalized in Lean with standard axioms only.
statement: yes
axioms: yes
built: no
refereed: no
axioms_note: The repository reports only Lean's three standard axioms; our static audit found no others.
built_note: We read the code with refkit but have not compiled it or run Comparator.
refereed_note: Preprint; the review on record is by an AI agent.
image: fig-zero-free-regions.png
---
## The problem

The Dedekind zeta function ζ<sub>K</sub>(s) of a number field K was introduced in [entry #2](axiom-erh.html). The Extended Riemann Hypothesis says its zeros in the strip 0 < Re s < 1 all lie on the line Re s = 1/2. Nobody can prove that in general, so mathematicians ask a weaker question: **how close to the line Re s = 1 can a zero be?**

- **Classical answer** (de la Vallée Poussin for ζ, Landau for ζ<sub>K</sub>): there are no zeros in a thin region next to Re s = 1. But the region gets thinner as you go up the strip and as the field gets bigger, so it never contains a fixed half-plane.
- **Quasi-Riemann hypothesis**: a fixed number σ < 1 such that there are no zeros at all with Re s > σ.

**The result.** Cureton and Thorner prove that **for every number field K, ζ<sub>K</sub>(s) has no zeros with Re s > 31/32** (= 0.96875). The same holds for every finite-order Hecke L-function over K wherever it has no pole.

<figure>
<img src="../figures/fig-zero-free-regions.svg" alt="The right edge of the critical strip. A green band from Re s = 31/32 to 1 is zero-free for every number field; a hatched band from 7/8 to 31/32 is zero-free for Dirichlet L-functions only; a thin dashed curve shows the classical region hugging Re s = 1; a cross near s = 1 on the real axis marks where a Siegel zero would be.">
<figcaption>The new result is a band of fixed width, 1/32, along the whole edge of the strip, for every number field. The classical region is thinner and shrinks as you go up the strip and as the field grows, and it leaves room for one exceptional real zero (the cross). The band does not.</figcaption>
</figure>

**Example.** For K = ℚ(i), ζ<sub>K</sub>(s) = ζ(s) · L(s, χ<sub>4</sub>), where χ<sub>4</sub> is the character mod 4. The theorem says neither factor vanishes to the right of 0.96875. For ℚ and ℚ(i) that is weaker than what was already claimed for Dirichlet L-functions (7/8, see History). The point is the word **every**: the result covers non-abelian fields like the cubic field of discriminant 229 from entry #2, where ζ<sub>K</sub> is not a product of Dirichlet L-functions.

**Why one half-plane is a big deal.** A possible "Siegel zero" is a real zero very close to 1, at distance about c / log(discriminant). As the field grows, such a zero would sit closer and closer to 1, so it would eventually fall inside the half-plane Re s > 31/32. The theorem therefore rules out Siegel zeros for all but finitely many fields, a problem open since the 1930s.

## History and why it matters

| Date | Event |
|---|---|
| 1896 | Hadamard and de la Vallée Poussin show ζ(s) ≠ 0 on the line Re s = 1, which proves the prime number theorem. De la Vallée Poussin adds the first zero-free region. |
| 1903 | Landau proves the prime ideal theorem for number fields, with a zero-free region for ζ<sub>K</sub>. |
| 1930s | Landau and Siegel isolate the problem of a possible exceptional real zero near 1 (the "Siegel zero"). It stays open. |
| 6 Oct 2026 | OpenAI releases 377 results from an internal model. One claims the quasi-Riemann hypothesis: no zeros with Re s > 7/8 for every Dirichlet L-function, including ζ. A shorter companion paper gives 11/12. The 7/8 paper was formally verified in Lean. |
| 12 Oct 2026 | Cureton and Thorner post the 31/32 result for every number field, proved and formalized with Axiom's AxiomProver. A second version follows on 14 October. |
| 29 Nov 2026 | Axiom uses the 31/32 half-plane as one ingredient of its ERH claim ([entry #2](axiom-erh.html)). |

**Why people care.** Maksym Radziwiłł told Quanta that most consequences of the Riemann Hypothesis already follow from quasi-RH. For number fields, a zero-free half-plane Re s > σ gives, among other things:

- the prime ideal theorem with an error term of size about x<sup>σ</sup> instead of a much weaker one;
- better effective versions of Chebotarev's density theorem (how primes split in extensions);
- no Siegel zeros (see above). Their possible existence is the reason Siegel's lower bound for class numbers is ineffective (it comes with no computable constant).

## What was proved, by whom, and when

**The paper:** Dean Cureton and Jesse Thorner, *A quasi-Riemann hypothesis for Dedekind zeta functions*, Hexagon 2610.00200. Version 1 (33 pages) is dated 12 October 2026; version 2 (36 pages) was submitted on 14 October, with no changelog.

- **Theorem 1.1:** for every number field K, ζ<sub>K</sub> has no zeros with Re s > 31/32.
- **Corollary 1.2:** the same for finite-order Hecke L-functions over K; for non-principal characters this includes s = 1.

**Who did what.** According to the repository and the paper's provenance statement:

- Cureton and Thorner directed the research and made the mathematical judgments.
- AxiomProver, Axiom Math's AI system, generated the proofs and the Lean formalization under their direction.
- The paper page labels the text a mix of human-written and AI-generated text, and rates human understanding as "some parts". That is an unusually honest label, and worth keeping in mind.
- The authors call the formalization of Kazhdan and Patterson's metaplectic forms, extended to all number fields, the hardest part.

**What it reuses.** Mathlib; the Tau Ceti project; 1,658 vendored modules of a class field theory formalization; Dedekind zeta code adapted from the FLT project (via lean-pool); and analytic number theory code adapted from OpenAI's math repository. AI-for-math results are now building on each other: OpenAI, then Cureton–Thorner, then Axiom's ERH claim.

## Verification status

**Short version (29 Nov 2026):** the strongest status of our three entries so far. The result is **unconditional**: no extra axioms. The Lean statement matches the theorem, and the static audit is clean. Caveats: we have not built it ourselves, the review on record is by an AI agent, not a human referee, and the Lean code formalizes version 1 of the paper while version 2 is current.

What we looked at: commit 15f9d0d of AxiomMath/DedekindZetaZeroFree (25 Nov 2026), Lean v4.36.0, Mathlib pinned at fc4f59e.

### 1. refkit audit (static: the code is read, not compiled)

| Check | Result |
|---|---|
| Size | 5,528 Lean files in the repository; the proof of the Solution file depends on 3,851 of them, about 758,000 lines |
| Axioms | **none declared** |
| sorry | none, apart from the two intentional placeholders in the Challenge file (explained below) |
| Warnings | 1,320. Of these, 1,296 are `backward.isDefEq.respectTransparency` switches, 3 are `allowUnsafeReducibility` (two adele-ring definitions made locally reducible) and 8 are local instance removals. All of these change how the elaborator searches, not what the kernel accepts. |
| `run_cmd` blocks | 6. We read each one: they only ask Lean to generate equation or congruence lemmas, which still pass through the kernel. |
| Not covered | the Tau Ceti dependency (49 modules refkit could not resolve) |

### 2. How the repository is set up for checking

The repository uses the **Challenge / Solution** pattern:

- `Challenge/DedekindZetaChallenge.lean` states the two theorems with `sorry` in place of the proofs. This short file is what a referee has to read.
- `Solution/DedekindZetaSolution.lean` proves the same statements from the library.
- `comparator.json` asks a tool to confirm that the Solution proves exactly the Challenge statements, using only Lean's three standard axioms (propext, Quot.sound, Classical.choice).

We could not run Comparator ourselves (no Lean build). The repository reports that the full build passes with those three axioms only, and that the review was done by an agent. It also says, fairly, that this does not establish a line-by-line match between the paper and the Lean proof.

### 3. The statements, read line by line

**Theorem `main`.** For every number field K there is a function f that is holomorphic everywhere except at 1, equals Mathlib's `NumberField.dedekindZeta K` when Re s > 1, and is nonzero whenever Re s > 31/32 and s ≠ 1.

- Mathlib defines `dedekindZeta K` as Σ a<sub>n</sub> n<sup>−s</sup>, where a<sub>n</sub> counts the ideals of norm n. That is exactly Σ N(I)<sup>−s</sup>. ✔
- The plane minus one point is connected, so any such f must be *the* analytic continuation of ζ<sub>K</sub>. There is no room for a substitute function. ✔
- Only standard Mathlib definitions appear. ✔

**Theorem `heckeCorollary`.** Here the Challenge file defines its own `RayClassCharacter`, so that definition must be checked too. It is a function on ideals that is multiplicative, equals 1 on the whole ring, is 0 exactly on the zero ideal and on ideals not coprime to the modulus m, and equals 1 on every principal ideal (α) with α ≡ 1 mod m and α totally positive. That is precisely a character of the narrow ray class group mod m, which is a finite group, so these characters automatically have finite order. ✔

The theorem then says: the Dirichlet series Σ χ(I) N(I)<sup>−s</sup> converges to f for Re s > 1, f is holomorphic away from 1 (everywhere if χ is not principal), and f ≠ 0 for Re s > 31/32, including at s = 1 when χ is not principal. ✔

Verdict: the Challenge says what the paper says.

## The proof idea

The paper's page gives only a high-level outline, and we have not read the 36-page proof. Step 1 we read directly in the Lean code; step 2 is the authors' description.

**Step 1: make the field bigger (we checked this in the Lean code).** Replace K by F = K(e<sup>2πi/12</sup>), the field obtained by adding the 12th roots of unity. The extension F/K is abelian, so

<p class="display">ζ<sub>F</sub>(s) = ζ<sub>K</sub>(s) · (a product of Hecke L-functions with no pole).</p>

A zero of ζ<sub>K</sub> would therefore also be a zero of ζ<sub>F</sub>. So it is enough to prove the theorem for fields that contain the 12th roots of unity. The top-level Lean proof is exactly these two lines: prove it for F, then transfer it down to K.

**Step 2: fields containing the 12th roots of unity (authors' outline).** Here the paper follows the strategy of recent work on Artin's primitive root conjecture, which had obtained the zero-free half-plane Re s > 1 − 10⁻⁶ for Hecke L-functions over cyclotomic fields containing e<sup>2πi/12</sup>. The main tools are:

- **metaplectic forms** (Kazhdan–Patterson): automorphic forms on covering groups whose coefficients are built from higher power residue symbols, such as Patterson's cubic analogue of the theta series. Having the 12th roots of unity in the field is what makes the cubic, quartic and sextic symbols available. Sextic symbols appear throughout the Lean library.
- **Landau's theorem** (1903), the same kind of positivity argument as in entry #2: a Dirichlet series with nonnegative coefficients has a singularity at the real point where it stops converging.

OpenAI's 7/8 proof also rests on metaplectic forms, according to Quanta, so the two proofs share a family of ideas.

**Why 31/32?** The paper's page does not say where the constant comes from, and we have not worked it out.

## Short proofs of the key steps

The core estimate, for fields that contain the 12th roots of unity, is a 36-page argument. The two steps around it are short, and we give them in full.

<div class="theorem" markdown="1">
**Lemma A (going down).** *Let F/K be a finite abelian extension of number fields. If ζ<sub>F</sub> has no zeros with Re s > σ, s ≠ 1, then neither does ζ<sub>K</sub>.*
</div>

<div class="proof" markdown="1">
*Proof.* By class field theory, ζ<sub>F</sub>(s) = ζ<sub>K</sub>(s) · ∏<sub>χ ≠ 1</sub> L(s, χ), the product running over the nontrivial characters of Gal(F/K), seen as primitive Hecke characters of K. Each of these L-functions is entire (Hecke). So a zero ρ ≠ 1 of ζ<sub>K</sub> is also a zero of ζ<sub>F</sub>. <span class="qed">∎</span>
</div>

For F = K(e<sup>2πi/12</sup>), the Galois group Gal(F/K) embeds in (ℤ/12ℤ)<sup>×</sup>, which is abelian, so Lemma A applies. This is the top-level step of the Lean proof (`dedekindZeta_zeroFree_of_abelian_extension`).

<div class="theorem" markdown="1">
**Corollary B (Siegel zeros).** *Fix c > 0. Only finitely many number fields K ≠ ℚ have a real zero β of ζ<sub>K</sub> with β > 1 − c / log|d<sub>K</sub>|.*
</div>

<div class="proof" markdown="1">
*Proof.* Such a β is not 1, where ζ<sub>K</sub> has a pole, so the theorem gives β ≤ 31/32. Then 1 − c / log|d<sub>K</sub>| < 31/32, that is, log|d<sub>K</sub>| < 32c. By Hermite's theorem, only finitely many number fields have discriminant below a given bound. <span class="qed">∎</span>
</div>

The same two lines work for real Dirichlet characters, which are ray class characters of ℚ and so are covered by the Hecke corollary: a zero β > 1 − c / log q of L(s, χ) with χ real modulo q forces log q < 32c.

## Links and sources

**The result**

- Cureton and Thorner, *A quasi-Riemann hypothesis for Dedekind zeta functions*: [version 1](https://hexagonmath.org/2610.00200v1), [version 2](https://hexagonmath.org/2610.00200v2)
- [Lean repository: AxiomMath/DedekindZetaZeroFree](https://github.com/AxiomMath/DedekindZetaZeroFree) (audited at commit 15f9d0d), with the Challenge file in `Challenge/DedekindZetaChallenge.lean`
- [Mathlib's definition of the Dedekind zeta function](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/NumberTheory/NumberField/DedekindZeta.lean) at the pinned commit

**Context**

- [AI Proved the Quasi-Riemann Hypothesis. What Happens Now?](https://quantamagazine.org/ai-proved-the-quasi-riemann-hypothesis-what-happens-now-20261019) (Quanta Magazine, 19 Oct 2026)
- [OpenAI's math repository](https://github.com/openai/math), source of the 7/8 and 11/12 papers
- [refkit](https://github.com/VisualStudi22/refkit), the audit tool used in the verification section
