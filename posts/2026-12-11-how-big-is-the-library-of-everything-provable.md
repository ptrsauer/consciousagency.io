---
title: How Big Is the Library of Everything Provable?
date: 2026-12-11
slug: how-big-is-the-library-of-everything-provable
description: Borges built a library that holds every book. The library of everything provable is a different building: larger, checked at the door, and with a center.
series: The Unfolded Universe
order: 2
builds_on: 
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

Jorge Luis Borges described the library in 1941. Every book in it has the same format: "each book is of four hundred and ten pages; each page, of forty lines, each line, of some eighty letters", and "the orthographical symbols are twenty-five in number" [1]. The library holds every book that can be written this way. That makes 1,312,000 characters per book and 25 to the power of 1,312,000 books, a number with 1,834,098 digits (my arithmetic, from his format). It is finite, and it contains everything: the true catalogue of the library, thousands of false catalogues, and the proof that the true one is false.

I had this story in mind when I started to think about machines that unfold mathematics, meaning that they generate formal statements together with proofs that a kernel has checked. A proof of the Riemann Hypothesis in 17,374,215 lines of Lean exists since November 2026 [2], and nobody can read it. It felt like a shelf from Borges. The comparison does not hold, and I learned more from where it breaks than from where it fits.

## Checked at the door

The first difference is the door. In Borges's library a false proof stands next to a correct one and looks the same. In a formal library the kernel stands at the entrance, and only proofs that pass get in. The filter costs something, but it runs without judgment: checking a proof is mechanical.

Finding one is another matter. For any formal system the theorems can be listed by a machine that writes down all proofs in order of length and checks each. The list never ends, and there is no general method that takes an arbitrary statement and tells you whether it will ever appear on it. Church and Turing showed that independently, "both publishing it in 1936" [3]. So the library is open, every book in it is sound, and there is no complete catalogue.

## Infinite, and still small

The second difference is size. Borges gets a finite library because his books have a fixed length. Proofs do not, so the provable library is infinite. It is the smallest kind of infinite, though. Statements and proofs are finite strings over a finite alphabet, and such strings can be numbered: first, second, third.

Mathematics talks about much larger things than it can name. There are more real numbers than there are strings. Any fixed formal language has only countably many definitions, so in that language almost all real numbers have no name at all. (The restriction "in that language" is needed. Without it the argument runs into paradox, and logicians treat the unrestricted version with care [4].) And Gödel's incompleteness theorem adds a boundary on the inside: in any consistent system of this kind that can express arithmetic, some true arithmetical statements never show up on the list [5].

The picture I ended up with is an infinite library that is still a thin slice of what it talks about, with shelves missing that no extension will ever fill completely.

## A center

The third difference is the one I care about most. Borges's library has no center; every room is like every other. A library that is generated in order of length has one. The short statements with short proofs come first, and that inner region is, by and large, the mathematics people understand well. Further out the statements and proofs get longer.

There are two distances, and they come apart. Fermat's Last Theorem can be stated in one line. The main paper of Wiles's proof filled 109 pages of the Annals of Mathematics in 1995, 129 with the companion paper by Taylor and Wiles [6]. The statement lives next to the center and the proof far outside. Kurt Gödel saw in 1956 that everything hangs on the second distance. If the work of deciding whether a statement has a proof of length n grew only slowly with n, he wrote to John von Neumann, then "the mental work of a mathematician concerning Yes-or-No questions could be completely replaced by a machine" [7].

<figure id="fig-radii" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 300" role="img" aria-label="Schematic with two axes, length of the statement and length of the proof. Near the origin a small region marked as what one person can hold. Fermat's Last Theorem and the Riemann Hypothesis sit close to the left edge and far up: short statements with very long proofs." style="max-width: 620px; width: 100%; height: auto;">
<g font-family="var(--sans, sans-serif)" fill="var(--fg, #111)">
  <text x="320" y="20" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)" letter-spacing="2">TWO RADII OF THE SAME UNIVERSE</text>
  <line x1="90" y1="250" x2="600" y2="250" stroke="var(--fg-soft, #4a4a44)"/>
  <line x1="90" y1="250" x2="90" y2="40" stroke="var(--fg-soft, #4a4a44)"/>
  <text x="600" y="270" text-anchor="end" font-size="11" fill="var(--fg-soft, #4a4a44)">length of the statement →</text>
  <text x="76" y="40" font-size="11" fill="var(--fg-soft, #4a4a44)" text-anchor="end" transform="rotate(-90 76 40)">length of the proof →</text>
  <path d="M 176 250 A 86 86 0 0 0 90 164" fill="none" stroke="var(--accent, #059669)" stroke-width="1.5" stroke-dasharray="5 4"/>
  <text x="102" y="216" font-size="12" fill="var(--accent, #059669)">what one person</text>
  <text x="102" y="232" font-size="12" fill="var(--accent, #059669)">can hold</text>
  <circle cx="116" cy="132" r="4" fill="var(--fg, #111)"/>
  <text x="128" y="130" font-family="var(--serif, serif)" font-size="13">Fermat's Last Theorem</text>
  <text x="128" y="146" font-size="11" fill="var(--fg-soft, #4a4a44)">one line stated in 1637, 129 journal pages in 1995</text>
  <circle cx="128" cy="54" r="4" fill="var(--fg, #111)"/>
  <text x="140" y="52" font-family="var(--serif, serif)" font-size="13">Riemann Hypothesis</text>
  <text x="140" y="68" font-size="11" fill="var(--fg-soft, #4a4a44)">one line stated in 1859, 17.4 million lines of Lean in 2026</text>
  <circle cx="390" cy="190" r="4" fill="var(--fg, #111)"/>
  <text x="402" y="188" font-family="var(--serif, serif)" font-size="13">a long statement with a short proof</text>
  <text x="402" y="204" font-size="11" fill="var(--fg-soft, #4a4a44)">most of an unfolded universe</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Schematic, not to scale. A statement can sit next to the origin while its shortest known proof is far out. New concepts redraw the map: they shorten proofs and pull regions toward the origin.</figcaption>
</figure>

And the distances are not fixed. Length is measured relative to the concepts you already have. With the right definitions a proof of 100 pages can shrink to a few, which means a region that was far out has moved in. Grothendieck's image for this was a rising sea: instead of cracking the nut with hammer and chisel, the theorem is "submerged and dissolved by some more or less vast theory" [8]. Concepts are how the map gets redrawn, and in a library without a complete catalogue I know of no other compass.

Nearly everything in the library is true and of no interest to anyone, and its catalogue can never be completed. If concepts are the compass, and every new concept redraws the map, is there a center of the library at all, or only the place where we happen to be standing?

*Sources:*<br>
[1] *The Library of Babel*, J. L. Borges, trans. J. E. Irby (1941, trans. 1962). [web.stanford.edu](https://web.stanford.edu/class/history34q/readings/textualizingscience/library_of_babel.html)<br>
[2] *Verification files for the Lean proof of the Riemann Hypothesis*, A. Sutherland (2026). [math.mit.edu](https://math.mit.edu/~drew/grh/)<br>
[3] *The Church-Turing Thesis*, B. J. Copeland, Stanford Encyclopedia of Philosophy. [plato.stanford.edu](https://plato.stanford.edu/entries/church-turing/)<br>
[4] *Pointwise Definable Models of Set Theory*, J. D. Hamkins, D. Linetsky, J. Reitz (2013). [arxiv.org](https://arxiv.org/abs/1105.4597)<br>
[5] *Gödel's Incompleteness Theorems*, P. Raatikainen, Stanford Encyclopedia of Philosophy. [plato.stanford.edu](https://plato.stanford.edu/entries/goedel-incompleteness/)<br>
[6] *Fermat's Last Theorem*, H. Darmon, F. Diamond, R. Taylor (1995). [math.mcgill.ca](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf)<br>
[7] *Letter to John von Neumann*, K. Gödel (20 March 1956), English translation. [cs.cmu.edu](https://www.cs.cmu.edu/~cdm/resources/GoedelvonNeumann.pdf)<br>
[8] *The Rising Sea: Grothendieck on simplicity and generality*, C. McLarty (2003). [landsburg.com](https://www.landsburg.com/grothendieck/mclarty1.pdf)

