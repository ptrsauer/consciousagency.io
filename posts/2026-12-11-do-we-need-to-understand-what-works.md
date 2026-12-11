---
title: Do We Need to Understand What Works?
date: 2026-12-11
slug: do-we-need-to-understand-what-works
description: Mathematicians say the product of mathematics is human understanding. I think there are two paths, and on one of them a result we cannot follow is fine as long as we can check it.
series: The Unfolded Universe
order: 18
builds_on: 1, 7
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

The Riemann Hypothesis has had a formal proof since November 2026. Two independent proof checkers accept it [1], and in the words of the number theorist Daniel Litt, "No human understands it yet." [2] The Clay Mathematics Institute, which holds a prize for the problem, answered by pointing to a road ahead, "to the required state of rigorous human understanding" [3].

Required for what? I ask because I hold a position on it that many mathematicians would reject.

## The case for understanding

William Thurston put the objection in its classic form in 1994: "We are not trying to meet some abstract production quota of definitions, theorems and proofs." And: "What we are producing is human understanding." [4] On 11 September 2026, 25 Fields medalists declared the goals of the AI companies and of the mathematical community "severely misaligned" and insisted that "solving problems is only a tool and proxy for achieving the primary goal of conceptual understanding and insight" [5]. Jeremy Avigad, who works on formal proof himself, says the same thing without the alarm: "coming up with new ways of understanding is what mathematics is all about" [6].

The community has also written this down as policy. The Leiden Declaration on Artificial Intelligence and Mathematics of June 2026, drafted by a working group of 16 and signed by 4,498 people when I looked on 10 December, holds that "credit and responsibility continue to belong to humans within the mathematical community and should not be given to automated systems" [7]. It asks for disclosure, for human descriptions of central arguments, for formal verification "when appropriate".

I think all of this describes mathematics as a human practice correctly. If understanding is the product, a certificate nobody can read has not produced anything yet.

## The other path

And still, my own goal is different. I think we should aim to get into regions we no longer understand, while having entities around us that do. I don't see another way to get progress at the rate we may need it. Left to our own learning curves, some discoveries would take a few thousand years.

The two views stop contradicting each other once you see that they belong to different paths. One is mathematics for its own sake, where the point is that a person comes to see why. The other is mathematics as a means. If the goal is a nanomachine that finds and removes cancer cells, then mathematics outside our comprehension is not a problem, provided the outcome we wanted occurs and we can tell that it did. A clinical trial does not ask whether anyone understood the design.

Kevin Buzzard pressed on the first path in October 2026. If understanding is the justification, he asked, "where exactly do we retreat to when in 1 year's time AI is not only proving theorems, but also doing a perfectly good job of explaining them to humans?" [8] The first path does not need a justification by output. People will do mathematics for the reason they play chess 29 years after a machine beat the world champion [9]. The second path needs something else: a check.

Stanisław Lem described the second path in 1964. His "intelligence amplifier" was to be treated as a black box: "Neither itself, that amplifier, nor its designer, nor anybody else will know how it is doing that - but we will obtain what we exclusively require: results" [10].

## The condition

Going beyond understanding is defensible where checking is cheap without it. Mathematics with Lean is such a place: two kernels checked the Riemann export, and nobody had to follow it [1]. A new material is such a place, because the experiment does not care whether anybody understood the simulation. Where no check of that kind exists, "trust the entity that understands" is a track record standing in for a proof.

<figure id="fig-loop" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 336" role="img" aria-label="A loop of four steps. Unfold: checked by the Lean kernel. Explore: no checker, only taste. Condense: measurable, does the library shrink. Translate: no checker. The way back to unfold is formalizing the next question: 87 percent compile, 58 percent are judged faithful." style="max-width: 620px; width: 100%; height: auto;">
<g font-family="var(--sans, sans-serif)" fill="var(--fg, #111)">
  <text x="320" y="20" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)" letter-spacing="2">ONE LOOP, ONE HARD CHECKER</text>
  <path d="M 345.4 79.6 A 92 92 0 0 1 408.4 142.6" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.2" stroke-opacity="0.8"/>
  <path d="M 402.4 136.1 L 408.4 142.6 L 410.1 133.8" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.2" stroke-opacity="0.8"/>
  <path d="M 408.4 193.4 A 92 92 0 0 1 345.4 256.4" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.2" stroke-opacity="0.8"/>
  <path d="M 351.9 250.4 L 345.4 256.4 L 354.2 258.1" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.2" stroke-opacity="0.8"/>
  <path d="M 294.6 256.4 A 92 92 0 0 1 231.6 193.4" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.2" stroke-opacity="0.8"/>
  <path d="M 237.6 199.9 L 231.6 193.4 L 229.9 202.2" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.2" stroke-opacity="0.8"/>
  <path d="M 231.6 142.6 A 92 92 0 0 1 294.6 79.6" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.2" stroke-opacity="0.8"/>
  <path d="M 288.1 85.6 L 294.6 79.6 L 285.8 77.9" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.2" stroke-opacity="0.8"/>
  <circle cx="320.0" cy="76.0" r="9" fill="var(--accent, #059669)"/>
  <text x="320" y="42" text-anchor="middle" font-family="var(--serif, serif)" font-size="15">unfold</text>
  <text x="320" y="58" text-anchor="middle" font-size="12" fill="var(--fg-soft, #4a4a44)">checked by the Lean kernel</text>
  <circle cx="412.0" cy="168.0" r="8.2" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.6"/>
  <text x="430" y="169" font-family="var(--serif, serif)" font-size="15">explore</text>
  <text x="430" y="185" font-size="12" fill="var(--fg-soft, #4a4a44)">no checker, only taste</text>
  <circle cx="320.0" cy="260.0" r="8.2" fill="none" stroke="var(--accent, #059669)" stroke-width="1.8" stroke-dasharray="3 2.5"/>
  <text x="320" y="288" text-anchor="middle" font-family="var(--serif, serif)" font-size="15">condense</text>
  <text x="320" y="304" text-anchor="middle" font-size="12" fill="var(--fg-soft, #4a4a44)">measurable: does the library shrink?</text>
  <circle cx="228.0" cy="168.0" r="8.2" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.6"/>
  <text x="210" y="169" text-anchor="end" font-family="var(--serif, serif)" font-size="15">translate</text>
  <text x="210" y="185" text-anchor="end" font-size="12" fill="var(--fg-soft, #4a4a44)">no checker</text>
  <text x="240" y="80" text-anchor="end" font-size="12" fill="var(--fg-soft, #4a4a44)">formalize the next question:</text>
  <text x="240" y="95" text-anchor="end" font-size="12" fill="var(--fg-soft, #4a4a44)">87% compile, 58% judged faithful</text>
  <circle cx="150" cy="318" r="5.5" fill="var(--accent, #059669)"/>
  <text x="161" y="322" font-size="11.5" fill="var(--fg-soft, #4a4a44)">hard verifier</text>
  <circle cx="268" cy="318" r="5" fill="none" stroke="var(--accent, #059669)" stroke-width="1.6" stroke-dasharray="3 2.5"/>
  <text x="279" y="322" font-size="11.5" fill="var(--fg-soft, #4a4a44)">measurable in principle</text>
  <circle cx="442" cy="318" r="5" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1.5"/>
  <text x="453" y="322" font-size="11.5" fill="var(--fg-soft, #4a4a44)">none</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">The four steps feed each other. Only one has a verifier that needs no trust, and the way back into it runs through a translation that compiles far more often than it is faithful.</figcaption>
</figure>

When I lay out my working picture, machines unfolding checked statements, people exploring them, condensing them into concepts and translating what stays out of reach, exactly one station has a checker that needs no trust. The practical work is to make more questions checkable, and that is a matter of design: verifiability gets built into the way a question is posed. My two examples when I first said this out loud were climate change and faster-than-light travel, and neither is a clean case. No amount of understanding produces faster-than-light travel if physics rules it out, and with the climate the bottleneck is more likely materials, storage and deployment than insight.

A sentence I said the day before the long conversation has stayed with me: we do not need to understand the how everywhere. I use a compiler without reading its output. What I would keep from Thurston [4] is the part no certificate covers. Somebody has to want to know something, and has to be able to tell whether the answer that came back was to the question they asked.

Both paths are open to us, and I think people can be happy on either. The second has a cost that is easy to miss because it is paid slowly. Which parts of my own life already run on answers I could no longer check?

*Sources:*<br>
[1] *Verification files for the Lean proof of the Riemann Hypothesis*, A. Sutherland (2026). [math.mit.edu](https://math.mit.edu/~drew/grh/)<br>
[2] *'The sacred object in mathematics': The Riemann hypothesis, AI and a proof no human can read*, phys.org (2026). [phys.org](https://phys.org/news/2026-11-sacred-mathematics-riemann-hypothesis-ai.html)<br>
[3] *Millennium Prize Problems Update*, Clay Mathematics Institute (2026). [claymath.org](https://www.claymath.org/news/millennium-prize-problems-update/)<br>
[4] *On proof and progress in mathematics*, W. P. Thurston (1994). [arxiv.org](https://arxiv.org/abs/math/9404236)<br>
[5] *A severe misalignment of AI in mathematics*, statement by 25 Fields medalists (2026). [terrytao.wordpress.com](https://terrytao.wordpress.com/2026/09/11/a-severe-misalignment-of-ai-in-mathematics/)<br>
[6] *Mathematics and the formal turn*, J. Avigad (2024). [arxiv.org](https://arxiv.org/abs/2311.00007)<br>
[7] *Leiden Declaration on Artificial Intelligence and Mathematics* (2026). [leidendeclaration.ai](https://leidendeclaration.ai)<br>
[8] *To grieve or not to grieve*, K. Buzzard (2026). [xenaproject.wordpress.com](https://xenaproject.wordpress.com/2026/10/01/to-grieve-or-not-to-grieve/)<br>
[9] *Deep Blue*, IBM. [ibm.com](https://www.ibm.com/history/deep-blue)<br>
[10] *Summa Technologiae*, chapter 4, S. Lem (1964), trans. F. Prengel. [web.archive.org](https://web.archive.org/web/20041012053805/http://wwwnlds.physik.tu-berlin.de/~prengel/Lem/ch4.htm)

