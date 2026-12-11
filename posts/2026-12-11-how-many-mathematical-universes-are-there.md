---
title: How Many Mathematical Universes Are There?
date: 2026-12-11
slug: how-many-mathematical-universes-are-there
description: Everything a proof checker accepts rests on a chosen set of axioms. Choose differently and you unfold a different universe. There are maps between them, and no view from above.
series: The Unfolded Universe
order: 9
builds_on: 2
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

The Lean proof of the Riemann Hypothesis that was announced in November 2026 rests, at the very bottom, on three axioms with unglamorous names: propext, Classical.choice and Quot.sound (roughly: propositions that imply each other are equal, a choice principle, and a rule for forming quotients) [1]. Everything in its 17,374,215 lines follows from those and the rules of Lean's type theory. When I picture machines unfolding mathematics into a universe of checked statements, this is the universe I picture.

It took me a while to see that it is one universe among others, and that the others are just as real.

## Forks

The standard example is the continuum hypothesis, the claim that there is no size of infinity strictly between the whole numbers and the real numbers. Gödel showed that the usual axioms of set theory, ZFC, cannot refute it. Cohen showed in 1963 that they cannot prove it either. "These results together showed that CH is independent of ZFC" [2], always on the assumption that ZFC is consistent in the first place. So there is a fork. Add the hypothesis as an axiom and you get one mathematics. Add its negation and you get another. Both are as consistent as what you started with.

Forks do not run out. Gödel's incompleteness theorem says that any consistent system of this kind that you can write down leaves some statement undecided [3], so behind every fork there is another. A tree that keeps branching in two forever has as many complete paths as there are real numbers. Far more paths, that is, than could ever be written down, since descriptions are finite strings and can be counted.

Joel David Hamkins has argued that set theorists should take this at face value. His multiverse view "is the view that there are many distinct concepts of set, each instantiated in a corresponding set-theoretic universe". The opposite position, the universe view, "asserts that there is an absolute background set concept" [4]. On the multiverse view the continuum hypothesis is settled in the only way it can be: we know in which universes it holds and how to get from one to the other.

## Maps

That last part answers a question I asked in the conversation [this series](/series/the-unfolded-universe/) grew out of. If different foundations unfold different universes, are there maps between them?

There are, and building them is an established craft. Cohen's method, forcing, constructs a neighbouring universe from a given one. A translation due to Gödel and Gentzen assigns to every classical statement A a statement g(A) such that g(A) "is provable intuitionistically if and only if A is provable classically" [5]. Nothing classical is lost on the constructive side; it is stated differently. Voevodsky's model shows that a type theory with one univalent universe "is at least as consistent as ZFC with two inaccessible cardinals" [6]. Mario Carneiro's thesis does the same for Lean's type theory: "Lean is consistent if ZFC + {there are n inaccessible cardinals | n ∈ ω} is" [7]. And the fork itself has been walked inside a proof checker. Jesse Han and Floris van Doorn formalized the independence of the continuum hypothesis in Lean 3, with "forcing arguments for both directions" [8].

What none of these maps gives is a view from above. Each says: if that universe holds together, so does this one. By Gödel's second theorem no such system can prove its own consistency [3], so the certainty on offer is relative all the way down.

## Empirical mathematics

Gregory Chaitin drew a conclusion from this that I find more useful than comforting. He defines a number, Ω, whose digits are as patternless as coin flips, and proves that a formal system of a given complexity "can never determine more than" that many bits of it, plus a constant [9]. Beyond that point the truths about Ω are true for no reason the system can reach. His verdict: adding new axioms "seems to be the only way out, the only way to go forward!", and experimental mathematics "fits nicely into a quasi-empirical view of mathematics" [10].

Empirical mathematics is a strong phrase, and I think it names what the condensing step in my picture really is. A machine can unfold consequences. Choosing which branch of the tree to unfold, and noticing that a new axiom makes a whole region short and orderly, is closer to what a physicist does with a new theory. You adopt it because of what it explains. And results found in one universe can sometimes be carried back along a map into the one you started in.

Physics fits into this picture. Each physical theory picks out a region: the statements that hold in its models. Even a finished physics would occupy one region and leave infinitely many others, each of them infinite. I find that more encouraging than Borges's library, where everything is already there.

Lean unfolds one branch of that tree, with the axioms its authors chose. A machine has no particular loyalty to them. If it found another branch more fruitful, on what grounds would we call it back?

*Sources:*<br>
[1] *Verification files for the Lean proof of the Riemann Hypothesis*, A. Sutherland (2026). [math.mit.edu](https://math.mit.edu/~drew/grh/)<br>
[2] *Independence and Large Cardinals*, P. Koellner, Stanford Encyclopedia of Philosophy. [plato.stanford.edu](https://plato.stanford.edu/entries/independence-large-cardinals/)<br>
[3] *Gödel's Incompleteness Theorems*, P. Raatikainen, Stanford Encyclopedia of Philosophy. [plato.stanford.edu](https://plato.stanford.edu/entries/goedel-incompleteness/)<br>
[4] *The set-theoretic multiverse*, J. D. Hamkins (2012). [arxiv.org](https://arxiv.org/abs/1108.4223)<br>
[5] *Intuitionistic Logic*, J. Moschovakis, Stanford Encyclopedia of Philosophy. [plato.stanford.edu](https://plato.stanford.edu/entries/logic-intuitionistic/)<br>
[6] *The Simplicial Model of Univalent Foundations (after Voevodsky)*, K. Kapulkin, P. L. Lumsdaine (2021). [arxiv.org](https://arxiv.org/abs/1211.2851)<br>
[7] *The Type Theory of Lean*, M. Carneiro (2019). [github.com](https://github.com/digama0/lean-type-theory)<br>
[8] *A Formal Proof of the Independence of the Continuum Hypothesis*, J. M. Han, F. van Doorn (2020). [arxiv.org](https://arxiv.org/abs/2102.02901)<br>
[9] *Meta Math! The Quest for Omega*, G. Chaitin (2004). [arxiv.org](https://arxiv.org/abs/math/0404335)<br>
[10] *From Philosophy to Program Size*, G. Chaitin (2003). [arxiv.org](https://arxiv.org/abs/math/0303352)

