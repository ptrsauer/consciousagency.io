---
title: Can a Concept Be Too Compressed?
date: 2026-12-11
slug: can-a-concept-be-too-compressed
description: If shorter is always better, mathematics ends in one concept that covers everything. Linear algebra is my reason not to believe in that endpoint.
series: The Unfolded Universe
order: 5
builds_on: 3, 4
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

A useful way to think about mathematical concepts is as compression. A good definition lets you say in one line what used to take a page, and proofs that use it get shorter. That effect is measurable: when a model extracted 16 reusable lemmas from the Metamath library, 14,092 of 27,220 proofs became shorter [1]. Jürgen Schmidhuber built a whole theory of curiosity on the idea that progress is the shortening of an observer's description of the world [2].

Follow that to the end and you get a single concept that covers everything. I don't believe in that endpoint, and linear algebra is my reason.

## The matrix and the system

A large part of mathematics can be written as matrix multiplication. "System of equations" is the less general notion, one reading of the same object, and by a pure compression count it is redundant. But it makes me ask different things. With a system of equations in front of me I ask whether it has a solution and how many. With a matrix I ask about rank and eigenvalues.

So a good concept shortens two things, the description and the path to the next question, and description length, the measure Schmidhuber's theory runs on [2], only sees the first. (Minimum description length comes closest, since it counts the model plus the data given the model. The questions a model suggests appear in neither term.) David Deutsch attacks the measure from another side. There is no scale of simplicity prior to physics, he said in an interview: "Simplicity is not prior to science; it's posterior" [3]. What counts as short depends on the concepts you already hold. A concept can be so general that it no longer suggests anything. Then it is too compressed for the person holding it, even if nothing about it is wrong.

## Where the machines are weak

This is where I had to revise my own thesis, and it is also where the machines are weakest so far. Tom Zahavy of Google DeepMind argued at ICML this year that "creativity as data compression" fails to account for discoveries made when observations were scarce, and that "logical simplicity is often a retrospective property" [4]: you see that the theory is short after someone has jumped to it.

The engineering record points the same way. Systems built to learn reusable abstractions for mathematical reasoning mostly do not reuse them. An audit of two such systems found that "function reuse is extremely infrequent": the theorem prover reused a learned lemma verbatim once, the other system reused a function 3 times across 3,201 test questions. A follow-up found that the accuracy gains "vanish once computational cost is accounted for" [5,6]. Bruce Schneier and Kasra Rafi summed up the public record as it stood in late August 2026: "What we have not yet seen is an AI developing a substantial new conceptual framework" [7].

That was before November, when Levent Alpöge announced a Lean proof of the Riemann Hypothesis that two independent proof checkers accept and no human has understood [8]. A proof of that size without readable concepts fits Schneier's sentence rather well. There is one signal in the other direction, and it is too fresh to bear much weight. On 7 December Alpöge announced a further batch of results, so far as Lean statements with the proofs left out, which makes them claims. Describing how they came about he wrote that "the key thing searched for and eventually found was the right definition, at which point everything was ready" [9]. If that holds up, the decisive step in a machine-driven result was a definition.

## Several levels at once

Zahavy restricts his argument to the natural sciences and allows that mathematics may have "other goals such as generality or minimality" [4]. I think that is right, and it is the part of the compression story I would keep. Number theory, as far as I can see into it, is hard partly because it has several views of what ought to be one thing: the integers, polynomials over finite fields, geometry. The hope that something general and minimal sits behind all three, and that finding it yields the right definitions, is the bet behind the Langlands program, one of the large research efforts in number theory.

My revised version of condensing is therefore less tidy than the one I started with. Condensing should keep several levels side by side, the matrix next to the system of equations, with the most general level as one of them. Programmers know the arrangement. Nobody deletes the high-level language because the machine code underneath can express everything, and nobody deletes the machine code either. Each level has its own learning curve and its own typical questions, and a working mathematician moves between them many times an hour.

Keeping several levels has a price. Every one of them has to be learned and kept in repair, and people forget. For a machine that forgets nothing, is there any reason to keep the levels that only we need?

*Sources:*<br>
[1] *REFACTOR: Learning to Extract Theorems from Proofs*, J. P. Zhou, Y. Wu, Q. Li, R. Grosse (2024). [arxiv.org](https://arxiv.org/abs/2402.17032)<br>
[2] *Driven by Compression Progress*, J. Schmidhuber (2009). [arxiv.org](https://arxiv.org/abs/0812.4360)<br>
[3] *David Deutsch: Knowledge Creation and the Human Race*, interview with N. Ravikant (2023). [nav.al](https://nav.al/david-deutsch-2)<br>
[4] *Position: LLMs can't jump*, T. Zahavy (2026). [proceedings.mlr.press](https://proceedings.mlr.press/v306/zahavy26a.html)<br>
[5] *Library Learning Doesn't: The Curious Case of the Single-Use "Library"*, I. Berlot-Attwell, F. Rudzicz, X. Si (2024). [arxiv.org](https://arxiv.org/abs/2410.20274)<br>
[6] *LLM Library Learning Fails: A LEGO-Prover Case Study*, I. Berlot-Attwell, F. Rudzicz, X. Si (2025). [arxiv.org](https://arxiv.org/abs/2504.03048)<br>
[7] *No, AI Doesn't Mean the End of Mathematics, at Least Not Yet*, B. Schneier, K. Rafi (2026). [schneier.com](https://www.schneier.com/essays/archives/2026/08/no-ai-doesnt-mean-the-end-of-mathematics-at-least-not-yet.html)<br>
[8] *Verification files for the Lean proof of the Riemann Hypothesis*, A. Sutherland (2026). [math.mit.edu](https://math.mit.edu/~drew/grh/)<br>
[9] Post of 7 December, L. Alpöge (2026). [x.com](https://x.com/__alpoge__/status/2130080183470411888)

