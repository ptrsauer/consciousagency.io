---
title: What Is the Floor Under a Proven Sandbox?
date: 2026-12-11
slug: what-is-the-floor-under-a-proven-sandbox
description: A proven sandbox needs a proven kernel, a proven compiler and proven hardware. Each proof ends in assumptions about the layer below, and the last layer is the physical world.
series: The Unfolded Universe
order: 16
builds_on: 15
---

*[The Unfolded Universe](/series/the-unfolded-universe/) is a series of 23 short essays on what mathematics becomes when machines prove more than anyone can read. The occasion: in November 2026 a proof of the Riemann Hypothesis, the most famous open question about the prime numbers, was announced. It is written in Lean, a language in which a small program, the kernel, checks every step of a proof. Two independently written kernels accepted it, and no human has understood it yet. Each part stands on its own; read in order, they form a staircase.*

Suppose we want strong AI systems to work on problems without supervising every thought. One proposal is a sandbox with guarantees: inside, the system does what it likes, and only results that pass a formal check get out. Mathematics already works this way. The proof of the Riemann Hypothesis announced in November 2026 was found by a process nobody could follow and accepted because two proof checkers said yes [1].

For anything that touches the physical world the sandbox has to be built, and my first reaction was an engineer's: then it has to stand on a proven operating system kernel, and that probably needs proven hardware underneath. I went and looked at how far down the proofs go.

## The kernel

The best-known proven kernel is seL4. Its authors reported in 2009 what they believed was "the first formal proof of functional correctness of a complete, general-purpose operating-system kernel": 8,700 lines of C and 600 of assembler. The sentence I find most useful in the paper is the one that lists what was left out: "We assume the correctness of the compiler, assembly code, boot code, management of caches, and the hardware; we prove everything else." [2]

The list has changed since. On some processor architectures the compiler no longer has to be trusted, because the binary itself is verified. Hardware is still assumed to work as its formal model predicts. And the project's own page is blunt about what the model omits: "The assumption is that the binary-level model of the hardware captures all relevant information channels. We know this not to be the case." [3]

Proof has paid off in the field all the same. In a DARPA program a team of professional attackers had in 2013 taken over an unmanned helicopter to the point where they could have crashed it. Against a rebuilt version on seL4, with full access to the code and root on one of its virtual machines, the outcome according to the developers was: "The attack compromised some subsystems but could not affect the safe operation of the aircraft." [4]

## The channel nobody modelled

In January 2018 the Spectre papers showed what a missing channel costs. Processors execute instructions speculatively, ahead of time, and discard the results if the guess was wrong. The discarded work leaves traces in the timing of later operations. Those traces can leak secrets, and the authors showed that this breaks "the security assumptions underpinning numerous software security mechanisms, including operating system process separation" [5]. The protections had been reasoned about in a model of the processor that had no notion of time. Proofs about that model stayed valid, and they were proofs about something slightly different from the machine.

What happened next encourages me: the gap was observed and it went into the model. The Spectre authors called for instruction set specifications that say "what computation state CPU implementations are (and are not) permitted to leak" [5]. A group around the seL4 designers argued that "OSes must provide time protection in addition to the established memory protection" and built it into the kernel [6]. The loop of measuring and correcting closed a gap between model and world. It could do so because the gap had announced itself, in this case through people who went looking for it. Attackers run the same loop.

Even the checker at the very bottom is software. A soundness bug in the Lean kernel was reported in the summer of 2026 and fixed an hour later; "an implementation bug, not a hole in Lean's meta-theory", wrote Leonardo de Moura [7].

## The two gaps

So the floor is a stack of proofs, each resting on assumptions about the next layer down, and the seL4 team says where that ends: "there will always be some bottom level of assumptions about the physical world left and these assumptions have to be validated by other means" [3].

Two gaps remain in any such construction. The first is between the model and the world, and Spectre is its case study. The second is between what was written down and what was meant. It is the less dramatic of the two, and I suspect it is the larger. When the best current tool turned 227 university-level mathematical statements into Lean, 87.2 percent compiled and 57.7 percent were judged faithful to the original [8]. A sandbox specification is harder to get right than a textbook theorem. Everything hangs on whether what should happen is what was formulated.

There is a third thing, and it worried me most in the conversation behind this essay: results that leave the sandbox without a proof. Suppose a system inside finds a fast method for factoring large numbers. Much of today's encryption rests on the unproved assumption that no such method exists. My first defence was that in a constructive setting the method and its proof are one object, so nothing unproven could come out. That is true for proofs. An algorithm does not have to be proved to work. You run it, and it either factors the number or it does not.

A sandbox therefore checks what we thought to specify, on a model we believe matches the machine. That is a great deal, and much more than reading along. Both gaps have the same shape: something we did not think of. Who is in a position to notice the channel nobody modelled before the wrong party does?

*Sources:*<br>
[1] *Verification files for the Lean proof of the Riemann Hypothesis*, A. Sutherland (2026). [math.mit.edu](https://math.mit.edu/~drew/grh/)<br>
[2] *seL4: Formal Verification of an OS Kernel*, G. Klein et al. (2009). [sigops.org](https://www.sigops.org/s/conferences/sosp/2009/papers/klein-sosp09.pdf)<br>
[3] *What the Proofs Assume*, seL4 Foundation. [sel4.systems](https://sel4.systems/Verification/assumptions.html)<br>
[4] *Formally verified software in the real world*, G. Klein et al. (2018). [cacm.acm.org](https://cacm.acm.org/research/formally-verified-software-in-the-real-world/)<br>
[5] *Spectre Attacks: Exploiting Speculative Execution*, P. Kocher et al. (2019). [arxiv.org](https://arxiv.org/abs/1801.01203)<br>
[6] *Time Protection: the Missing OS Abstraction*, Q. Ge, Y. Yarom, T. Chothia, G. Heiser (2019). [arxiv.org](https://arxiv.org/abs/1810.05345)<br>
[7] *Postmortem for Kernel Soundness Bug #14576*, L. de Moura (2026). [leodemoura.github.io](https://leodemoura.github.io/blog/2026-8-1-postmortem-for-kernel-soundness-bug-14576/)<br>
[8] *Beyond Compilation: Evaluating Faithful Natural-Language-to-Lean Statement Formalization*, K. Zhang et al. (2026). [arxiv.org](https://arxiv.org/abs/2606.31002)

