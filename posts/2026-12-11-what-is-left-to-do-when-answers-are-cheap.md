---
title: What Is Left to Do When Answers Are Cheap?
date: 2026-12-11
slug: what-is-left-to-do-when-answers-are-cheap
description: When proofs are abundant the scarce thing is a question worth proving. Asking is a skill, curiosity is its engine, and mathematics may be about to get more participants, not fewer.
series: The Unfolded Universe
order: 22
builds_on: 3, 18, 19
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

A proof of the Riemann Hypothesis that nobody understands [1] is the clearest sign so far that answers are getting cheap. Terence Tao calls it the passage "from an era of proof scarcity to an era of proof abundance" [2]. When something becomes abundant, value moves to whatever is still scarce next to it. After two afternoons of thinking this through, my answer for mathematics, and I suspect for a good deal else, is the question worth answering.

## Two curiosities

The people I see getting the most out of AI systems today are the ones who can ask, and then ask again about the answer. That is a skill, and it has little to do with knowing the field.

What I find more exciting is which questions the machines will ask. There is a small working example. An agent called Minimo "jointly learns to pose challenging problems for itself (conjecturing) and solve them (theorem proving)", and bootstraps "from only the axioms" in 3 domains: propositional logic, arithmetic and group theory [3]. Its questions are chosen to be hard for itself and still provable. In Jürgen Schmidhuber's terms it asks whatever promises the most learning progress relative to what it already knows [4].

Relative to what it knows, and there lies the gap. A machine asks what moves the machine forward. People ask what means something to them. Nothing guarantees that the two sets of questions overlap, and how to couple them is the most open problem I came across in [this whole series](/series/the-unfolded-universe/). The shortest formula I have for the hoped-for relation is: foreign in understanding, connected in asking.

## A noticed gap

Asking runs on curiosity, and people differ in how much of it they have: how soon they give up, how soon they stop caring, how much it means to them. Some of that is temperament. I doubt all of it is.

George Loewenstein described curiosity in 1994 as "a form of cognitively induced deprivation that arises from the perception of a gap in knowledge or understanding" [5]. A gap has to be noticed, and it has to look closable. That is Schmidhuber's learning curve from the inside: what is fully known does not pull, and neither does what is hopelessly far. Teaching, on this view, is the craft of opening gaps of the right size. A patient machine that knows what you already know can do that for one person at a time. Schools that mostly teach answers would then be teaching the cheap part.

## More mathematicians

The 25 Fields medalists who warned in September 2026 about AI in mathematics feared that "the mass production at faster and faster pace of 'true/false' statements could destroy fertile ground instead of breathing life into new ideas" [6]. I take the worry seriously for the profession. For mathematics as something people do, I expect the opposite, and I am my own data point of one: it is years since I thought as hard about mathematics as on those two December afternoons.

The mechanism is the one that opened up programming. People who cannot write a compiler now build software by describing what they want. Tao sketched the mathematical version back in 2014: "One day we may actually write our papers not in LaTeX, but in some language which some smart software will convert to a formal language, and every so often you'll get a compilation error" [7]. Mathematics is better placed than software here, because a proof checker tests every step, where a test suite samples. The weak spot is the same as in software, the statement of what you wanted: of 227 university-level statements translated into Lean by the best current tool, 87.2 percent compiled and 57.7 percent were judged faithful [8].

So I expect mathematicians, as a group, to move toward two roles: those who ask, and those who translate between what the machines found and what people can climb. How anyone trains for the second role without having done years of proofs by hand, I don't know.

## For its own sake

Chess went through all of this first. In May 1997 Deep Blue "became the first computer system to defeat a reigning world chess champion in a match under standard tournament controls" [9]. In 2026 one chess site alone reports more than 267 million members [10]. People did not stop playing a game because a machine plays it better. They play it because it is a good way to spend an evening, and they use the machines as trainers.

For me the order is fun first. Fun makes me curious, curiosity produces questions, questions lead to understanding, and understanding is fun again. The loop needs no reward from outside, which is lucky, because mathematics never paid much of one. Michael Harris describes the economy mathematicians actually live in: "Mathematics functions as a gift economy: We contribute our work freely on the assumption that it helps to construct the community." His worry is an industry that centers isolated results and thereby "decenters understanding" [11]. Charles Stross imagined the cheerful version in *Accelerando*, whose hero is "on the road again, making strangers rich" and "trades ideas for kudos" [12]. If proofs become free, a gift economy of questions and explanations looks to me like a plausible successor, and chess suggests that people would turn up for it.

John Maynard Keynes saw the general form of the question in 1930. Once the economic problem is solved, he wrote, man faces "his real, his permanent problem", which includes "how to occupy the leisure, which science and compound interest will have won for him, to live wisely and agreeably and well" [13]. Doing mathematics because it is a pleasure seems to me a fair candidate, and so does asking questions nobody needs answered.

What is left, then, is asking. Nobody will need my questions either, since a machine can produce those too. Which ones would I ask anyway?

*Sources:*<br>
[1] *'The sacred object in mathematics': The Riemann hypothesis, AI and a proof no human can read*, phys.org (2026). [phys.org](https://phys.org/news/2026-11-sacred-mathematics-riemann-hypothesis-ai.html)<br>
[2] *Mathematics in the age of AI*, T. Tao, ICM slides (2026). [teorth.github.io](https://teorth.github.io/tao-web/slides/age-of-ai-icm-2026.pdf)<br>
[3] *Learning Formal Mathematics From Intrinsic Motivation*, G. Poesia et al. (2024). [arxiv.org](https://arxiv.org/abs/2407.00695)<br>
[4] *Driven by Compression Progress*, J. Schmidhuber (2009). [arxiv.org](https://arxiv.org/abs/0812.4360)<br>
[5] *The psychology of curiosity: A review and reinterpretation*, G. Loewenstein (1994). [doi.org](https://doi.org/10.1037/0033-2909.116.1.75)<br>
[6] *A severe misalignment of AI in mathematics*, statement by 25 Fields medalists (2026). [terrytao.wordpress.com](https://terrytao.wordpress.com/2026/09/11/a-severe-misalignment-of-ai-in-mathematics/)<br>
[7] *How Terry Tao Became an Evangelist for AI in Math*, Quanta Magazine (2026). [quantamagazine.org](https://www.quantamagazine.org/how-terry-tao-became-an-evangelist-for-ai-in-math-20260608/)<br>
[8] *Beyond Compilation: Evaluating Faithful Natural-Language-to-Lean Statement Formalization*, K. Zhang et al. (2026). [arxiv.org](https://arxiv.org/abs/2606.31002)<br>
[9] *Deep Blue*, IBM. [ibm.com](https://www.ibm.com/history/deep-blue)<br>
[10] *Chess.com Quarterly Report Q2 2026*, Chess.com (2026). [chess.com](https://www.chess.com/board-reports/2026-q2)<br>
[11] *Mathematics as gift economy*, M. Harris, Silicon Reckoner (2026). [siliconreckoner.substack.com](https://siliconreckoner.substack.com/p/mathematics-as-gift-economy)<br>
[12] *Accelerando*, C. Stross (2005). [antipope.org](https://www.antipope.org/charlie/blog-static/fiction/accelerando/accelerando.html)<br>
[13] *Economic Possibilities for our Grandchildren*, J. M. Keynes (1930). [econ.yale.edu](http://www.econ.yale.edu/smith/econ116a/keynes1.pdf)

