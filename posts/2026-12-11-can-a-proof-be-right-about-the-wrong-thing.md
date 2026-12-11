---
title: Can a Proof Be Right About the Wrong Thing?
date: 2026-12-11
slug: can-a-proof-be-right-about-the-wrong-thing
description: A kernel checks the proof. Nothing checks that the statement says what anyone meant, and soon there will be statements nobody meant at all.
series: The Unfolded Universe
order: 17
builds_on: 1, 8, 16
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

Imre Lakatos built a whole book around one formula. A teacher and a class discuss Euler's claim that "for all polyhedra V-E+F = 2": vertices minus edges plus faces. For a cube that is 8 − 12 + 6. Then the pupils bring counterexamples. A cube with a cube-shaped hollow inside gives 4. A picture frame gives 0 [1].

The class has several ways out. One is what Lakatos calls "the method of monster-barring": the hollow cube is declared to be no polyhedron. Another is more honest, and the teacher describes it: "my method of lemma-incorporation upholds the proof but reduces the domain of the main conjecture to the very domain of the guilty lemma" [1]. You find the step of the proof that the counterexample breaks and write it into the theorem as a condition. Later in the book the word polyhedron no longer means what it meant on the first page. The naive concept has been replaced "by proof-generated concepts" [1].

## The argument comes first

In a proof assistant this dialogue cannot take place after the proof. Nothing can be proved about a polyhedron before the word has a definition that the kernel accepts. The hard part moves to the front, into the formalization.

Kevin Buzzard, who is funded to formalize a proof of Fermat's Last Theorem in Lean, puts it as the first thing to ask about any claim that a proof has been machine-checked: "Question 1. Does the Lean statement match the informal statement?" His example is Fermat itself. Typed naively over Lean's natural numbers, the claim that aⁿ + bⁿ = cⁿ has no solutions for n ≥ 3 is "a trivially false statement because in Lean ℕ contains 0" [2]: 0ⁿ + 1ⁿ = 1ⁿ. The version in Mathlib therefore demands that a, b and c are all different from 0 [3]. Division is another case. In Lean, 1/0 is 0, and Buzzard's comment on that is dry: "It just means that Lean's / symbol doesn't mean mathematical division" [4].

Each of these is a small monster that the authors of the definitions barred or incorporated in advance. It does not always go well. miniF2F is a widely used benchmark of competition problems stated in Lean, and a review in 2025 found "discrepancies between the formal and informal statements for more than half of the problems in miniF2F" [5]. There are tools for everything else. The Lean project provides one whose description begins "Comparator is a trustworthy judge for Lean proofs" [6]; it confirms that a submitted proof proves exactly the given statement and uses only permitted axioms. The statement is the one input it does not judge.

## Statements nobody meant

For the Riemann Hypothesis history settled the matter. People had written the statement into Mathlib years earlier, for other reasons ([part 1](/posts/what-do-you-own-when-you-cannot-read-the-proof/)). Machine-made concepts are another matter. A machine that condenses forms its own concepts ([part 8](/posts/who-names-what-the-machines-find/)) and states theorems about them. For those theorems there is no informal statement to compare against. Buzzard's first question has lost its second half.

A machine can also do lemma-incorporation at a speed no classroom reaches. The kernel rejects a proof, the system writes the failing step into the theorem as a hypothesis and tries again, and what comes out is checked and true and holds on a domain that has shrunk to "the very domain of the guilty lemma". No monster was barred and nobody was in the room. If the result then gets a readable name (the fn_34 problem of [part 8](/posts/who-names-what-the-machines-find/)), it can look exactly like the theorem we wanted. I have not seen this happen. I see nothing in a kernel that would prevent it.

## Anchors

A new body of concepts has to prove again what is already known. If a machine's notion of polyhedron yields 2 for the cube and 0 for the picture frame, it has earned some trust, the way a new physical theory has to reproduce the old measurements before anyone believes its new ones.

A theory can also be made to do something that is run or measured (in constructive mathematics the proof is the program, [part 10](/posts/is-constructive-mathematics-the-machines-native-tongue/)), and then the world gets a vote.

Condensation is a check from inside. A concept that shortens many unrelated proofs ([part 4](/posts/is-a-shorter-proof-new-knowledge/)) is unlikely to be the artefact of one guilty lemma.

And there is a plain technical check. Hypotheses that contradict each other make any theorem true, so one asks for an example that satisfies all of them. The incorporated lemmas are not hidden either. They stand in the statement as hypotheses, and they are dangerous only when nobody reads the statement, which is the situation [this series](/series/the-unfolded-universe/) started from.

There is an objection to this that I cannot answer. 3 of these 4 rest on things people stated: the known theorems, the experiments, the sense of which proofs are worth shortening. So far the concepts that carry weight have come from humans. Whether the anchors still hold far away from that region, I don't know.

A proof can be right about the wrong thing as long as there was a right thing it was supposed to be about. When no human wrote the statement and no human meant anything by it, what would make it the wrong one?

*Sources:*<br>
[1] *Proofs and Refutations: The Logic of Mathematical Discovery*, I. Lakatos, ed. J. Worrall, E. Zahar (1976). [archive.org](https://archive.org/download/imre-lakatos-john-worrall-elie-zahar-proofs-and-refutations-the-logic-of-mathematical-discovery/)<br>
[2] *…and the proof is checked in Lean*, K. Buzzard, Xena Project (2026). [xenaproject.wordpress.com](https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/)<br>
[3] *Mathlib.NumberTheory.FLT.Basic*, Mathlib documentation. [leanprover-community.github.io](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/FLT/Basic.html)<br>
[4] *Division by zero in type theory: a FAQ*, K. Buzzard, Xena Project (2020). [xenaproject.wordpress.com](https://xenaproject.wordpress.com/2020/07/05/division-by-zero-in-type-theory-a-faq/)<br>
[5] *miniF2F-Lean Revisited: Reviewing Limitations and Charting a Path Forward*, A. Ospanov, F. Farnia, R. Yousefzadeh (2025). [arxiv.org](https://arxiv.org/abs/2511.03108)<br>
[6] *Comparator*, leanprover. [github.com](https://github.com/leanprover/comparator)

