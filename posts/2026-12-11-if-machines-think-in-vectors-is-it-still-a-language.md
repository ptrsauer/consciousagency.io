---
title: If Machines Think in Vectors, Is It Still a Language?
date: 2026-12-11
slug: if-machines-think-in-vectors-is-it-still-a-language
description: Ted Chiang imagined scientists reduced to interpreting what metahumans publish. If machine thought is a language, it has structure. Whether structure means we can read it is another matter.
series: The Unfolded Universe
order: 15
builds_on: 7
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

In June 2000 Nature printed a page of fiction by Ted Chiang. It imagines a time when "the frontiers of scientific inquiry have moved beyond the comprehensibility of humans". The metahumans who do the science publish their findings only by "digital neural transfer", and what is left for human scientists is "hermeneutics: interpreting the scientific work of metahumans" [1].

I read it again in December 2026, three weeks after a proof of the Riemann Hypothesis appeared that two proof checkers accept and no human understands [2,3]. The metahumans, it seemed to me, are simply AI systems. And my first thought was a hopeful one: however strange their communication is, it is a language. A language has structure, and what has structure can in principle be translated.

## Neuralese

The inner traffic of machine systems has had a name since at least 2017, when a paper on translating the messages of cooperating agents spoke of "an artificial language we might call 'neuralese'" [4]. The messages are vectors of numbers. Since then systems have been built that skip words even when reasoning alone. One feeds the model's internal state straight back in as the next input, so that it can "reason in an unrestricted latent space instead of using natural language"; such a state "can encode multiple alternative next reasoning steps" at once [5]. No sentence does that.

Does the reasoning that models write out in words help? Less than it seems. A study of two reasoning models planted hints in their tasks and checked whether the written reasoning admitted to using them. The models "often verbalize it less than 20% of the time" [6]. (It is a vendor study of two models.) The text a model shows is a report, and reports can be incomplete.

So I have to weaken my hopeful thought. Structure makes translation possible in principle. It does not make it faithful, and it does not make the result climbable for a human. Translatable and understandable are different properties.

## Telepathy

Between machines the prospects are better. Two copies of one model can exchange internal states directly. Different models need a mapping between their internal coordinate systems, and there is an argument that such mappings get easier as models grow: the Platonic Representation Hypothesis holds that "representations in AI models, particularly deep networks, are converging" [7]. How much of that survives careful measurement is disputed. One re-analysis finds that the convergence "largely disappears after calibration" and that only local neighbourhood relations remain shared [8]; a reply from 2026 disagrees [9]. I would not build on it yet.

For humans the equivalent is the brain interface. A speech prosthesis has decoded attempted speech "at 62 words per minute" in a person with ALS [10]. In another experiment, "five groups, each with three human subjects" solved a simple game through a direct brain-to-brain link, "with an average accuracy of 81.25%" [11]. These are real and they are early. Every brain has its own code, so what such a link offers for now is a fast interpreter, and anything that writes into a brain is also an attack surface. I said so myself a few weeks before the conversation this essay comes from, and I have not changed my mind.

## Stop reading along

Safety research has treated neuralese mostly as a threat: if models stop thinking in words, we can no longer read along. I think reading along was never going to scale. A method that depends on humans following the machine's thoughts caps the machine at the level of the smartest safety researchers, and that is too low for what we want these systems to do.

The alternative is to check what comes out. A position paper from 2024 with authors including Yoshua Bengio and Stuart Russell describes the pieces: "a world model (which provides a mathematical description of how the AI system affects the outside world), a safety specification (which is a mathematical description of what effects are acceptable), and a verifier (which provides an auditable proof certificate that the AI satisfies the safety specification relative to the world model)" [12].

Mathematics with a proof checker is the cleanest existing case of this arrangement. Inside it a model may think in whatever it likes, as fast as it likes. A wrong proof harms nobody, because the kernel rejects it. The Riemann certificate is what it looks like when it works: nobody could follow the search, and nobody had to.

Chiang's scientists read the metahumans' papers. In a proven playground we would read less and check more, and the check is only as good as the world model it runs against. Even where it holds, something goes missing. If two machines settle a matter in a language without words and the result passes the check, has anything been said to us?

*Sources:*<br>
[1] *Catching crumbs from the table*, T. Chiang (2000). [nature.com](https://www.nature.com/articles/35014679)<br>
[2] *Verification files for the Lean proof of the Riemann Hypothesis*, A. Sutherland (2026). [math.mit.edu](https://math.mit.edu/~drew/grh/)<br>
[3] *'The sacred object in mathematics': The Riemann hypothesis, AI and a proof no human can read*, phys.org (2026). [phys.org](https://phys.org/news/2026-11-sacred-mathematics-riemann-hypothesis-ai.html)<br>
[4] *Translating Neuralese*, J. Andreas, A. Dragan, D. Klein (2017). [arxiv.org](https://arxiv.org/abs/1704.06960)<br>
[5] *Training Large Language Models to Reason in a Continuous Latent Space*, S. Hao et al. (2024). [arxiv.org](https://arxiv.org/abs/2412.06769)<br>
[6] *Reasoning Models Don't Always Say What They Think*, Y. Chen et al. (2025). [arxiv.org](https://arxiv.org/abs/2505.05410)<br>
[7] *The Platonic Representation Hypothesis*, M. Huh et al. (2024). [arxiv.org](https://arxiv.org/abs/2405.07987)<br>
[8] *Revisiting the Platonic Representation Hypothesis: An Aristotelian View*, F. Gröger, S. Wen, M. Brbić (2026). [arxiv.org](https://arxiv.org/abs/2602.14486)<br>
[9] *What Converges in the Platonic Representation Hypothesis? Structure over Geometry*, You et al. (2026). [arxiv.org](https://arxiv.org/abs/2609.27252)<br>
[10] *A high-performance speech neuroprosthesis*, F. R. Willett et al. (2023). [nature.com](https://www.nature.com/articles/s41586-023-06377-x)<br>
[11] *BrainNet: A Multi-Person Brain-to-Brain Interface for Direct Collaboration Between Brains*, L. Jiang et al. (2019). [nature.com](https://www.nature.com/articles/s41598-019-41895-7)<br>
[12] *Towards Guaranteed Safe AI*, D. Dalrymple et al. (2024). [arxiv.org](https://arxiv.org/abs/2405.06624)

