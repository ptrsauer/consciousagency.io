---
title: What Do You Own When You Cannot Read the Proof?
date: 2026-12-11
slug: what-do-you-own-when-you-cannot-read-the-proof
description: A machine-checked proof of the Riemann Hypothesis exists and no human understands it. What exactly do we have, and what is still missing?
series: The Unfolded Universe
order: 1
builds_on: 
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

On 20 November 2026 Levent Alpöge published a note of 4 pages. Its claim: "I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis." [1] The note does not contain the proof. The proof is a Lean export of 175,187 files and 17,374,215 lines [2]. A day later the Lean FRO and the Mathlib Initiative confirmed that the statement being proved is the one Mathlib itself calls the Riemann Hypothesis, and wrote: "We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct." [3] By 27 November Andrew Sutherland at MIT had pushed the whole export through two independently written kernels. Both accepted it [2].

The other half of the status report came from Daniel Litt, who called the proof "exceedingly likely to be correct". The same press report quotes him with: "No human understands it yet." [4] There is no human-readable proof, no peer review, no journal. The Clay Mathematics Institute spoke of "a moment of enormous historic significance" and in the same update of a journey "to the required state of rigorous human understanding" that "will undoubtedly be arduous" [5].

<figure id="fig-sizes" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 194" role="img" aria-label="Lines of Lean code. Mathlib, the whole community library: 2.5 million lines. The machine-written proof of Fermat's Last Theorem from September 2026: 13 million lines. The Riemann Hypothesis export from November 2026: 17.4 million lines, 6.9 times Mathlib." style="max-width: 620px; width: 100%; height: auto;">
<g font-family="var(--sans, sans-serif)" fill="var(--fg, #111)">
  <text x="320" y="20" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)" letter-spacing="2">LINES OF LEAN</text>
  <text x="250" y="62" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5">Mathlib, the whole library</text>
  <rect x="262" y="50" width="36.2" height="14" fill="var(--fg-soft, #4a4a44)"/>
  <text x="306" y="62" font-size="12.5">2.5 million lines</text>
  <text x="250" y="98" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5">Fermat's Last Theorem, Sept 2026</text>
  <rect x="262" y="86" width="186.3" height="14" fill="var(--accent, #059669)"/>
  <text x="456" y="98" font-size="12.5">13 million</text>
  <text x="250" y="134" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5">Riemann Hypothesis, Nov 2026</text>
  <rect x="262" y="122" width="249.0" height="14" fill="var(--accent, #059669)"/>
  <text x="519" y="134" font-size="12.5">17.4 million</text>
  <line x1="262" y1="154" x2="520" y2="154" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <line x1="262" y1="154" x2="262" y2="158" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <text x="262" y="172" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">0</text>
  <line x1="333.7" y1="154" x2="333.7" y2="158" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <text x="334" y="172" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">5M</text>
  <line x1="405.3" y1="154" x2="405.3" y2="158" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <text x="405" y="172" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">10M</text>
  <line x1="477" y1="154" x2="477" y2="158" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <text x="477" y="172" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">15M</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Mathlib was written by 772 contributors. The two proofs were generated with a model, the first in 11 days according to its vendor.</figcaption>
</figure>

## A certificate

What exists, then, is a certificate. A kernel is a small program that checks every step of a formal proof against the rules of the logic, and it is the only part of the system anyone has to trust. Two kernels by different authors said yes. That is strong evidence that the theorem is true, and no evidence at all about why. For scale: the export is 6.9 times the size of all of Mathlib, going by my reading of the project's statistics data [2,6], and larger than the 13 million lines that Anthropic reported for its Lean proof of Fermat's Last Theorem in September [7].

In July I ended a series on this blog with the claim that a hard enough verifier makes trust in the searcher unnecessary ([The Untrusted Searcher](/posts/the-untrusted-searcher/)). I did not expect the test case to arrive this soon or at this size. Terence Tao told the International Congress the same month that "we will transition from an era of proof scarcity to an era of proof abundance" [8]. In November 2025 he had already described what abundance leaves out: machine-generated proofs "can produce proof artefacts which may indeed be completely correct and pass all verification tests, yet lack the penumbra of additional insight and understanding that the human-powered process organically generates" [9].

So the inventory is short. We own a yes, and we can build on it: every later Lean proof may cite the theorem and the kernel will accept the citation. We do not own the reasons, a method we could carry to the next problem, or a sentence that a number theorist could say to a student.

## Four moves

I spent two afternoons in December pushing on the question of what mathematics becomes under these conditions, in a long conversation with an AI model that kept notes while we talked. My working picture has four moves. Machines unfold mathematics into a checked universe of statements, far larger than anyone can read. We explore that universe the way physicists explore the one outside, by observation. We condense what we find into a few concepts that explain a lot. And for whatever stays out of reach, someone translates: hands us models that are not wrong, but at our level.

The weak point of the picture is at the entrance. To ask the checked universe a question I first have to state it formally, which is a translation from human into machine language, and the kernel cannot check that one. On 227 university-level statements the best current tool produced Lean that compiled in 87.2 percent of cases and was judged faithful to the original statement in 57.7 percent, because "Lean 4 verifies that a generated declaration is well typed in Mathlib, but cannot check whether it states what the user intended" [10]. A certificate is only as good as the sentence it certifies. Kevin Buzzard puts this first among the things to ask about any machine-checked claim: "Question 1. Does the Lean statement match the informal statement?" [11] In the Riemann case that sentence had been written by people, years earlier, in Mathlib, which is the reason the confirmation of 21 November mattered so much.

This series takes the four moves one at a time, in 23 short essays, each around one question. Most of the picture held up when I pushed on it. Some of it turned around: I started out thinking of us as the adults who explain, and ended up less sure who the children are. The first question is the one in the title, and I mean it literally. Two kernels have accepted 17,374,215 lines that nobody has read. What exactly do we own now that we did not own on 19 November?

*Sources:*<br>
[1] Note of 20 November (remark.pdf), L. Alpöge (2026). [alpo.ge](https://alpo.ge/remark.pdf)<br>
[2] *Verification files for the Lean proof of the Riemann Hypothesis*, A. Sutherland (2026). [math.mit.edu](https://math.mit.edu/~drew/grh/)<br>
[3] *Lean verification of the Riemann Hypothesis*, Lean FRO and Mathlib Initiative (2026). [leanprover-community.github.io](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)<br>
[4] *'The sacred object in mathematics': The Riemann hypothesis, AI and a proof no human can read*, phys.org (2026). [phys.org](https://phys.org/news/2026-11-sacred-mathematics-riemann-hypothesis-ai.html)<br>
[5] *Millennium Prize Problems Update*, Clay Mathematics Institute (2026). [claymath.org](https://www.claymath.org/news/millennium-prize-problems-update/)<br>
[6] *Mathlib statistics*, Mathlib community (2026). [mathlib.org](https://mathlib.org/mathlib_stats.html)<br>
[7] *Formalizing Fermat's Last Theorem*, Anthropic (2026). [anthropic.com](https://www.anthropic.com/research/formalizing-fermats-last-theorem)<br>
[8] *Mathematics in the age of AI*, T. Tao, ICM slides (2026). [teorth.github.io](https://teorth.github.io/tao-web/slides/age-of-ai-icm-2026.pdf)<br>
[9] *Discussion: AI-written mathematical proofs*, T. Tao, Lean Zulip (2025). [leanprover-community.github.io](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Discussion.3A.20AI-written.20mathematical.20proofs.html)<br>
[10] *Beyond Compilation: Evaluating Faithful Natural-Language-to-Lean Statement Formalization*, K. Zhang et al. (2026). [arxiv.org](https://arxiv.org/abs/2606.31002)<br>
[11] *…and the proof is checked in Lean*, K. Buzzard, Xena Project (2026). [xenaproject.wordpress.com](https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/)

