---
title: Who Names What the Machines Find?
date: 2026-12-11
slug: who-names-what-the-machines-find
description: A machine that condenses proofs invents concepts and calls them fn_42. Whether anyone can use them afterwards turns out to depend on the name.
series: The Unfolded Universe
order: 8
builds_on: 5, 7
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

In 1865 Rudolf Clausius had a quantity and no name for it. He considered calling it the Verwandlungsinhalt of a body, its transformation content, and decided against a German word: names for quantities this important should come from the old languages, so that every modern language can use them unchanged. He took the Greek τροπή, transformation. Then he did something deliberate with the sound. He formed the word entropy to be as similar as possible to the word energy, because the two quantities are so closely related in their physical meaning that a certain likeness in their names seemed useful to him [1].

That is one paragraph in a paper on heat, and it contains a naming policy: roots that travel between languages, and similar sound where the meaning is related. The word is still in use 161 years later.

Machines that condense proofs have the same problem and no Clausius. Condensing means finding a definition that makes many proofs shorter ([part 4](/posts/is-a-shorter-proof-new-knowledge/)). The definition needs an identifier, and for the kernel any unique string will do.

## Three layers

I started [this series](/series/the-unfolded-universe/) with 2 layers in mind, the unfolded universe and what we make of it. I now count 3.

<figure id="fig-layers" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 262" role="img" aria-label="Schematic of three stacked layers. Bottom, widest: the unfolded universe, everything checked. Middle: condensed along the machine's questions, with names like fn_42. Top, narrowest: a catalogue along our questions, with names people can say. Condensing leads from the bottom to the middle layer, naming and translating from the middle to the top." style="max-width: 620px; width: 100%; height: auto;">
<g font-family="var(--sans, sans-serif)" fill="var(--fg, #111)">
  <text x="320" y="20" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)" letter-spacing="2">THREE LAYERS</text>
  <rect x="170" y="44" width="300" height="46" fill="none" stroke="var(--accent, #059669)" stroke-width="1.5"/>
  <text x="320" y="64" text-anchor="middle" font-family="var(--serif, serif)" font-size="14">catalogue along our questions</text>
  <text x="320" y="81" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">concepts a person can hold, names a person can say</text>
  <rect x="105" y="118" width="430" height="46" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1"/>
  <text x="320" y="138" text-anchor="middle" font-family="var(--serif, serif)" font-size="14">condensed along the machine's questions</text>
  <text x="320" y="155" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">abstractions that shorten its own proofs: fn_42</text>
  <rect x="40" y="192" width="560" height="46" fill="none" stroke="var(--fg-soft, #4a4a44)" stroke-width="1"/>
  <text x="320" y="212" text-anchor="middle" font-family="var(--serif, serif)" font-size="14">unfolded: everything checked</text>
  <text x="320" y="229" text-anchor="middle" font-size="11" fill="var(--fg-soft, #4a4a44)">true, and mostly of no interest to anyone</text>
  <text x="320" y="108" text-anchor="middle" font-size="11" fill="var(--accent, #059669)">↑ naming, translating</text>
  <text x="320" y="182" text-anchor="middle" font-size="11" fill="var(--accent, #059669)">↑ condensing</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Schematic. The kernel guards the bottom layer. Nothing comparable guards the step to the top layer, where a name is a claim about a concept.</figcaption>
</figure>

At the bottom lies everything that has been checked, most of it of no interest to anyone. In the middle is what the machine has condensed for itself: abstractions that shorten its own proofs, picked by its own learning curve, in whatever order suits its own compressor. On top is a catalogue arranged along our questions, with concepts a person can hold in a handful of chunks ([part 6](/posts/how-tall-can-a-step-be/)) and words a person can say. I had filed the way from the middle layer to the top under translation without looking at it closely. A large part of it is naming.

## fn_42

LILO, a system published in 2024, tested this step. It writes programs, compresses recurring pieces into a library of reusable functions, and then asks a language model to give each new function a name and a short description. The compression step leaves functions called things like fn_42. The authors report what happened when a model was handed that library as it was: "naively providing a LLM with Stitch abstractions measurably degraded its ability to solve tasks" [2].

Renaming fn_42 to vowel_regex and documenting it repaired part of the damage. In the paper's ablation, run without the system's search component, the share of solved tasks in a text-pattern domain rose from 53.20 to 62.93 percent once the functions had names. In a scene-reasoning domain it rose from 85.76 to 88.03, which is inside the spread of the 3 runs, and in a drawing domain it stayed at 21.02. Both named variants still solved fewer tasks than the same model with no library at all (76.13 and 88.67). Only the full system, with search, came out ahead in the text domain, at 77.07 [2].

The reader in this experiment was a machine, and even for a machine an abstraction without a name was worse than no abstraction. A name is a guess about what a thing is for, and any reader needs that guess, slow or fast.

In the drawing domain the naming went wrong at least once. The system renamed fn_34 to double_length_loop_move_rotate and described it as doubling a length in every pass through a loop. In the code the length stays constant [2]. The name is catchy and it is wrong, and no proof checker would ever notice, because names are not among the things a kernel checks. (This is also the domain that gained nothing from naming. Whether the 2 facts are connected, I don't know.)

## A grammar for names

Other fields have solved the practical side. The World Health Organization assigns the generic names of drugs, and its guidance describes the scheme in one sentence: "Usually, an INN consists of a random, fantasy prefix and a common stem" [3]. The stem carries the family. Atorvastatin and simvastatin share -vastatin, and a pharmacist who meets a new name with that ending knows roughly what the substance does before reading a line about it. Chemistry does the same for new elements, whose names end in -ium, -ine or -on depending on their group in the periodic table [4]. Tennessine and oganesson tell you their column.

Mathematics mostly went another way and names things after people. A Frobenius algebra tells you who, and nothing about what. Mathlib, the library behind the Riemann certificate, does have a convention for the names of theorems: "Often the name of theorem simply describes the conclusion", which yields names like mul_comm and add_le_add_left [5]. That is a grammar for the shape of a statement. What a concept is good for is outside its scope.

My proposal is a sketch and I have not tested it. Concepts found by machines should get their names from a small grammar of the pharmaceutical kind: stems that say which family a concept belongs to, Clausius's rule that related things sound related, and words that can be pronounced and that wake an image. One rule I added after trying it: a new word should be far enough from existing words that a speech recogniser does not turn it into one of them. (In a small test with cloned voices in 4 languages my candidate Distillor came back as distiller.) A good name is a very short explanation, the first rung of the ladder from [part 7](/posts/what-do-you-tell-someone-who-cannot-climb-yet/). The wish for new words is not only mine. In 2025 a group of researchers argued that understanding AI systems will need new words in both directions: for machine concepts that we lack, and for human concepts that we want the machine to have [6].

If the machine names its own concepts for us, it has to predict which image a word wakes in a human head, and that makes it the human simulator of [part 7](/posts/what-do-you-tell-someone-who-cannot-climb-yet/), with fn_34 as the warning. If we do the naming, we have to understand the concept first, and understanding is the slow part. In both cases the name is a claim about the concept, and it is the one claim in the whole chain that has no kernel behind it. What would we have to be able to check in order to know that a name fits?

*Sources:*<br>
[1] *Ueber verschiedene für die Anwendung bequeme Formen der Hauptgleichungen der mechanischen Wärmetheorie*, R. Clausius, Annalen der Physik 125 (1865), p. 390. [web.lemoyne.edu](https://web.lemoyne.edu/GIUNTA/Clausius1865.pdf)<br>
[2] *LILO: Learning Interpretable Libraries by Compressing and Documenting Code*, G. Grand et al., ICLR (2024). [arxiv.org](https://arxiv.org/abs/2310.19791)<br>
[3] *Guidance on the Use of International Nonproprietary Names (INNs) for Pharmaceutical Substances*, World Health Organization (2017). [cdn.who.int](https://cdn.who.int/media/docs/default-source/international-nonproprietary-names-%28inn%29/who-pharm-s-nom-1570.pdf)<br>
[4] *How to name new chemical elements*, IUPAC Recommendations (2016). [iupac.org](https://iupac.org/recommendation/how-to-name-new-chemical-elements/)<br>
[5] *Mathlib naming conventions*, Lean community. [mathlib.org](https://mathlib.org/contribute/naming.html)<br>
[6] *We Can't Understand AI Using our Existing Vocabulary*, J. Hewitt, R. Geirhos, B. Kim (2025). [arxiv.org](https://arxiv.org/abs/2502.07586)

