---
title: Is Constructive Mathematics the Machine's Native Tongue?
date: 2026-12-11
slug: is-constructive-mathematics-the-machines-native-tongue
description: In constructive mathematics a proof that something exists is a program that produces it. That sounds like the natural language for machines. Practice says otherwise, so far.
series: The Unfolded Universe
order: 10
builds_on: 4, 9
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

Proof checkers like Lean rest on a correspondence I know from programming languages: a proposition is a type, and a proof is a program of that type. The Stanford Encyclopedia gives the textbook example: "a constructive proof that there are arbitrarily large primes becomes a program which given any number produces a larger prime together with proofs that it indeed is larger and indeed is prime" [1].

The word that does the work in that sentence is constructive. Since November 2026 there is a machine-checked proof of the Riemann Hypothesis that no human has read [2], and thinking about what such proofs are good for led me to a question I put to my conversation partner rather hopefully. Constructive mathematics gives us a one-to-one map between proofs and everything computable. Correct?

## Half correct

One direction holds. In constructive mathematics, "to prove ∃xP(x) we must construct an object x and prove that P(x) holds" [3]. Stephen Kleene made this precise in 1945 by attaching to sentences of constructive arithmetic the numerical codes of algorithms that could establish their truth [4]. A constructive proof always contains a program.

The other direction fails. Goodstein sequences are defined by a simple rule (write a number in base 2, exponents included, replace every 2 by 3, subtract 1, and go on with the next base), and every one of them eventually reaches 0. A program that follows the rule and counts the steps therefore always halts. But the statement that every sequence reaches 0 "is not provable" in Peano arithmetic, as Laurie Kirby and Jeff Paris showed in 1982 [5]. Here is a computable function that the system cannot certify. A stronger system can, and has blind spots of its own. What you get is a staircase: each formal system captures the functions it can prove total, the next one captures more, and by Gödel's theorem none captures all of them.

## Smaller?

My next question was whether the constructive part of mathematics is simply a smaller room inside the classical one.

Count theorems in a shared language and yes, constructive logic proves fewer, because it does without the law of the excluded middle (the rule that every statement is either true or false). But a translation due to Gödel and Gentzen maps every classical statement A to a statement g(A) that "is provable intuitionistically if and only if A is provable classically". Gödel read this as showing that the intuitionistic theory is the richer one, since it "distinguishes formulas which are classically equivalent" [4]. Constructive mathematics has two kinds of "there exists": one where you can show the object, one where you can only show that its absence is contradictory. Classical mathematics merges them.

And some constructive schools are neighbours of classical mathematics, with theorems that are classically false. In Brouwer's intuitionism "every total function on the continuum is continuous" [6]. So constructive mathematics is better pictured as a neighbouring branch in a tree of mathematical universes than as a smaller room.

## What practice does

If machines work in Lean, I reasoned, then the constructive way should be the natural one for them, and the classical way would survive as a habit of ours.

Practice is the reverse, at least today. The paper that introduced Mathlib, written in 2019 for the previous version of Lean, lists a "focus on classical mathematics" among its distinguishing features [7], and the Riemann certificate uses the axiom Classical.choice [2]. Classical proofs are shorter, and the kernel checks both kinds with the same strictness. Lean does keep the books, though. Expressions that use choice to produce data "do not have computational content", in the words of the Lean textbook, and must be marked noncomputable, while the excluded middle "is still compatible with compilation", provided it is "not used to manufacture data" [8]. The compiler knows exactly which parts of a proof could run.

Where I would still defend my intuition is application. If the goal is a statement about the world of numbers, a classical proof is enough. If the goal is a procedure, the constructive proof hands it to you. Errett Bishop showed in 1967 that this covers serious ground, with "a constructive development of a large part of twentieth-century analysis" [3]. Verified software is the same idea as engineering practice: the CompCert C compiler is written and proved in a proof assistant, and "to obtain an executable compiler, we rely on Coq's extraction facility" [9]. The cost used to be prohibitive. The seL4 operating system kernel has 8,700 lines of C and a proof of 200,000 lines [10], which is 23 lines of proof for each line of code. Machines that write proofs leave the ratio alone and change what a line of proof costs.

So my answer is a guess with a condition. For mathematics as an end in itself, I expect people to stay classical, because that is how we were taught to think and the proofs are shorter. For mathematics that should turn into working things, I expect the machines to drift constructive, because there the proof and the product are one object. The classical statement would then be the version at our level: a summary in which two kinds of existence have been folded into one.

If the machines drift constructive and we stay classical, both sides would be proving the same theorems with different meanings of "there exists". How would we find out that their "there exists" and ours had stopped meaning the same thing?

*Sources:*<br>
[1] *Intuitionistic Type Theory*, Stanford Encyclopedia of Philosophy. [plato.stanford.edu](https://plato.stanford.edu/entries/type-theory-intuitionistic/)<br>
[2] *Verification files for the Lean proof of the Riemann Hypothesis*, A. Sutherland (2026). [math.mit.edu](https://math.mit.edu/~drew/grh/)<br>
[3] *Constructive Mathematics*, D. Bridges, E. Palmgren, H. Ishihara, Stanford Encyclopedia of Philosophy. [plato.stanford.edu](https://plato.stanford.edu/entries/mathematics-constructive/)<br>
[4] *Intuitionistic Logic*, J. Moschovakis, Stanford Encyclopedia of Philosophy. [plato.stanford.edu](https://plato.stanford.edu/entries/logic-intuitionistic/)<br>
[5] *Accessible independence results for Peano arithmetic*, L. Kirby, J. Paris (1982). [cs.tau.ac.il](https://www.cs.tau.ac.il/~nachumd/term/Kirbyparis.pdf)<br>
[6] *Intuitionism in the Philosophy of Mathematics*, R. Iemhoff, Stanford Encyclopedia of Philosophy. [plato.stanford.edu](https://plato.stanford.edu/entries/intuitionism/)<br>
[7] *The Lean Mathematical Library*, The mathlib Community (2020). [arxiv.org](https://arxiv.org/abs/1910.09336)<br>
[8] *Theorem Proving in Lean 4*, chapter Axioms and Computation, J. Avigad, L. de Moura, S. Kong, S. Ullrich. [lean-lang.org](https://lean-lang.org/theorem_proving_in_lean4/axioms_and_computation.html)<br>
[9] *Formal verification of a realistic compiler*, X. Leroy (2009). [xavierleroy.org](https://xavierleroy.org/publi/compcert-CACM.pdf)<br>
[10] *seL4: Formal Verification of an OS Kernel*, G. Klein et al. (2009). [sigops.org](https://www.sigops.org/s/conferences/sosp/2009/papers/klein-sosp09.pdf)

