---
title: The Weights Kept Nothing. So I Built a Measuring Machine
date: 2026-08-05
slug: so-i-built-a-measuring-machine
description: I closed the last post with three fixes that would help more than any training run. One shipped, two died, and the week produced something better than all three.
---

The [last post](/posts/the-weights-kept-nothing/) ended with a list. I had trained a small language model on my entire knowledge base, watched it answer 0 of 131 questions correctly, and closed with three fixes that I claimed would help my setup more than any training run: an alias layer, chunk context, and a threshold that admits when the notes hold no answer. Three search problems. Not one of them a training problem.

Then I spent a week measuring all three. One shipped. Two died. And the week produced something that was not on the list at all, which turned out to be worth more than anything that was.

<figure style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 206" role="img" aria-label="Scorecard of the three fixes proposed at the end of the previous post. The alias layer is live in production and lifted the weakest category from 0.30 to 0.43. Chunk context had no effect, zero change on all six metrics. A confidence threshold has no usable cutoff, area under the curve 0.74 at a price of three to one." style="max-width: 620px; width: 100%; height: auto;">
  <text x="320" y="20" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">THREE FIXES, ONE WEEK LATER</text>
  <line x1="0" y1="34" x2="640" y2="34" stroke="var(--rule, #2c2e2d)" stroke-width="1"/>
  <circle cx="14" cy="58" r="5" fill="var(--accent, #059669)"/>
  <text x="32" y="63" text-anchor="start" font-family="var(--serif, serif)" font-size="15" fill="var(--fg, #e6e4df)">an alias layer</text>
  <text x="250" y="63" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="13.5" fill="var(--accent, #059669)">live in production</text>
  <text x="250" y="81" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12" fill="var(--fg-soft, #a3a19b)">weakest category 0.30 to 0.43</text>
  <line x1="32" y1="88" x2="640" y2="88" stroke="var(--rule, #2c2e2d)" stroke-width="1"/>
  <circle cx="14" cy="104" r="5" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-width="1.4"/>
  <text x="32" y="109" text-anchor="start" font-family="var(--serif, serif)" font-size="15" fill="var(--fg, #e6e4df)">chunk context</text>
  <text x="250" y="109" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="13.5" fill="var(--fg-soft, #a3a19b)">no effect</text>
  <text x="250" y="127" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12" fill="var(--fg-soft, #a3a19b)">0.00 change on all 6 metrics</text>
  <line x1="32" y1="134" x2="640" y2="134" stroke="var(--rule, #2c2e2d)" stroke-width="1"/>
  <circle cx="14" cy="150" r="5" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-width="1.4"/>
  <text x="32" y="155" text-anchor="start" font-family="var(--serif, serif)" font-size="15" fill="var(--fg, #e6e4df)">a confidence threshold</text>
  <text x="250" y="155" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="13.5" fill="var(--fg-soft, #a3a19b)">no cutoff exists</text>
  <text x="250" y="173" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12" fill="var(--fg-soft, #a3a19b)">AUROC 0.74, price 3 to 1</text>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">The list at the end of the last post, checked against measurements. One of the three survived contact with the test set.</figcaption>
</figure>

## The machine came before the experiments

Before touching the search, I froze a test set. 178 questions, each written against a verified source and pointing at the file that answers it, plus 19 questions my notes cannot answer at all, which measure whether the system knows what it does not know. Then I locked the file and stopped editing it.

The loop around it is unglamorous. Every night the frozen questions run against a frozen copy of the search index, the run appends one row to a history file, and a flag goes up when a number drops. Nothing about it is clever. What it changes is the kind of sentence I am allowed to say about my own system. "This feels better" is no longer available. There is a row, and the row has a number in it.

<figure style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 216" role="img" aria-label="The measuring loop. 178 frozen questions run against a frozen copy of the search index. The run appends a row to a metrics history, which raises a regression flag when a number drops. The flag feeds back into the next change, and the loop repeats every night." style="max-width: 620px; width: 100%; height: auto;">
  <defs><marker id="mm-arrow" markerWidth="9" markerHeight="9" refX="6.5" refY="3" orient="auto-start-reverse"><path d="M0,0 L6.5,3 L0,6 Z" fill="var(--fg, #e6e4df)"/></marker></defs>
  <text x="320" y="22" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">THE MEASURING MACHINE</text>
  <rect x="40" y="54" width="176" height="46" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.2"/>
  <text x="128" y="82" text-anchor="middle" font-family="var(--serif, serif)" font-size="14.5" fill="var(--fg, #e6e4df)">178 frozen questions</text>
  <rect x="424" y="54" width="176" height="46" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.2"/>
  <text x="512" y="82" text-anchor="middle" font-family="var(--serif, serif)" font-size="14.5" fill="var(--fg, #e6e4df)">frozen index copy</text>
  <rect x="424" y="140" width="176" height="46" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.2"/>
  <text x="512" y="168" text-anchor="middle" font-family="var(--serif, serif)" font-size="14.5" fill="var(--fg, #e6e4df)">metrics history</text>
  <rect x="40" y="140" width="176" height="46" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.2"/>
  <text x="128" y="168" text-anchor="middle" font-family="var(--serif, serif)" font-size="14.5" fill="var(--fg, #e6e4df)">regression flag</text>
  <line x1="216" y1="77.0" x2="418" y2="77.0" stroke="var(--fg, #e6e4df)" stroke-width="1.2" marker-end="url(#mm-arrow)"/>
  <line x1="512.0" y1="100" x2="512.0" y2="134" stroke="var(--fg, #e6e4df)" stroke-width="1.2" marker-end="url(#mm-arrow)"/>
  <line x1="424" y1="163.0" x2="222" y2="163.0" stroke="var(--fg, #e6e4df)" stroke-width="1.2" marker-end="url(#mm-arrow)"/>
  <line x1="128.0" y1="140" x2="128.0" y2="106" stroke="var(--accent, #059669)" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#mm-arrow)"/>
  <text x="320" y="67" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg-soft, #a3a19b)">every night</text>
  <text x="520" y="124" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg-soft, #a3a19b)">one row per run</text>
  <text x="320" y="153" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg-soft, #a3a19b)">when a number drops</text>
  <text x="120" y="124" text-anchor="end" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--accent, #059669)">next change</text>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">The test set is frozen. The index changes. The metrics decide whether the change lived or died.</figcaption>
</figure>

## The one that worked

The alias layer was the cheapest of the three and the only one that survived.

My knowledge base already held a knowledge graph with 94 entity aliases: nicknames mapped to people, abbreviations to concepts, project shorthand to project files. The search had never once consulted them. So I added a lookup lane. A query that matches an alias pulls the target file in as a high confidence candidate, and those hits are protected from being reranked back into obscurity.

The category the change targets went from 0.30 to 0.43 recall at five. Everything else moved by a point or two. And the mean reciprocal rank fell by two points, because forcing alias hits to the front pushes better ranked results down elsewhere. That cost is real and I kept it anyway, since the questions I actually ask are full of nicknames and abbreviations. The trade is visible, which is the entire reason for having the machine.

<figure style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 236" role="img" aria-label="Four retrieval metrics before and after adding the alias lane, measured on the same frozen index with 159 answerable questions. Alias recall at five rises from 0.30 to 0.43. Overall recall at ten rises from 0.42 to 0.44. Canonical top-five precision rises from 0.49 to 0.51. Mean reciprocal rank falls from 0.35 to 0.33." style="max-width: 620px; width: 100%; height: auto;">
  <text x="320" y="20" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">THE ALIAS LANE, MEASURED</text>
  <circle cx="262" cy="36" r="4.5" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-width="1.4"/>
  <text x="274" y="40" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg-soft, #a3a19b)">before</text>
  <circle cx="330" cy="36" r="4.5" fill="var(--accent, #059669)"/>
  <text x="342" y="40" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg-soft, #a3a19b)">after</text>
  <line x1="258" y1="204" x2="566" y2="204" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <line x1="258" y1="204" x2="258" y2="208" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="258" y="222" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">.2</text>
  <line x1="346" y1="204" x2="346" y2="208" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="346" y="222" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">.3</text>
  <line x1="434" y1="204" x2="434" y2="208" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="434" y="222" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">.4</text>
  <line x1="522" y1="204" x2="522" y2="208" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="522" y="222" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">.5</text>
  <text x="246" y="71" text-anchor="end" font-family="var(--serif, serif)" font-size="14" fill="var(--fg, #e6e4df)">alias recall@5</text>
  <line x1="346" y1="66" x2="460.4" y2="66" stroke="var(--accent, #059669)" stroke-width="2"/>
  <circle cx="346" cy="66" r="4.5" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-width="1.4"/>
  <circle cx="460.4" cy="66" r="4.5" fill="var(--accent, #059669)"/>
  <text x="471.4" y="70" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12" fill="var(--fg, #e6e4df)">0.43</text>
  <text x="246" y="105" text-anchor="end" font-family="var(--serif, serif)" font-size="14" fill="var(--fg, #e6e4df)">recall@10, all questions</text>
  <line x1="451.6" y1="100" x2="469.2" y2="100" stroke="var(--accent, #059669)" stroke-width="2"/>
  <circle cx="451.6" cy="100" r="4.5" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-width="1.4"/>
  <circle cx="469.2" cy="100" r="4.5" fill="var(--accent, #059669)"/>
  <text x="480.2" y="104" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12" fill="var(--fg, #e6e4df)">0.44</text>
  <text x="246" y="139" text-anchor="end" font-family="var(--serif, serif)" font-size="14" fill="var(--fg, #e6e4df)">top-5 precision, canonical</text>
  <line x1="513.2" y1="134" x2="530.8" y2="134" stroke="var(--accent, #059669)" stroke-width="2"/>
  <circle cx="513.2" cy="134" r="4.5" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-width="1.4"/>
  <circle cx="530.8" cy="134" r="4.5" fill="var(--accent, #059669)"/>
  <text x="541.8" y="138" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12" fill="var(--fg, #e6e4df)">0.51</text>
  <text x="246" y="173" text-anchor="end" font-family="var(--serif, serif)" font-size="14" fill="var(--fg, #e6e4df)">mean reciprocal rank</text>
  <line x1="390" y1="168" x2="372.4" y2="168" stroke="#e05252" stroke-width="2"/>
  <circle cx="390" cy="168" r="4.5" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-width="1.4"/>
  <circle cx="372.4" cy="168" r="4.5" fill="#e05252"/>
  <text x="361.4" y="172" text-anchor="end" font-family="var(--sans, sans-serif)" font-size="12" fill="var(--fg, #e6e4df)">0.33</text>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Same frozen index, same 159 answerable questions, before and after the alias lane. The category it targets gains 13 points. The mean rank pays 2 for it.</figcaption>
</figure>

None of that was new knowledge. The graph had been sitting in the same repository as the search, 94 rows deep, for months. All I did was connect two things I already owned.

## The two that died

Chunk context was the fix I felt most confident about. Anthropic's recipe puts a short model-written description in front of every chunk before embedding it, and they measured 49 percent fewer retrieval failures with it [2]. I built it on a copy of the index, re-embedded everything, and ran the test set against it.

Exactly zero change. Not small, not within noise. All six metrics identical, all 178 top scores identical, and I verified byte for byte that the run really had used the enriched copy, because a null result that clean is usually a plumbing bug. An independent replication explains the conditions: the effect concentrates at low k and depends on chunk size [3]. My chunks are large and my cross-encoder decides the ranking, so the embedding vector barely gets a vote. The recipe is real. It has nothing to grip in my setup.

The threshold died differently. The idea was a score below which the system says "no confident answer" instead of handing over its best five guesses. I measured the separation between answerable and unanswerable questions and got an area under the curve of 0.74, which sounds respectable and is useless in practice. There is no cutoff. At every setting, each hallucination I catch costs three real answers. Meanwhile the models handle this fine without a threshold: even the failed fine-tune declined 10 of its 19 unanswerable questions correctly. The practitioner literature calls global score thresholds folk defaults and points at a reranker with an explicit null class instead [1].

## The rule I could not measure my way around

One more thing I tested, out of curiosity rather than off the list: the rule of thumb that says if your knowledge fits in 200k tokens, skip the retrieval infrastructure and put everything in the prompt [6]. The source files behind my test set need 418k. Given a 117k snapshot of them, the model answered 4 of 5 questions whose sources made the cut, correctly declined the ones it could not see, and hallucinated once with the answer sitting right there in context.

The rule holds. My corpus is above the line. Retrieval stays.

## What was not on the list

The thing worth more than any of the three fixes is the loop itself, and what became possible once measuring was routine.

Every night an agent now reads what changed in my knowledge base since its last run, the actual git diff, and distills it into curated insight files, clearly marked as unreviewed. The labs call this sleep-time compute [4] or dreaming [5]: the system thinks during downtime and turns raw episodes into something durable. I would not have trusted myself to build that in March. I trust it now, because if it quietly makes the search worse, a row in a history file will tell me by morning.

## Negative results are infrastructure

In a system you measure nightly, a negative result is not a dead end, it is calibration. I know what training cannot do here, what a score threshold cannot do, what chunk context cannot do in this setup, and where the 200k rule stops applying. The list of things that do not work is the map of the terrain. Without it I would still be shipping changes because they felt right.

The weights kept nothing. The measuring machine keeps everything.

*Sources:*<br>
[1] *The retrieval emptiness problem*, T. Pan (2026). [tianpan.co](https://tianpan.co/blog/2026-04-16-rag-retrieval-abstention-empty-corpus)<br>
[2] *Introducing contextual retrieval*, Anthropic (2024). [anthropic.com/engineering](https://www.anthropic.com/engineering/contextual-retrieval)<br>
[3] *Lessons from testing contextual retrieval on multiple datasets*, Datapizza (2026). [datapizza.tech](https://datapizza.tech/en/blog/lessons-from-testing-contextual-retrieval-on-multiple-datasets)<br>
[4] *Sleep-time compute: beyond inference scaling at test-time*, Letta and UC Berkeley (2025). [arxiv.org](https://arxiv.org/abs/2504.13171)<br>
[5] *Dreaming: better memory for ChatGPT*, OpenAI (2026). [openai.com](https://openai.com/index/chatgpt-memory-dreaming/)<br>
[6] *RAG vs fine-tuning in 2026*, U. Malik (2026). [umesh-malik.com](https://umesh-malik.com/blog/rag-vs-fine-tuning-llms-2026)
