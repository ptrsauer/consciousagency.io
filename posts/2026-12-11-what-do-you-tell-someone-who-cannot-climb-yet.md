---
title: What Do You Tell Someone Who Cannot Climb Yet?
date: 2026-12-11
slug: what-do-you-tell-someone-who-cannot-climb-yet
description: Some structure is too steep to learn in the time you have. A good translation is a ladder with a stated frame, and it is hard to tell from a comfortable story.
series: The Unfolded Universe
order: 7
builds_on: 3, 6
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

I can follow a blog post by Terence Tao. Most of his papers I cannot follow; the structure is there, I just can't climb to it in the time I have. From where I sit those papers are hard to tell from noise, and I know the limit is mine.

Jürgen Schmidhuber's theory of curiosity has a place for this. Interesting, in his account, is whatever lets an observer shorten its description of the world while it watches [1]. Boring comes in three kinds: the already known, the random, and patterns whose structure seems too hard to understand [2]. The third kind is about to become common. A machine-checked proof of the Riemann Hypothesis has existed since November 2026, 17,374,215 lines of Lean that no human has understood [3]. It may compress beautifully for the system that found it.

## A ladder

I used to think of the remedy as simplifying. I now picture a ladder: take one step that is too high and cut it into several that can be climbed. The best evidence that such ladders can be built comes from chess. A group at DeepMind extracted concepts from AlphaZero that do not occur in human games and taught them to 4 grandmasters without a shared vocabulary: "We bypass the need for this language by creating puzzles for each concept." Afterward the grandmasters solved more of the concept puzzles, by 6 to 42 percentage points [4]. It is 4 people and one game, and in one case the authors judged that the concept had not been learned. It is still a measured case of humans climbing a curve that a machine found first.

Sometimes the ladder cannot be finished in the time available, and then the question in the title becomes practical. The model I keep returning to is how adults talk to children about the sky. For a small child the sun rises and sets. That is a statement at the child's level, and it is less wrong than it sounds. Einstein and Infeld wrote that in general relativity "the sun is at rest and the earth moves" and "the sun moves and the earth is at rest" would "simply mean two different conventions concerning two different" coordinate systems, either of which "could be used with equal justification" [5]. As a description of motion, seen from the ground, the sun does rise. A good translation is a model of that kind: valid in a stated frame, with a known way up to the next one.

## The comfortable story

The difficulty is telling a good translation from a comfortable story, because the translator is an actor with knowledge of its own. The alignment literature has had names for the two cases since 2021. A "direct translator" reports what the system knows. A "human simulator" reports what a human would believe given the same observations, and from the outside it looks like a correct translator [6]. Grant Sanderson drew the consequence for mathematics in September 2026: "There will never be Lean for motivated explanations." [7] A proof can be checked by a kernel. Whether an explanation leads upward or only feels good cannot.

I also had the roles wrong. In my first version of this picture we were the adults, the ones who understand and explain. As the systems get stronger I expect us to share the world with entities whose learning curves stay climbable long after ours have gone vertical. "Never too steep" would be saying too much: every observer with finite computing power has a horizon somewhere, and the shortest description of a thing is not even computable [8]. (Between two observers the theory allows a fixed overhead, the length of a translator from one description language into the other, "essentially a compiler or interpreter constant" [9]. The theorem says that the constant exists. Hutter expects it to be small for natural choices of machine; the theorem itself promises nothing of the kind.) But their horizon can lie far beyond ours. Then we are the children, and what we get from them are sunrise models.

## Perception first

There is a second channel besides ladders, and I noticed it through a book about art. Marcus du Sautoy's Blueprints traces mathematical structure through, in its publisher's words, "the designs of Le Corbusier and Leonardo; the music of Glass, Bach, and Debussy" [10]. The suggestion put to me in conversation was that art translates mathematics straight into perception, past the bottleneck of working memory. You hear the structure in a fugue without being able to state it.

I think it runs the other way, at least as often. We perceive far more than we can grasp in concepts, and mathematics is what later makes a perception describable. People say that something "doesn't feel right" well before they can say what is wrong, and they say it about proofs too. Henri Poincaré built his account of mathematical invention on this. The useful combinations, he wrote, are "precisely the most beautiful", and "this special esthetic sensibility" acts as "the delicate sieve" that lets them through to consciousness [11].

If that is right, the feeling for what is interesting is a human instrument that works below the level of concepts, and a translation can address it directly. It would also be the first thing a human simulator learns to play on.

A ladder and a comfortable story feel the same from below. Standing on the third rung, how would I find out which of the two I was given?

*Sources:*<br>
[1] *Driven by Compression Progress*, J. Schmidhuber (2009). [arxiv.org](https://arxiv.org/abs/0812.4360)<br>
[2] *Formal Theory of Creativity & Fun & Intrinsic Motivation (1990-2010)*, J. Schmidhuber. [people.idsia.ch](https://people.idsia.ch/~juergen/creativity.html)<br>
[3] *Verification files for the Lean proof of the Riemann Hypothesis*, A. Sutherland (2026). [math.mit.edu](https://math.mit.edu/~drew/grh/)<br>
[4] *Bridging the Human-AI Knowledge Gap: Concept Discovery and Transfer in AlphaZero*, L. Schut et al. (2023). [arxiv.org](https://arxiv.org/abs/2310.16410)<br>
[5] *The Evolution of Physics*, A. Einstein, L. Infeld (1938). [archive.org](https://archive.org/stream/evolutionofphysi033254mbp/evolutionofphysi033254mbp_djvu.txt)<br>
[6] *Eliciting Latent Knowledge*, P. Christiano, A. Cotra, M. Xu (2021). [docs.google.com](https://docs.google.com/document/d/1WwsnJQstPq91_Yh-Ch2XRL8H_EpsnjrC1dwZXR37PC8/mobilebasic)<br>
[7] *If math is more than proof, we need to better celebrate the rest of it*, G. Sanderson (2026). [terrytao.wordpress.com](https://terrytao.wordpress.com/2026/09/18/if-math-is-more-than-proof-we-need-to-better-celebrate-the-rest-of-it/)<br>
[8] *How incomputable is Kolmogorov complexity?*, P. Vitányi (2020). [arxiv.org](https://arxiv.org/abs/2002.07674)<br>
[9] *Algorithmic complexity*, M. Hutter, Scholarpedia (2008). [scholarpedia.org](http://www.scholarpedia.org/article/Algorithmic_complexity)<br>
[10] *Blueprints: How Mathematics Shapes Creativity*, M. du Sautoy (2025), publisher's description. [hachettebookgroup.com](https://www.hachettebookgroup.com/titles/marcus-du-sautoy/blueprints/9781541605695/)<br>
[11] *Science and Method*, in *The Foundations of Science*, H. Poincaré, trans. G. B. Halsted (1913). [gutenberg.org](https://www.gutenberg.org/cache/epub/39713/pg39713.txt)

