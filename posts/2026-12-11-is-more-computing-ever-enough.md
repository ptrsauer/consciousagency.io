---
title: Is More Computing Ever Enough?
date: 2026-12-11
slug: is-more-computing-ever-enough
description: A computer powered by the whole sun counts to 181 bits in a year. A second sun adds 1 bit. What does better than that?
series: The Unfolded Universe
order: 13
builds_on: 2, 12
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

In 1960 Freeman Dyson proposed looking for other civilizations by their waste heat. An advanced species, he reasoned, would end up using all the light of its star, so that "any intelligent species should be found occupying an artificial biosphere which completely surrounds its parent star" [1]. The sun puts out 3.828 × 10²⁶ watts [2]. A star is the largest power plant in its neighbourhood, which makes it a good test for the question [the last part](/posts/how-much-computing-fits-in-a-kilogram/) left open: if computing is limited by energy, does enough energy end the limits?

Spend all of that power on the cheapest operation physics allows, erasing one bit at Landauer's price ([part 12](/posts/how-much-computing-fits-in-a-kilogram/)). At room temperature, 300 kelvin, a bit costs 2.87 × 10⁻²¹ joules [3]. One year of sunlight pays for 4.2 × 10⁵⁴ erasures, which is about 2¹⁸¹. A machine that does nothing except count gets through 181 bits in a year. To count to 2²⁵⁶, the size of an ordinary cryptographic key space, it would need 2.75 × 10²² years.

<figure id="fig-dyson" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 250" role="img" aria-label="Bar chart on a scale of bits. The whole power of the sun pays for counting to 2 to the 181.5 (the sun for 1 year, computer at 300 K), 188.0 (the sun for 1 year, computer at 3.2 K), 214.7 (the sun for 10 billion years, at 300 K). A 256-bit key space needs 2 to the 256." style="max-width: 620px; width: 100%; height: auto;">
<g font-family="var(--sans, sans-serif)" fill="var(--fg, #111)">
  <text x="320" y="20" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)" letter-spacing="2">HOW FAR A DYSON SPHERE CAN COUNT</text>
  <text x="280" y="61" text-anchor="end" font-size="12.5">the sun for 1 year, computer at 300 K</text>
  <rect x="292" y="47" width="198.5" height="18" fill="var(--fg-soft, #4a4a44)"/>
  <text x="498" y="61" font-size="12.5" fill="var(--fg-soft, #4a4a44)">2^181.5</text>
  <text x="280" y="101" text-anchor="end" font-size="12.5">the sun for 1 year, computer at 3.2 K</text>
  <rect x="292" y="87" width="205.6" height="18" fill="var(--fg-soft, #4a4a44)"/>
  <text x="506" y="101" font-size="12.5" fill="var(--fg-soft, #4a4a44)">2^188.0</text>
  <text x="280" y="141" text-anchor="end" font-size="12.5">the sun for 10 billion years, at 300 K</text>
  <rect x="292" y="127" width="234.8" height="18" fill="var(--fg-soft, #4a4a44)"/>
  <text x="535" y="141" font-size="12.5" fill="var(--fg-soft, #4a4a44)">2^214.7</text>
  <text x="280" y="181" text-anchor="end" font-size="12.5">a 256-bit key space</text>
  <rect x="292" y="167" width="280.0" height="18" fill="var(--accent, #059669)"/>
  <text x="580" y="181" font-size="12.5" fill="var(--fg-soft, #4a4a44)">2^256</text>
  <line x1="292" y1="202" x2="572" y2="202" stroke="var(--rule, #ddddd2)"/>
  <text x="292" y="218" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">0</text>
  <text x="362" y="218" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">64</text>
  <text x="432" y="218" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">128</text>
  <text x="502" y="218" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">192</text>
  <text x="572" y="218" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">256</text>
  <text x="432" y="236" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">bits counted (each further bit doubles the energy or the time)</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Computed from the nominal solar luminosity of 3.828 × 10²⁶ W and Landauer's cost of kT ln 2 per erased bit. At 300 K one year pays for 2^181.5 erasures; counting to 2²⁵⁶ would take 2.75 × 10²² years.</figcaption>
</figure>

Bruce Schneier ran this argument in 1996 with a computer cooled to 3.2 kelvin. He arrived at a 187-bit counter for one year of the sun, 2¹⁹² for a Dyson sphere running 32 years, and this conclusion: "brute-force attacks against 256-bit keys will be infeasible until computers are built from something other than matter and occupy something other than space" [4]. (A reversible computer avoids the erasure bill in principle [5]. That moves the marks on the scale. The scale stays logarithmic.)

## One bit per doubling

Worse than the size of these numbers is how they grow. A second Dyson sphere around a second sun buys exactly 1 more bit. A galaxy of 10¹¹ suns buys about 37. Any problem whose cost doubles with each added symbol eats hardware at this rate, and searching for proofs is such a problem: the number of candidate proofs of length n grows exponentially with n ([part 2](/posts/how-big-is-the-library-of-everything-provable/)).

There is a best possible way of searching blindly. Leonid Levin's universal search runs all programs side by side and gives shorter programs a larger share of the time; its cost is measured by a quantity called Kt, the length of a program plus the logarithm of its running time [6]. The method is optimal up to a constant factor, and that factor grows exponentially with the length of the program you were hoping to find. Being clever about description length does not help either, because the length of the shortest description of a thing is "approximable from above in the limit, but not computable" [7]. You can learn that a shorter description exists by finding it, and you never learn that you have found the shortest.

## 128 bits at once

A concept does better. Take a number with 78 digits, around 2²⁵⁶, and ask whether it is prime. Trying every divisor up to its square root means about 2¹²⁸ divisions, far beyond a sun-year. With Fermat's little theorem and the tests built on it a phone answers in what I estimate to be milliseconds, because it can skip almost all of the divisions.

In the conversation behind this essay I said that a good concept beats any Dyson sphere that just tries things out. The example puts a rough number on it: the sphere earns 1 bit per doubling, and the concept saved about 100 of the 128, after centuries of work by people. The key space I started with is the counterexample I owe. For a well-made cipher nobody has found such a concept, and all of cryptography is a bet that nobody will. For the same reason I now think the condensed loop is the key to the whole arrangement. Explore, condense what you found into concepts, then explore again from the new concepts, where everything lies closer ([part 2](/posts/how-big-is-the-library-of-everything-provable/)). Unfolding without the condensing step is the Dyson sphere.

Following my own advice from [part 8](/posts/who-names-what-the-machines-find/), I have tried to give this loop a name. My current favourite is Densispira, from the Latin words for dense and for coil: a learning loop whose product is condensation, so that every round makes the next one cheaper. It depends on 2 things it cannot supply itself, new information from outside and a hard checker. (When I dictated the word, my speech recognition wrote "Denzi Spirra". I count that as a pass.)

## The avalanche

Stanisław Lem described both halves in 1964. In *Summa Technologiae* he imagined "information farming", a device meant to "cross-breed bits of information with one another, and initiate their 'growth' so that we eventually obtain a 'mature organism' in the form of scientific theory" [8]. I find it hard to believe that someone could put it that way 62 years ago. He also described what comes without the breeding step, an information barrier: "Science cannot transverse this barrier; it cannot absorb the avalanche of information that is moving in its direction" [9]. (On the timing he was wrong, by his own account: "I was wrong in the assumption that we would soon create artificial intelligence." [10])

A small version of the avalanche is already here. NeurIPS 2026 received 30,709 valid submissions to its main track and accepted 7,899 [11]. arXiv changed its practice for review articles and position papers in computer science in October 2025 because it "has been flooded with papers", and it named language models as part of the cause [12]. Both are floods of text that nothing checks mechanically. With a kernel the flood would at least be true, and most of it would still be of no interest ([part 3](/posts/what-makes-a-true-statement-interesting/)).

So the loop needs a judge for concepts that is as hard as the kernel is for proofs. Description length is the obvious candidate, and it is exactly the quantity that cannot be computed. Finding a concept is itself a search, and I see no reason why its space should be smaller than the one the concept is supposed to shorten. Is there a concept for finding concepts, or does that loop have to be earned one bit at a time?

*Sources:*<br>
[1] *Search for Artificial Stellar Sources of Infrared Radiation*, F. J. Dyson, Science 131 (1960). [doi.org](https://doi.org/10.1126/science.131.3414.1667)<br>
[2] *IAU 2015 Resolution B3 on Recommended Nominal Conversion Constants*, IAU XXIXth General Assembly (2015). [arxiv.org](https://arxiv.org/abs/1510.07674)<br>
[3] *Irreversibility and Heat Generation in the Computing Process*, R. Landauer (1961). [doi.org](https://doi.org/10.1147/rd.53.0183)<br>
[4] *Applied Cryptography*, 2nd edition, section 7.1, B. Schneier (1996). [web.spms.ntu.edu.sg](https://web.spms.ntu.edu.sg/~guojian/backup/phd/Books/Applied_Cryptography/ch07/07-04.html)<br>
[5] *Logical Reversibility of Computation*, C. H. Bennett (1973). [cs.princeton.edu](https://www.cs.princeton.edu/courses/archive/fall06/cos576/papers/bennett73.html)<br>
[6] *Universal search*, M. Gagliolo, Scholarpedia (2007). [scholarpedia.org](http://www.scholarpedia.org/article/Universal_search)<br>
[7] *Algorithmic complexity*, M. Hutter, Scholarpedia (2008). [scholarpedia.org](http://www.scholarpedia.org/article/Algorithmic_complexity)<br>
[8] *Lemography: Stanisław Lem in the Eyes of the World*, ed. P. Majewski et al., quoting *Summa Technologiae* (1964). [library.oapen.org](https://library.oapen.org/bitstream/20.500.12657/45753/1/9783653068306.pdf)<br>
[9] *Devourer of Encyclopedias: Stanisław Lem's Summa Technologiae*, Los Angeles Review of Books (2013). [lareviewofbooks.org](https://lareviewofbooks.org/article/devourer-of-encyclopedias-stanislaw-lems-summa-technologiae/)<br>
[10] *Summa Technologiae*, author's commentary, S. Lem. [lem.pl](https://lem.pl/en/works/essays/summa-technologiae)<br>
[11] *Reflections on the NeurIPS 2026 Main Track Review Process*, NeurIPS (2026). [blog.neurips.cc](https://blog.neurips.cc/2026/12/04/reflections-on-the-neurips-2026-main-track-review-process/)<br>
[12] *Attention Authors: Updated Practice for Review Articles and Position Papers in arXiv CS Category*, arXiv (2025). [blog.arxiv.org](https://blog.arxiv.org/2025/10/31/attention-authors-updated-practice-for-review-articles-and-position-papers-in-arxiv-cs-category/)

