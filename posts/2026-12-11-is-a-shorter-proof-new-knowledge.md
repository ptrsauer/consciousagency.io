---
title: Is a Shorter Proof New Knowledge?
date: 2026-12-11
slug: is-a-shorter-proof-new-knowledge
description: A proof of 17 million lines is a binary. Shortening it adds no information in the strict sense, and it may still be the most valuable thing left to do.
series: The Unfolded Universe
order: 4
builds_on: 3
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

I come to mathematics from programming languages, and what I see in the machine-checked proof of the Riemann Hypothesis from November 2026, an export of 17,374,215 lines of Lean [1], is a binary.

The correspondence is exact. Propositions are types and proofs are programs: the principle was "discovered by Curry (1958) for propositional logic and extended to predicate logic by Howard (1980) and de Bruijn (1970)" [2], and Lean is built on it (the longer story is in [The Most Productive Failure](/posts/the-most-productive-failure/)). So the analogy can be read off layer by layer. The axioms and inference rules are the instruction set. The kernel is the CPU, small and literal-minded and the only part you have to trust. Mathlib is the standard library: 298,674 theorems and 142,983 definitions on 9 December, written by 772 contributors [3]. A concept like "group" or "manifold" is a construct of a high-level language. It compiles down to axioms, and nobody wants to read the result.

<figure id="fig-stack" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 292" role="img" aria-label="Two stacks side by side. Computing, bottom to top: machine code on a CPU, the standard library, a high-level language, the program you wanted. Mathematics in Lean, bottom to top: axioms checked by the kernel, Mathlib, concepts and definitions, the theorem you wanted." style="max-width: 620px; width: 100%; height: auto;">
<g font-family="var(--sans, sans-serif)" fill="var(--fg, #111)">
  <text x="320" y="20" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)" letter-spacing="2">THE SAME STACK, TWICE</text>
  <text x="169" y="46" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)" letter-spacing="1.5">COMPUTING</text>
  <text x="471" y="46" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)" letter-spacing="1.5">MATHEMATICS IN LEAN</text>
  <rect x="62" y="62" width="214" height="38" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1"/>
  <text x="169" y="86" text-anchor="middle" font-family="var(--serif, serif)" font-size="13.5">the program you wanted</text>
  <rect x="364" y="62" width="214" height="38" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1"/>
  <text x="471" y="86" text-anchor="middle" font-family="var(--serif, serif)" font-size="13.5">the theorem you wanted</text>
  <text x="320" y="85" text-anchor="middle" font-size="15" fill="var(--fg-soft, #4a4a44)">≈</text>
  <rect x="62" y="112" width="214" height="38" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1"/>
  <text x="169" y="136" text-anchor="middle" font-family="var(--serif, serif)" font-size="13.5">a high-level language</text>
  <rect x="364" y="112" width="214" height="38" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1"/>
  <text x="471" y="136" text-anchor="middle" font-family="var(--serif, serif)" font-size="13.5">concepts and definitions</text>
  <text x="320" y="135" text-anchor="middle" font-size="15" fill="var(--fg-soft, #4a4a44)">≈</text>
  <rect x="62" y="162" width="214" height="38" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1"/>
  <text x="169" y="186" text-anchor="middle" font-family="var(--serif, serif)" font-size="13.5">the standard library</text>
  <rect x="364" y="162" width="214" height="38" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1"/>
  <text x="471" y="186" text-anchor="middle" font-family="var(--serif, serif)" font-size="13.5">Mathlib</text>
  <text x="320" y="185" text-anchor="middle" font-size="15" fill="var(--fg-soft, #4a4a44)">≈</text>
  <rect x="62" y="212" width="214" height="38" fill="none" stroke="var(--accent, #059669)" stroke-width="1.6"/>
  <text x="169" y="236" text-anchor="middle" font-family="var(--serif, serif)" font-size="13.5">machine code on a CPU</text>
  <rect x="364" y="212" width="214" height="38" fill="none" stroke="var(--accent, #059669)" stroke-width="1.6"/>
  <text x="471" y="236" text-anchor="middle" font-family="var(--serif, serif)" font-size="13.5">axioms, checked by the kernel</text>
  <text x="320" y="235" text-anchor="middle" font-size="15" fill="var(--fg-soft, #4a4a44)">≈</text>
  <line x1="40" y1="66" x2="40" y2="246" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.7"/>
  <path d="M 36.0 239.0 L 40.0 246.0 L 44.0 239.0" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1" stroke-opacity="0.7"/>
  <line x1="600" y1="66" x2="600" y2="246" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.7"/>
  <path d="M 596.0 239.0 L 600.0 246.0 L 604.0 239.0" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1" stroke-opacity="0.7"/>
  <text x="320" y="272" text-anchor="middle" font-size="12" fill="var(--fg-soft, #4a4a44)">everything reduces to the bottom layer; nobody reads it there</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">The two columns line up by construction: in Lean a proposition is a type and a proof is a program of that type.</figcaption>
</figure>

Seen this way the export is the bottom of a stack whose top is missing. It is 6.9 times the size of all of Mathlib, going by my reading of the project's statistics data [1,3]. For a reader it is compiled output: no definitions and lemmas whose names tell you what the proof is about.

## Measured

The stack picture says how to judge an abstraction, and it is how a compiler engineer would do it: by how much shorter the program gets. In an earlier post I argued that [notation is compute](/posts/notation-is-compute/), that place value moved the work of multiplication out of the expert's head and into the representation. A definition does the same thing one floor up, and the effect has been measured. A model trained to pull reusable lemmas out of the Metamath library of formal proofs extracted 16 new theorems. After refactoring the new theorems were used 733.5 times on average and 14,092 of 27,220 proofs became shorter, although compression had not been the training objective [4]. A second study treats a knowledge base as "a grammar that compresses a set of gigantic proof trees" and gets a reduction of 7 percent from automatically introduced lemmas, between 4 and 30 percent depending on the topic [5].

Mathematicians have always treated the short proof as a find in its own right. Paul Erdős "liked to talk about The Book, in which God maintains the perfect proofs for mathematical theorems" [6]. A second proof of a known theorem gets published when it shows why.

## Nothing new, strictly speaking

There is an objection, and I raised it myself in the conversation [this series](/series/the-unfolded-universe/) grew out of, coming from the other side. I had been arguing that real progress needs new information, and that new information comes from outside: from observation and experiment. Simulations, synthetic data and world models can sharpen a smaller model, but they cannot tell it anything the larger one did not contain. Information theory has a theorem of this shape. If Z is computed from Y alone, Z cannot know more about the source X than Y did [7].

By that standard a shorter proof contains nothing new, and neither does any theorem. Everything provable is already fixed by the axioms. Yet nobody who has understood a proof would say they learned nothing.

The way out is to separate two kinds of new. New information can only come from outside. New accessibility can come from inside, through computation. Charles Bennett's notion of logical depth describes the second kind: roughly, the depth of an object is the running time of the near-shortest programs that produce it [8]. The digits of a deep object are all implied by a short description, and you still have to do the long computation to get them. A theorem with a short statement and a long proof is deep in that sense. A new concept that shortens the proof makes the theorem reachable for observers with less time, and in Jürgen Schmidhuber's theory of curiosity, where interest is the rate at which a description gets shorter, that shortening is exactly what progress is [9].

So yes, I count a shorter proof as knowledge, of the second kind. Physics needs both kinds. Mathematics lives almost entirely on the second, which may be why it was the first science where machines could run ahead: they did not have to wait for a measurement. (Whether synthetic data can stand in for real observations outside mathematics is an open empirical question, and I hold my view on it loosely.)

The 14,092 proofs above became shorter for the system that checks them. Whether they became shorter for a person is a separate measurement, and I know of nobody who has made it. Does a proof that got shorter for the machine also get shorter for me?

*Sources:*<br>
[1] *Verification files for the Lean proof of the Riemann Hypothesis*, A. Sutherland (2026). [math.mit.edu](https://math.mit.edu/~drew/grh/)<br>
[2] *Intuitionistic Type Theory*, Stanford Encyclopedia of Philosophy. [plato.stanford.edu](https://plato.stanford.edu/entries/type-theory-intuitionistic/)<br>
[3] *Mathlib statistics*, Mathlib community (2026). [mathlib.org](https://mathlib.org/mathlib_stats.html)<br>
[4] *REFACTOR: Learning to Extract Theorems from Proofs*, J. P. Zhou, Y. Wu, Q. Li, R. Grosse (2024). [arxiv.org](https://arxiv.org/abs/2402.17032)<br>
[5] *Mathematical Knowledge Bases as Grammar-Compressed Proof Terms*, C. Wernhard, Z. Zombori (2025). [arxiv.org](https://arxiv.org/abs/2505.12305)<br>
[6] *Proofs from THE BOOK*, M. Aigner, G. M. Ziegler (1998), preface. [archive.org](https://archive.org/details/MartinAignerGnterM.ZieglerAuth.ProofsFromTHEBOOK)<br>
[7] *Lecture Notes on Information Theory*, Y. Polyanskiy, Y. Wu (2016). [ocw.mit.edu](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/5d8f16adc3385c9ff2975b121bd620e4_MIT6_441S16_course_notes.pdf)<br>
[8] *Sophistication vs Logical Depth*, L. Antunes, B. Bauwens, A. Souto, A. Teixeira (2017). [arxiv.org](https://arxiv.org/abs/1304.8046)<br>
[9] *Driven by Compression Progress*, J. Schmidhuber (2009). [arxiv.org](https://arxiv.org/abs/0812.4360)

