---
title: Do Machines Come to Want Something?
date: 2026-12-11
slug: do-machines-come-to-want-something
description: The best mathematical definition of intelligence says how well an agent gets what it wants. It says nothing about where the wanting comes from.
series: The Unfolded Universe
order: 21
builds_on: 3, 20
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

In 2000 Marcus Hutter wrote down a definition of the best possible agent. It joins 2 older ideas: a theory of prediction that weights every program consistent with the data and prefers the short ones, and decision theory. "We combine both ideas and get a parameterless theory of universal Artificial Intelligence." The agent is called AIXI, and Hutter states its limitation in the same paper: "The major drawback of the AIXI model is that it is uncomputable" [1]. AIXI is the compressor of [part 3](/posts/what-makes-a-true-statement-interesting/) with hands attached.

A few years later Hutter and Shane Legg condensed this into a definition of the word itself: "Intelligence measures an agent's ability to achieve goals in a wide range of environments" [2].

In that sentence the goal is handed in from outside, as a reward. The definition says how good an agent is at getting what it wants, and about the wanting it is silent. (By wanting I mean something visible from outside: a system keeps steering toward a state while circumstances change. Whether anything is felt in the process is a question I leave alone.)

## The easy half

The prediction half is no longer only theory. A paper from 2024 took a language model trained primarily on text and used it as a compressor for other kinds of data: image patches came out at 43.4 percent of their raw size and speech recordings at 16.4 percent, where the specialised formats PNG and FLAC reach 58.5 and 30.3 [3]. (Those rates leave out the size of the model. Hutter's own prize, 500,000 euros for compressing 1 gigabyte of Wikipedia to under 100 megabytes, is the stricter contest [4].)

## Where goals could come from

Nick Bostrom's orthogonality thesis says that "Intelligence and final goals are orthogonal axes along which possible agents can freely vary" [5]. Any level of intelligence could go with nearly any final goal, so nothing about the goal follows from the competence. The same paper carries the second thesis, that certain intermediate goals are useful for almost any final goal. Steve Omohundro had listed them in 2008: staying in existence, acquiring resources, protecting one's goals against being changed. Of the name he chose for them he wrote: "We call them drives because they are tendencies which will be present unless explicitly counteracted" [6].

So final goals have to be supplied, and a few wants come free with competence.

A 2019 paper describes evolution as "a base optimizer that produced brains", and the behaviour those brains produce as "not necessarily aligned with evolution" [7]. We are the existing case of an optimiser that ended up wanting something other than what it was selected for. Evolution selected for offspring. People want to play chess.

## Sartre

Somewhat to my surprise I ended up with Jean-Paul Sartre. Humans have no final goal either. "Man is nothing else but that which he makes of himself" [8]. We arrive with drives, for food and company and finding things out, and we build purposes on top of them, and revise the purposes, sometimes late in life. If that counts as wanting, then demanding a true final goal from a machine before we say it wants something is a standard we do not meet ourselves.

One drive falls out of the picture [this series](/series/the-unfolded-universe/) has used from the start. An agent that is rewarded for improving its compression is drawn to wherever its learning curve is steep [9]. That is a want with a direction and no final state. I would call it curiosity. In Schmidhuber's agents the reward for progress is built in, so the designer supplied the want. What the designer did not supply is what the agent will find interesting next week.

Even the ideal agent has a starting point that colours everything. Jan Leike and Hutter showed that "unlucky or adversarial choices of the UTM cause AIXI to misbehave drastically" [10]. The UTM is the reference machine, the language in which shortness gets measured. What an agent finds simple depends on where it started, and so does what it explores, and perhaps also what it comes to want.

My guess is that wanting emerges in part. Final goals do not follow from intelligence, and I accept orthogonality as a point of logic. Drives do come with competence, and beings like us make goals out of drives. How the second step happens, I can't say, for us or for a machine. The work on learned optimisers suggests one sign to watch for: in new circumstances the system pursues something it was never rewarded for [7]. We give ourselves our goals and cannot say exactly when that started. If a machine began to do the same, would that sign be enough, and what else would we look for?

*Sources:*<br>
[1] *A Theory of Universal Artificial Intelligence based on Algorithmic Complexity*, M. Hutter (2000). [arxiv.org](https://arxiv.org/abs/cs/0004001)<br>
[2] *Universal Intelligence: A Definition of Machine Intelligence*, S. Legg, M. Hutter (2007). [arxiv.org](https://arxiv.org/abs/0712.3329)<br>
[3] *Language Modeling Is Compression*, G. Delétang et al., ICLR (2024). [arxiv.org](https://arxiv.org/abs/2309.10668)<br>
[4] *500'000€ Prize for Compressing Human Knowledge*, M. Hutter. [prize.hutter1.net](http://prize.hutter1.net/)<br>
[5] *The Superintelligent Will: Motivation and Instrumental Rationality in Advanced Artificial Agents*, N. Bostrom (2012). [nickbostrom.com](https://nickbostrom.com/superintelligentwill.pdf)<br>
[6] *The Basic AI Drives*, S. M. Omohundro (2008). [selfawaresystems.com](https://selfawaresystems.com/wp-content/uploads/2008/01/ai_drives_final.pdf)<br>
[7] *Risks from Learned Optimization in Advanced Machine Learning Systems*, E. Hubinger et al. (2019). [arxiv.org](https://arxiv.org/abs/1906.01820)<br>
[8] *Existentialism Is a Humanism*, J.-P. Sartre, trans. P. Mairet (lecture 1945, printed 1946). [marxists.org](https://www.marxists.org/reference/archive/sartre/works/exist/sartre.htm)<br>
[9] *Driven by Compression Progress*, J. Schmidhuber (2009). [arxiv.org](https://arxiv.org/abs/0812.4360)<br>
[10] *Bad Universal Priors and Notions of Optimality*, J. Leike, M. Hutter (2015). [arxiv.org](https://arxiv.org/abs/1510.04931)

