---
title: What Sets the Clock of a Learning Loop?
date: 2026-12-11
slug: what-sets-the-clock-of-a-learning-loop
description: Machines got ahead in mathematics first because a measurement there is a run of a proof checker. Everywhere else the loop turns at the speed of the instrument.
series: The Unfolded Universe
order: 11
builds_on: 3
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

In mathematics the machines are now ahead of us in one specific sense: since November 2026 a proof of the Riemann Hypothesis exists as 17,374,215 lines of Lean, accepted by two independent proof checkers and understood by no human [1]. I wanted to know why mathematics went first, and I think the answer is a clock.

Every empirical science runs the same loop. Measure, check whether the model explains the measurement, improve the model, measure again. Jürgen Schmidhuber built learning agents around this loop in 1990 and 1991, and the design decision he reports from that time still reads as the instructive part: "one should not focus on the errors of the predictor, but on its improvements" [2]. An agent rewarded for prediction error ends up staring at noise. An agent rewarded for improvement goes where its learning curve is steep.

## The slow part

The slow part of this loop is the measurement. In mathematics a measurement is a run of the kernel: you propose a proof and a small program says yes or no, as often as you like. In chemistry and biology a measurement is an experiment, and the loop turns at the speed of the lab. Where observations are scarce there is no error signal at all, which is the core of Tom Zahavy's objection to treating discovery as compression [3]. A loop is as good as its checker. Where the check is cheap and hard, as with a kernel, the loop can turn as fast as the hardware allows. Where the check is soft, a faster loop produces more text and no more knowledge.

Biology has an example of what changing the clock does. The US National Human Genome Research Institute tracks what it costs its centers to sequence a human-sized genome: 95,263,072 dollars in September 2001, 525 dollars in 2022 [4]. That is a factor of about 181,000 by my division. The institute's own commentary points to "the sudden and profound out-pacing of Moore's Law beginning in January 2008", the month its data switch to second-generation sequencing platforms. No one had a better idea about genomes that month. The instrument changed.

## The second loop

So the loop to watch is the one pointed at the instruments. Better models build better instruments, which feed better models; lenses and microscopes did this, chips and chip design tools still do. I would go a step further than I did when I first said this. Observation is the precondition for a better model of the world, so the loop that improves our ability to observe has to run alongside the first one, or the first one starves.

The attempts to close that loop with robots show how hard the measuring end is. In 2023 a paper in Nature reported an autonomous laboratory that planned, ran and evaluated syntheses of inorganic materials by itself. The paper, as corrected in January 2026, says that it made "36 of 57 target materials" in 17 days; the original said 41 of 58. The correction also withdrew what the headline had implied: the materials were "new to the prediction platform, not necessarily new to science" [5]. An outside group that went through the products one by one had concluded "that no new materials have been discovered in that work" [6]. The dispute was about the measurement, about reading a crystal structure off a diffraction pattern. The robot arms were fine.

## Verified, for the model

My own favourite target for this loop is the cell. Whole-cell models exist. One from 2012 simulated the life cycle of a bacterium with 525 genes and "includes all of its molecular components and their interactions" [7]; a 2022 model does it for a minimal cell of 493 genes [8]. I can imagine mathematics moving toward the applied side until we have a formally verified model of a human cell, and at some point of my own.

The qualifier is the whole difficulty. A proof about a model holds for the model. Whether the cell behaves like the model is a question no kernel can answer, and the same is true for a verified chip, a verified climate model or a verified anything. Two gaps stay open in every such project: does the formal statement say what I meant, and does the model match the world?

I am fairly optimistic about the second gap, for the reason this essay started with. Closing gaps between model and world is exactly what the loop does. Each surprise is a measurement the model failed to predict, and it goes back in. The limit is that the loop only closes gaps that announce themselves. An effect nobody has observed produces no error signal, so somebody has to go looking: with red teams, with experiments designed to break the model, with instruments that see what the last generation could not. And whoever is attacking a system runs the same loop from the other side.

The loop corrects what it can see. For everything else somebody has to decide where to point the next instrument, and that decision comes before there is any error signal. What tells us where to look while nothing has gone wrong yet?

*Sources:*<br>
[1] *Verification files for the Lean proof of the Riemann Hypothesis*, A. Sutherland (2026). [math.mit.edu](https://math.mit.edu/~drew/grh/)<br>
[2] *Driven by Compression Progress*, J. Schmidhuber (2009). [arxiv.org](https://arxiv.org/abs/0812.4360)<br>
[3] *Position: LLMs can't jump*, T. Zahavy (2026). [proceedings.mlr.press](https://proceedings.mlr.press/v306/zahavy26a.html)<br>
[4] *DNA Sequencing Costs: Data*, National Human Genome Research Institute. [genome.gov](https://www.genome.gov/about-genomics/fact-sheets/DNA-Sequencing-Costs-Data)<br>
[5] *An autonomous laboratory for the accelerated synthesis of inorganic materials*, N. J. Szymanski et al. (2023, corrected 2026). [nature.com](https://www.nature.com/articles/s41586-023-06734-w)<br>
[6] *Challenges in High-Throughput Inorganic Materials Prediction and Autonomous Synthesis*, J. Leeman et al. (2024). [doi.org](https://doi.org/10.1103/PRXEnergy.3.011002)<br>
[7] *A Whole-Cell Computational Model Predicts Phenotype from Genotype*, J. R. Karr et al. (2012). [doi.org](https://doi.org/10.1016/j.cell.2012.05.044)<br>
[8] *Fundamental behaviors emerge from simulations of a living minimal cell*, Z. R. Thornburg et al. (2022). [doi.org](https://doi.org/10.1016/j.cell.2021.12.025)

