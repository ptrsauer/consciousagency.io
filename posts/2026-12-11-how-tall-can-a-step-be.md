---
title: How Tall Can a Step Be?
date: 2026-12-11
slug: how-tall-can-a-step-be
description: Working memory holds a handful of chunks. If every new concept has to be built from that handful, the handful sets the pace of understanding, for us and maybe for machines.
series: The Unfolded Universe
order: 6
builds_on: 
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

George Miller's paper from 1956 has its result in the title: "The magical number seven, plus or minus two" [1]. Nelson Cowan's reconsideration from 2001 puts the number lower, and again in the title: "The magical number 4 in short-term memory" [2]. Either way, a person can hold a handful of things in mind at once.

In December I spent two afternoons talking through what mathematics becomes when machines prove more than anyone can read. Somewhere in the second afternoon the handful turned from a psychology fact into the thing that explained most of what we had been circling. If I can hold about 7 building blocks, probably fewer, then every new concept I form can be put together from at most that many smaller ones. The handful is the maximum height of a step.

## Chunks

What counts as one thing is not fixed. In 1973 William Chase and Herbert Simon showed chess positions for 5 seconds to a master, a strong club player and a beginner. For positions from real games, recall followed playing strength. For pieces placed at random it did not: "there was no relation at all between memory of the position and playing strength" [3]. (It was 3 people.) The master has the same number of slots and bigger chunks, and a chunk is a concept that has been practised until it costs one slot.

That gives a simple model. Suppose an idea ultimately rests on 1,000,000 basic parts, and every concept on the way bundles k smaller ones. Then the number of levels between the parts and the idea is the logarithm of 1,000,000 to base k.

<figure id="fig-levels" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 226" role="img" aria-label="Bar chart: number of levels needed to build one idea out of 1,000,000 basic parts. With 4 chunks per level 10.0 levels, with 7 chunks 7.1 levels, with 100 chunks 3.0 levels." style="max-width: 620px; width: 100%; height: auto;">
<g font-family="var(--sans, sans-serif)" fill="var(--fg, #111)">
  <text x="320" y="20" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)" letter-spacing="2">LEVELS FROM 1,000,000 PARTS TO ONE IDEA</text>
  <text x="236" y="63" text-anchor="end" font-size="13">4 chunks at a time (Cowan)</text>
  <rect x="251.0" y="48" width="32.0" height="20" fill="var(--accent, #059669)"/>
  <rect x="285.0" y="48" width="32.0" height="20" fill="var(--accent, #059669)"/>
  <rect x="319.0" y="48" width="32.0" height="20" fill="var(--accent, #059669)"/>
  <rect x="353.0" y="48" width="32.0" height="20" fill="var(--accent, #059669)"/>
  <rect x="387.0" y="48" width="32.0" height="20" fill="var(--accent, #059669)"/>
  <rect x="421.0" y="48" width="32.0" height="20" fill="var(--accent, #059669)"/>
  <rect x="455.0" y="48" width="32.0" height="20" fill="var(--accent, #059669)"/>
  <rect x="489.0" y="48" width="32.0" height="20" fill="var(--accent, #059669)"/>
  <rect x="523.0" y="48" width="32.0" height="20" fill="var(--accent, #059669)"/>
  <rect x="557.0" y="48" width="31.8" height="20" fill="var(--fg-soft, #4a4a44)"/>
  <text x="599" y="63" font-size="13" fill="var(--fg-soft, #4a4a44)">10.0</text>
  <text x="236" y="109" text-anchor="end" font-size="13">7 chunks at a time (Miller)</text>
  <rect x="251.0" y="94" width="32.0" height="20" fill="var(--fg-soft, #4a4a44)"/>
  <rect x="285.0" y="94" width="32.0" height="20" fill="var(--fg-soft, #4a4a44)"/>
  <rect x="319.0" y="94" width="32.0" height="20" fill="var(--fg-soft, #4a4a44)"/>
  <rect x="353.0" y="94" width="32.0" height="20" fill="var(--fg-soft, #4a4a44)"/>
  <rect x="387.0" y="94" width="32.0" height="20" fill="var(--fg-soft, #4a4a44)"/>
  <rect x="421.0" y="94" width="32.0" height="20" fill="var(--fg-soft, #4a4a44)"/>
  <rect x="455.0" y="94" width="32.0" height="20" fill="var(--fg-soft, #4a4a44)"/>
  <rect x="489.0" y="94" width="2.4" height="20" fill="var(--fg-soft, #4a4a44)"/>
  <text x="501" y="109" font-size="13" fill="var(--fg-soft, #4a4a44)">7.1</text>
  <text x="236" y="155" text-anchor="end" font-size="13">100 at a time (thought experiment)</text>
  <rect x="251.0" y="140" width="32.0" height="20" fill="var(--fg-soft, #4a4a44)"/>
  <rect x="285.0" y="140" width="32.0" height="20" fill="var(--fg-soft, #4a4a44)"/>
  <rect x="319.0" y="140" width="32.0" height="20" fill="var(--fg-soft, #4a4a44)"/>
  <text x="362" y="155" font-size="13" fill="var(--fg-soft, #4a4a44)">3.0</text>
  <line x1="250" y1="180" x2="590" y2="180" stroke="var(--rule, #ddddd2)"/>
  <text x="250" y="196" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">0</text>
  <text x="318" y="196" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">2</text>
  <text x="386" y="196" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">4</text>
  <text x="454" y="196" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">6</text>
  <text x="522" y="196" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">8</text>
  <text x="590" y="196" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">10</text>
  <text x="420" y="214" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">levels = log of 1,000,000 to the base of the chunk size</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Computed as the logarithm of 1,000,000 to base k. Going from 4 to 7 chunks saves 3 of 10 levels. The chunk sizes are from the memory literature, the tree is my simplification.</figcaption>
</figure>

With 4 chunks it takes 10 levels, with 7 about 7. The model is crude, but it says two things I believe. Capacity helps logarithmically, so doubling it does not double anything. And every level saved is worth more than it looks, because each level has to be consolidated before it can serve as a chunk on the next, and consolidation is the slow part: practice, sleep, weeks. The number of levels times the time per level is the pace at which a human walks up a learning curve.

## The desk and the hands

My first reaction was that this explains why machines might climb faster. A language model has a context window that holds whole books. That looked like a working memory with an enormous number of slots.

I took that back within minutes. A context window is a desk. What decides the next step is how much of the desk gets combined in one step of the computation, and that is far less than the desk holds. Long contexts are used unevenly: performance "significantly degrades when models must access relevant information in the middle of long contexts, even for explicitly long-context models" [4]. Reasoning models write intermediate results down and read them again, which is what I do with paper. My sense from daily work is that today's lead of the machines is in breadth and speed. I have no evidence that their steps are taller than ours.

## Paper and conversation

Writing things down does not make me faster. It makes me slower, and the slowness is the point: the page holds the chunks so that my handful is free for the next step. For years I have used pen and paper as a dialogue with myself, to find out what I think.

Heinrich von Kleist described the conversational version around 1805, in an essay first printed in 1878. "L'idée vient en parlant", he wrote, the idea comes while speaking, and the listener does not need to know the subject: his sister, to whom he talks through his problems, "kennt weder das Gesetzbuch, noch hat sie den Euler, oder den Kästner studiert" [5] (she knows neither the statute book nor Euler or Kästner, the mathematics authors of his day). Those two afternoons were that, with one difference. The other side was active. It brought its own stock of material, and the notes it kept were a working memory for both of us. I reached about the depth I reach on paper, in directions I would not have taken alone. The cost is that an active partner has preferences and can steer; I noticed myself pushing back several times, which I take as a good sign.

So there are three bottlenecks, and they should be kept apart: the bandwidth of the channel into the head, the handful itself, and the time to consolidate a level. Paper and conversation do not enlarge the second; they take load off it from outside.

The handful is about 4, and I know of no training that has changed it. If the height of a step is fixed, the free variables are how many steps a person takes and who cuts them to size. How many levels fit into one life?

*Sources:*<br>
[1] *The magical number seven, plus or minus two*, G. A. Miller (1956). [doi.org](https://doi.org/10.1037/h0043158)<br>
[2] *The magical number 4 in short-term memory*, N. Cowan (2001). [doi.org](https://doi.org/10.1017/S0140525X01003922)<br>
[3] *Perception in chess*, W. G. Chase, H. A. Simon (1973). [doi.org](https://doi.org/10.1016/0010-0285(73)90004-2)<br>
[4] *Lost in the Middle: How Language Models Use Long Contexts*, N. F. Liu et al. (2023). [arxiv.org](https://arxiv.org/abs/2307.03172)<br>
[5] *Über die allmähliche Verfertigung der Gedanken beim Reden*, H. von Kleist (written c. 1805, first printed 1878). [projekt-gutenberg.org](https://projekt-gutenberg.org/kleist/gedanken/Kapitel1.html)

