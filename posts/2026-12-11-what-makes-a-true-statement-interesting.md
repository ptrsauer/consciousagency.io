---
title: What Makes a True Statement Interesting?
date: 2026-12-11
slug: what-makes-a-true-statement-interesting
description: When proofs are abundant, truth stops being the filter. Schmidhuber's answer from 1990: interesting is where your description of the world is getting shorter.
series: The Unfolded Universe
order: 3
builds_on: 
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

One small mathematical universe has been unfolded completely. The Equational Theories Project took the 4,694 simplest equational laws on magmas (sets with one binary operation and no further rules) and settled every implication between them, 22,028,942 in all, each validated by the proof checker Lean [1]. It is a real achievement and nearly all of it is dull. I take that to be the normal condition of any universe of checked statements: most true statements are true for boring reasons.

Henri Poincaré said as much in 1908, long before anyone could generate theorems by the million. Combining known mathematical objects is easy, he wrote, but "the combinations so made would be infinite in number and most of them absolutely without interest. To create consists precisely in not making useless combinations" [2]. Now that machines produce checked proofs faster than people can read them, his sentence describes the main problem. Truth used to be the filter, and it no longer filters much.

## The slope

The old joke that there is no uninteresting number (the smallest one would be interesting for exactly that reason) already has the idea in it: boring is what can be described quickly. Jürgen Schmidhuber has been making this precise since 1990. In his account an observer is a compressor. Beauty is how few bits the observer needs to encode something, given what it already knows. Interestingness is the change in that number: "the first derivative of subjective beauty or compressibility, that is, the steepness of the learning curve" [3]. A dark room compresses perfectly, white noise not at all, and "in both cases the data is boring". Attention goes to the stretch in between, where the description gets shorter while you watch. He applies the idea to "exploring infants, pure mathematicians, composers, artists", and adds: "What's beautiful is not necessarily interesting."

<figure id="fig-slope" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 318" role="img" aria-label="Schematic. Top: bits an observer needs to describe some data, over time. A known pattern stays low and flat. Noise stays high and flat, as does structure too hard for this observer. Learnable structure falls from high to low. Bottom: compression progress, the slope of the top curves, zero except for one hump where the learnable structure is being learned." style="max-width: 620px; width: 100%; height: auto;">
<g font-family="var(--sans, sans-serif)" fill="var(--fg, #111)">
  <text x="320" y="20" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)" letter-spacing="2">INTERESTING IS THE SLOPE</text>
  <line x1="70" y1="40" x2="70" y2="164" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <line x1="70" y1="164" x2="470" y2="164" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <line x1="70" y1="200" x2="70" y2="274" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <line x1="70" y1="274" x2="470" y2="274" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <text x="62" y="50" text-anchor="end" font-size="11" fill="var(--fg-soft, #4a4a44)">bits to</text>
  <text x="62" y="63" text-anchor="end" font-size="11" fill="var(--fg-soft, #4a4a44)">describe</text>
  <text x="62" y="210" text-anchor="end" font-size="11" fill="var(--fg-soft, #4a4a44)">progress</text>
  <text x="470" y="292" text-anchor="end" font-size="11" fill="var(--fg-soft, #4a4a44)">time spent with the data</text>
  <line x1="70" y1="53.6" x2="470" y2="53.6" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.5" stroke-dasharray="5 4"/>
  <line x1="70" y1="152" x2="470" y2="152" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.5"/>
  <path d="M70 63.4 L80 63.5 L90 63.6 L100 63.8 L110 64.0 L120 64.3 L130 64.7 L140 65.3 L150 66.1 L160 67.2 L170 68.7 L180 70.6 L190 73.2 L200 76.5 L210 80.7 L220 85.8 L230 91.7 L240 98.3 L250 105.2 L260 112.1 L270 118.7 L280 124.6 L290 129.7 L300 133.9 L310 137.2 L320 139.8 L330 141.7 L340 143.2 L350 144.3 L360 145.1 L370 145.7 L380 146.1 L390 146.4 L400 146.6 L410 146.8 L420 146.9 L430 147.0 L440 147.1 L450 147.1 L460 147.1 L470 147.1" fill="none" stroke="var(--accent, #059669)" stroke-width="2.2"/>
  <text x="480" y="51" font-size="12">noise, or structure</text>
  <text x="480" y="65" font-size="12">too hard for us</text>
  <text x="480" y="145" font-size="12">learnable structure</text>
  <text x="480" y="165" font-size="12">already known</text>
  <path d="M70 273.4 L80 273.1 L90 272.8 L100 272.3 L110 271.6 L120 270.7 L130 269.5 L140 267.8 L150 265.5 L160 262.4 L170 258.4 L180 253.4 L190 247.1 L200 239.8 L210 231.7 L220 223.7 L230 216.6 L240 211.7 L250 210.0 L260 211.7 L270 216.6 L280 223.7 L290 231.7 L300 239.8 L310 247.1 L320 253.4 L330 258.4 L340 262.4 L350 265.5 L360 267.8 L370 269.5 L380 270.7 L390 271.6 L400 272.3 L410 272.8 L420 273.1 L430 273.4 L440 273.5 L450 273.7 L460 273.8 L470 273.8 L 470.0 274.0 L 70.0 274.0 Z" fill="var(--accent, #059669)" fill-opacity="0.22" stroke="none"/>
  <path d="M70 273.4 L80 273.1 L90 272.8 L100 272.3 L110 271.6 L120 270.7 L130 269.5 L140 267.8 L150 265.5 L160 262.4 L170 258.4 L180 253.4 L190 247.1 L200 239.8 L210 231.7 L220 223.7 L230 216.6 L240 211.7 L250 210.0 L260 211.7 L270 216.6 L280 223.7 L290 231.7 L300 239.8 L310 247.1 L320 253.4 L330 258.4 L340 262.4 L350 265.5 L360 267.8 L370 269.5 L380 270.7 L390 271.6 L400 272.3 L410 272.8 L420 273.1 L430 273.4 L440 273.5 L450 273.7 L460 273.8 L470 273.8" fill="none" stroke="var(--accent, #059669)" stroke-width="2.2"/>
  <text x="480" y="226" font-size="12.5">interesting</text>
  <text x="480" y="272" font-size="12" fill="var(--fg-soft, #4a4a44)">boring at both ends</text>
  <line x1="250" y1="105.2" x2="250" y2="206" stroke="var(--accent, #059669)" stroke-dasharray="2 3" stroke-opacity="0.8"/>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Schematic, drawn from a logistic learning curve and its derivative. From where we sit, noise and structure that is too hard for us lie on the same dashed line.</figcaption>
</figure>

The definition has consequences I had not seen before reading him. Interest belongs to a pair, a statement and an observer, so the same theorem can be dull for one reader and gripping for another. And interest moves. What was steep last year is flat now, because you learned it.

## Simple and still noise

Under this definition a universe of checked statements is a strange object. Taken whole it is about as simple as anything can be: a handful of axioms and a loop that enumerates their consequences, a program of a few lines. When I first heard that, I objected. If the whole thing compresses to a few lines, it should count as beautiful, and yet 22 million implications between magma laws look like noise to me.

Both are right, and the difference is the observer's budget. For an observer with finite time the short program is no help in finding the one theorem that matters to them. Philip Anderson said it about physics in 1972: "The ability to reduce everything to simple fundamental laws does not imply the ability to start from those laws and reconstruct the universe." [4] What helps are the intermediate concepts, the ones that make the universe compressible for an observer of a given size. Without them, structure that is too hard for me and plain noise land on the same dashed line in the figure. I cannot tell them apart from where I sit.

## Surprise as an instrument

Exploration guided by surprise has already produced mathematics. In 2021 a network trained on knot invariants pointed at three geometric quantities that predicted an algebraic one. The mathematicians, "having been guided to focus on these invariants", found a new quantity, formulated a conjecture about it and proved the theorem themselves [5]. The network pointed at the invariants; everything after that was done by the mathematicians.

That is exploring in the sense physicists use the word. You look at a large body of facts, notice a regularity you cannot yet explain, and turn the regularity into a question. The proof checker has made the facts cheap. The noticing still depends on someone whose description of the world gets shorter when the regularity is found, and on that someone being able to say so.

Schmidhuber built agents around this in 1990 and 1991, and the design decision he reports from that time is the instructive part: "one should not focus on the errors of the predictor, but on its improvements" [3]. An agent rewarded for prediction error ends up staring at noise. An agent rewarded for improvement goes where its learning curve is steep.

The definition has an observer in it. What is steep for one compressor is flat for another and noise for a third. When a machine reports that it has found something interesting, whose learning curve is it talking about?

*Sources:*<br>
[1] *The Equational Theories Project: Advancing Collaborative Mathematical Research at Scale*, ETP authors (2025). [arxiv.org](https://arxiv.org/abs/2512.07087)<br>
[2] *Science and Method*, in *The Foundations of Science*, H. Poincaré, trans. G. B. Halsted (1913). [gutenberg.org](https://www.gutenberg.org/cache/epub/39713/pg39713.txt)<br>
[3] *Driven by Compression Progress*, J. Schmidhuber (2009). [arxiv.org](https://arxiv.org/abs/0812.4360)<br>
[4] *More Is Different*, P. W. Anderson (1972). [mit.edu](https://www.mit.edu/~kardar/research/seminars/EPB/PWA-Science72.pdf)<br>
[5] *Advancing mathematics by guiding human intuition with AI*, A. Davies et al. (2021). [nature.com](https://www.nature.com/articles/s41586-021-04086-x)

