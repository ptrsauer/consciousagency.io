---
title: How Much Computing Fits in a Kilogram?
date: 2026-12-11
slug: how-much-computing-fits-in-a-kilogram
description: Today's best chip spends about 40 million times the thermodynamic minimum per operation. The floor is far away, it is soft, and at the bottom sits a stone.
series: The Unfolded Universe
order: 12
builds_on: 11
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

Learning loops feed each other. Better models build better instruments, better instruments feed better models, and on paper that grows exponentially for as long as there is energy. Energy efficiency is itself such a loop. After a year in which machines produced a proof of the Riemann Hypothesis in 17,374,215 lines [1], I wanted to know where the floor is.

Rolf Landauer located it in 1961. Resetting one bit means "supplying 0.6931 kT per restored bit to the surroundings" (k is Boltzmann's constant, T the temperature, 0.6931 the natural logarithm of 2), and he adds: "This is, of course, a minimum heating effect" [2]. At room temperature that is 2.9 × 10⁻²¹ joules. The limit has been approached in the laboratory: a nanomagnet experiment in 2016 measured 6.09 zeptojoules per erasure at 300 K, consistent with the limit within 2 standard deviations [3], though only for slow and careful erasure. A current accelerator at peak throughput, an NVIDIA B200 doing 4-bit floating point arithmetic, spends about 1.1 × 10⁻¹³ joules per operation if I divide its 1,000 W by the dense peak throughput derived from its data sheet [4]. That is about 4 × 10⁷ times Landauer's value. (An arithmetic operation erases more than one bit, so per bit the gap is smaller, though still many orders of magnitude.)

<figure id="fig-energy" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 290" role="img" aria-label="Energy per operation on a logarithmic scale, in joules. Landauer limit at room temperature: 2.9 × 10⁻²¹. Slowest laboratory erasure measured in 2016: 6.1 × 10⁻²¹. One logic gate switching today: 0.1 to 1 femtojoule. One synaptic event in a human brain: about 10 to the minus 14. One 4-bit floating point operation on a B200 accelerator: 1.1 × 10⁻¹³, a factor of 3.9 × 10⁷ above the limit." style="max-width: 620px; width: 100%; height: auto;">
<g font-family="var(--sans, sans-serif)" fill="var(--fg, #111)">
  <text x="320" y="20" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)" letter-spacing="2">JOULES PER OPERATION</text>
  <line x1="301" y1="46" x2="301" y2="224" stroke="var(--accent, #059669)" stroke-dasharray="2 3" stroke-opacity="0.8"/>
  <text x="236" y="64" text-anchor="end" font-family="var(--serif, serif)" font-size="13">Landauer limit at room temperature</text>
  <circle cx="301.0" cy="60.0" r="5.5" fill="var(--accent, #059669)"/>
  <text x="311" y="64" font-size="12">2.9 × 10⁻²¹ J</text>
  <text x="236" y="98" text-anchor="end" font-family="var(--serif, serif)" font-size="13">slow erasure, measured 2016</text>
  <circle cx="312.5" cy="94.0" r="5.5" fill="var(--fg-soft, #4a4a44)"/>
  <text x="322" y="98" font-size="12">6.1 × 10⁻²¹ J</text>
  <text x="236" y="132" text-anchor="end" font-family="var(--serif, serif)" font-size="13">one logic gate switching</text>
  <rect x="460.0" y="123.0" width="35.0" height="10" rx="5" fill="var(--fg-soft, #4a4a44)"/>
  <text x="450" y="132" text-anchor="end" font-size="12">0.1 to 1 fJ</text>
  <text x="236" y="166" text-anchor="end" font-family="var(--serif, serif)" font-size="13">one synaptic event in a brain</text>
  <rect x="530.0" y="157.0" width="45.5" height="10" rx="5" fill="var(--fg-soft, #4a4a44)"/>
  <text x="520" y="166" text-anchor="end" font-size="12">about 10⁻¹⁴ J</text>
  <text x="236" y="200" text-anchor="end" font-family="var(--serif, serif)" font-size="13">one 4-bit float operation, B200</text>
  <circle cx="566.6" cy="196.0" r="5.5" fill="var(--accent, #059669)"/>
  <text x="557" y="200" text-anchor="end" font-size="12">1.1 × 10⁻¹³ J</text>
  <line x1="250" y1="224" x2="600" y2="224" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <line x1="250" y1="224" x2="250" y2="228" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <text x="250" y="242" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">10⁻²²</text>
  <line x1="320" y1="224" x2="320" y2="228" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <text x="320" y="242" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">10⁻²⁰</text>
  <line x1="390" y1="224" x2="390" y2="228" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <text x="390" y="242" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">10⁻¹⁸</text>
  <line x1="460" y1="224" x2="460" y2="228" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <text x="460" y="242" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">10⁻¹⁶</text>
  <line x1="530" y1="224" x2="530" y2="228" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <text x="530" y="242" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">10⁻¹⁴</text>
  <line x1="600" y1="224" x2="600" y2="228" stroke="var(--fg-soft, #4a4a44)" stroke-opacity="0.5"/>
  <text x="600" y="242" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">10⁻¹²</text>
  <line x1="301" y1="262" x2="566.6" y2="262" stroke="var(--accent, #059669)" stroke-width="1.2"/>
  <line x1="301" y1="258" x2="301" y2="266" stroke="var(--accent, #059669)" stroke-width="1.2"/>
  <line x1="566.6" y1="258" x2="566.6" y2="266" stroke="var(--accent, #059669)" stroke-width="1.2"/>
  <text x="434" y="279" text-anchor="middle" font-size="12">a factor of 3.9 × 10⁷</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Limit computed from Boltzmann's constant at 300 K. The chip value is 1,000 W divided by peak throughput from the data sheet, so real workloads sit further right. The gate and synapse bands are orders of magnitude.</figcaption>
</figure>

## A soft floor

Matter has more room still. Seth Lloyd calculated what one kilogram in one liter could do at most: hold on the order of 10³¹ bits and perform 5.4 × 10⁵⁰ operations per second, at a temperature close to 600 million kelvin [5]. A 4 TB solid-state drive manages about 3.6 × 10¹⁵ bits per kilogram by its vendor's numbers [6]. Lloyd later did the sum for everything there is: "The universe can have performed no more than 10¹²⁰ ops on 10⁹⁰ bits." [7]

So the floor is between 7 and 8 orders of magnitude away for arithmetic and 15 for storage. I read that as good news: there is a great deal of room. The floor is also soft, and Landauer was careful about it from the start. His reasoning, he wrote in 1961, "gives no guarantee that this minimum is in fact achievable", and the whole effect was "entirely negligible in present-day computer components" [2]. Landauer's cost is the cost of erasing, and Charles Bennett showed in 1973 that any computation can be made logically reversible, "dissipating considerably less than kT of energy per logical step" [8]. The catch is speed: in the experiments the limit is reached only for long erasure cycles. I don't expect a clean exponential. My guess is a staircase of S-curves: every reinforcing loop runs into a brake, be it energy, materials or measurement throughput, and the brake becomes the next thing the loop is pointed at. Energy-recovering chips are the current example. They exist as prototypes, and I found no evidence of a data center running on them.

## Does everything compute?

Follow the efficiency curve far enough and you arrive where Charles Stross's novel Accelerando arrives: "Then we could turn all the available dumb matter into computronium and use it for processing our thoughts." [9] From there it is a short step to saying that everything is computation already, the interactions of particles included.

I distrust the step when it is taken that quickly, because a word that applies to everything stops saying anything. Philosophers made the point with some relish. John Searle wrote in 1990 that "the wall behind my back is right now implementing the Wordstar program, because there is some pattern of molecule movements which is isomorphic with the formal structure of Wordstar" [10]. If computation is only a matter of how an observer describes a system, then, as the Stanford Encyclopedia summarizes the worry, the claim that a system computes something "becomes trivially true and vacuous or nearly so". The reply developed there ties computation to mechanism: a system computes if that is what its parts are organized to do, which also means it can do it wrongly [11].

Landauer's own wording is the version I can work with: "Computation is inevitably done with real physical degrees of freedom" [12]. Tie the word to energy and information actually being moved, and it keeps a meaning.

## A stone

Take a stone. Its atoms are arranged in one particular way, and that arrangement is information. To me it is noise; I see a grey lump. A geologist reads pressure, temperature and age out of the crystals. The stone did not change between the two of us. What moved is the border between noise and structure, and it moved because somebody had the concepts.

I would say the stone computes something too, at a level so deep that it seems out of reach, and I can't rule out that what looks like noise down there is structure too steep for us. Searle would object that this is the wall again. My answer is that the geologist's reading can be wrong, and a reading that can be wrong is about something.

Faust wanted to know "was die Welt / Im Innersten zusammenhält", what holds the world together at its core [13]. My guess is that the answer, if there is one, will turn out to be surprisingly short, and that we may not be the ones who find it. Until then the stone lies where it lay. How would anyone tell a stone that computes from a stone that is merely described?

*Sources:*<br>
[1] *Verification files for the Lean proof of the Riemann Hypothesis*, A. Sutherland (2026). [math.mit.edu](https://math.mit.edu/~drew/grh/)<br>
[2] *Irreversibility and Heat Generation in the Computing Process*, R. Landauer (1961). [doi.org](https://doi.org/10.1147/rd.53.0183)<br>
[3] *Experimental test of Landauer's principle in single-bit operations on nanomagnetic memory bits*, J. Hong, B. Lambson, S. Dhuey, J. Bokor (2016). [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC4795654)<br>
[4] *Blackwell data sheet* and *HGX B200 PCF Summary*, NVIDIA (2025). [images.nvidia.com](https://images.nvidia.com/aem-dam/Solutions/documents/HGX-B200-PCF-Summary.pdf)<br>
[5] *Ultimate physical limits to computation*, S. Lloyd (2000). [arxiv.org](https://arxiv.org/abs/quant-ph/9908043)<br>
[6] *990 PRO 4 TB product page*, Samsung. [samsung.com](https://www.samsung.com/uk/memory-storage/nvme-ssd/990-pro-4tb-nvme-pcie-gen-4-mz-v9p4t0bw)<br>
[7] *Computational capacity of the universe*, S. Lloyd (2002). [arxiv.org](https://arxiv.org/abs/quant-ph/0110141)<br>
[8] *Logical Reversibility of Computation*, C. H. Bennett (1973). [cs.princeton.edu](https://www.cs.princeton.edu/courses/archive/fall06/cos576/papers/bennett73.html)<br>
[9] *Accelerando*, C. Stross (2005). [antipope.org](https://www.antipope.org/charlie/blog-static/fiction/accelerando/accelerando.html)<br>
[10] *Is the Brain a Digital Computer?*, J. R. Searle (1990). [courses.cs.umbc.edu](https://courses.cs.umbc.edu/471/papers/searle.htm)<br>
[11] *Computation in Physical Systems*, G. Piccinini, Stanford Encyclopedia of Philosophy. [plato.stanford.edu](https://plato.stanford.edu/entries/computation-physicalsystems/)<br>
[12] *Information is Physical*, R. Landauer (1991). [physicstoday.aip.org](https://physicstoday.aip.org/features/information-is-physical)<br>
[13] *Faust. Der Tragödie erster Teil*, J. W. von Goethe (1808), lines 382 to 383. [gutenberg.org](https://www.gutenberg.org/ebooks/21000.txt.utf-8)

