---
title: The Orchestrator's Tax, Measured
date: 2026-12-11
slug: orchestrators-tax-measured
description: Garg called it a belief. I profiled my own agent setup for seven weeks and found two levers on the same bill: delegation cuts the tokens, compaction cuts how often they are re-read, and each eats into the other's saving.
---

In July, Rahul Garg described a status check that went wrong. He asked his main coding agent how a background agent was doing, and it pulled the background agent's full raw transcript into the main thread, tens of thousands of tokens of JSONL. His conclusion: subagents exist to protect the orchestrator's working memory, not to save time. Then he adds, to his credit, "That's a belief, though, not a measurement." [1]

In November the Thoughtworks Radar put the technique in Trial, its ring for things worth trying on real projects, for the same reason. Its benefit "hasn't been measured systematically", and teams should "use context profiling to check whether the orchestrator's context actually shrinks" [2].

I have been running that profiling on my own setup since October: one person, one home machine, Opus 5.5 in the main Claude Code session and Haiku 5.5 helpers. I pay a flat subscription, so every dollar figure below is what the same tokens would cost at Anthropic's API list prices [4]. Delegation turned out to be one of two levers on the same bill, and their savings do not add up.

## Tokens times k

A token that lands in the main context is not paid for once. The model has no memory between calls, so every call sends the whole conversation again. The prompt cache makes that affordable: the first call writes the token into the cache, every later call reads it back at a fraction of the price, until the session ends or compacts (replaces the conversation so far with a short summary). I call the number of calls a token rides along in the re-read multiplier, k.

Over two days in October I measured k for 2,405 tool outputs across 92 sessions, a tool output being whatever a command, a file read, a search or a screenshot returns into the conversation. Counted per output, the median was 27: the typical output rode along in 27 calls. A tenth of them, though, stayed for 348 calls or more, mostly in long sessions, and the bill is paid per token, so those long stayers count with every token they hold. Averaged per token, each weighted by how many calls it stayed for, k was 57, and that is the number that sets the cost. In my voice session, a Claude Code session I talk to and that runs for days, it was 339.

Writing a token into the cache for an hour (the other option is five minutes) costs $8 per million, twice the normal input price, and every read after that $0.20. A token with k of 57 is written once and read 56 more times, $8 + 56 × $0.20 = $19.20 per million over its life; one in the voice session costs $75.60. A Haiku subagent that reads the same token once writes it into its own cache and is done: 13 cents per million for five minutes, 20 for an hour. Its brief and summary come on top. The $4 per million on Opus's price list, input read once without a cache, describes neither case.

<figure style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 254" role="img" aria-label="Lifetime cost of one million tokens. Read once by a Haiku subagent: 13 to 20 cents. Opus list price for input read once: 4 dollars. In the main context, written once and read again on every later call: 27 calls (median output) cost 13.20 dollars, 57 calls (average per token) 19.20 dollars, 339 calls in the voice session 75.60 dollars." style="max-width: 620px; width: 100%; height: auto;">
  <text x="320" y="20" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">WHAT ONE MILLION TOKENS COST OVER THEIR LIFE</text>
  <text x="250" y="55" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">Haiku subagent, read once</text>
  <rect x="262" y="43" width="1.5" height="14" fill="var(--fg-soft, #a3a19b)"/>
  <text x="271.5" y="55" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">$0.13 to $0.20</text>
  <text x="250" y="89" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">Opus list price, read once</text>
  <rect x="262" y="77" width="14.9" height="14" fill="var(--fg-soft, #a3a19b)"/>
  <text x="284.9" y="89" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">$4.00</text>
  <text x="250" y="123" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">main context, 27 calls (median output)</text>
  <rect x="262" y="111" width="49.2" height="14" fill="var(--accent, #059669)"/>
  <text x="319.17" y="123" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">$13.20</text>
  <text x="250" y="157" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">57 calls (average per token)</text>
  <rect x="262" y="145" width="71.5" height="14" fill="var(--accent, #059669)"/>
  <text x="341.52" y="157" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">$19.20</text>
  <text x="250" y="191" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">339 calls (voice session)</text>
  <rect x="262" y="179" width="281.6" height="14" fill="var(--accent, #059669)"/>
  <text x="551.61" y="191" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">$75.60</text>
  <line x1="262" y1="212" x2="560" y2="212" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <line x1="262.0" y1="212" x2="262.0" y2="216" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="262" y="230" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$0</text>
  <line x1="336.5" y1="212" x2="336.5" y2="216" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="336.5" y="230" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$20</text>
  <line x1="411.0" y1="212" x2="411.0" y2="216" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="411" y="230" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$40</text>
  <line x1="485.5" y1="212" x2="485.5" y2="216" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="485.5" y="230" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$60</text>
  <line x1="560.0" y1="212" x2="560.0" y2="216" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="560" y="230" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$80</text>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Opus 5.5 list prices: $8 per million to write a token into a one-hour cache, $0.20 for every later call that reads it again. The call counts (k) are measured, not assumed.</figcaption>
</figure>

What tool output costs me is therefore a product: the tokens that land in the main context, times a lifetime price that k sets. Delegation works on the first factor. A helper (a subagent with its own, separate context) reads the raw output there and sends back only a summary. Compaction works on the second, because a token that has been summarized away is no longer read on every call. Each lever can be pulled alone, but what it saves depends on where the other one stands.

## Fewer tokens in

To see what the first factor holds, I sorted every block of context in one voice session from mid October into categories (system prompt, my messages, tool outputs and so on), estimated each block's size from its length and added everything up over all 2,394 calls: 1.33 billion tokens, the total the API itself reports for those calls. Whatever the API counted beyond my estimates I kept as a category of its own, 15.5 percent "unattributed", mostly the model's thinking within a turn plus estimation error. A third was tool output, command output alone 11 percent, screenshots almost 10. What I typed myself came to 1.7 percent (humbling for the one who thinks he is steering).

<figure style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 316" role="img" aria-label="What the model re-read across 2,394 calls of one session, 1.33 billion tokens. tool output 33.2 percent, tool calls (commands, files written) 18.0 percent, unattributed (thinking, format) 15.5 percent, base load (prompt, tool lists) 13.7 percent, running hints (reminders, hooks) 12.1 percent, model answers 4.4 percent, what I typed 1.7 percent, compaction summaries 1.3 percent." style="max-width: 620px; width: 100%; height: auto;">
  <text x="320" y="20" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">WHAT THE MODEL RE-READ, 2,394 CALLS</text>
  <text x="250" y="55" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">tool output</text>
  <rect x="262" y="43" width="263.7" height="14" fill="var(--accent, #059669)"/>
  <text x="533.68" y="55" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">33.2%</text>
  <text x="250" y="85" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">tool calls (commands, files written)</text>
  <rect x="262" y="73" width="143.2" height="14" fill="var(--fg-soft, #a3a19b)"/>
  <text x="413.162" y="85" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">18.0%</text>
  <text x="250" y="115" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">unattributed (thinking, format)</text>
  <rect x="262" y="103" width="123.4" height="14" fill="var(--fg-soft, #a3a19b)"/>
  <text x="393.355" y="115" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">15.5%</text>
  <text x="250" y="145" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">base load (prompt, tool lists)</text>
  <rect x="262" y="133" width="108.8" height="14" fill="var(--fg-soft, #a3a19b)"/>
  <text x="378.807" y="145" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">13.7%</text>
  <text x="250" y="175" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">running hints (reminders, hooks)</text>
  <rect x="262" y="163" width="96.3" height="14" fill="var(--fg-soft, #a3a19b)"/>
  <text x="366.291" y="175" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">12.1%</text>
  <text x="250" y="205" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">model answers</text>
  <rect x="262" y="193" width="35.3" height="14" fill="var(--fg-soft, #a3a19b)"/>
  <text x="305.327" y="205" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">4.4%</text>
  <text x="250" y="235" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">what I typed</text>
  <rect x="262" y="223" width="13.2" height="14" fill="var(--fg-soft, #a3a19b)"/>
  <text x="283.191" y="235" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">1.7%</text>
  <text x="250" y="265" text-anchor="end" font-family="var(--serif, serif)" font-size="13.5" fill="var(--fg, #e6e4df)">compaction summaries</text>
  <rect x="262" y="253" width="10.5" height="14" fill="var(--fg-soft, #a3a19b)"/>
  <text x="280.471" y="265" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">1.3%</text>
  <text x="320" y="308" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">tool output = command output 11.0, screenshots 9.8, subagents and web 5.9, file reads 3.3, searches 3.2</text>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">One long session in October, 13 to 17, everything sent again on every call. Base load is the system prompt and the tool descriptions that go with every call; running hints are notes the tool adds on its own; unattributed is what my sorting could not assign: the model's thinking within a turn, formatting, estimation error.</figcaption>
</figure>

Simon Willison puts the main value of subagents in "preserving that valuable root context" [3]. The helper has its price too: its own system prompt, a brief, and a summary that lands in the main context and gets re-read like everything else. In mid October my helpers carried a median of 34,000 tokens before reading anything, many of them general-purpose agents that load the whole toolbox; narrow helpers with only their own few tools start at 7,000 to 8,000. For those narrow ones, comparing the helper's start-up, brief and summary at Haiku prices with what carrying the output costs the main session at Opus prices and its k gives a break-even between 2,500 and 5,000 tokens of tool output; below that, delegating costs more than it saves. On October 18 I wrote a rule into my instructions: reading goes to a small helper when the expected output is larger than about 8,000 tokens, roughly twice the October break-even of about 4,000 at my typical k.

Of all the tool output read in the week before the rule, October 11 to 17, helpers read 40 percent and the main session the rest; from December 3 to 9 helpers read 53. The total stayed almost the same, 17.9 million tokens a week against 17.3, while the part that landed in the main context fell from 10.7 million to 8.0.

## A shorter stay

Claude Code compacts a session on its own when the context is nearly full, which for my voice session meant at around 970,000 tokens. Since October 31 the session compacts itself after ten quiet minutes (thirty since November 11) if it holds more than 150,000 tokens. About 27,000 remain, the summary plus the fixed system prompt and tool lists. One compaction costs roughly 22 cents, because the model has to read the whole context once to write the summary.

The average context each call carried dropped from 395,000 tokens (mid September to mid October) to 187,000 in early November, and the cost per call from 11.6 cents to 6.6, on the same model. In the December week it was 102,000, helped by a Claude Code version that compacted on its own at about 370,000 tokens.

<figure style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 290" role="img" aria-label="Average context per call in my voice session, per week from September 27 to December 10. Before idle compaction: 339 to 434 thousand tokens. From November 1: 113 to 263 thousand tokens." style="max-width: 620px; width: 100%; height: auto;">
  <text x="320" y="20" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">VOICE SESSION, CONTEXT PER CALL</text>
  <rect x="79.3" y="101.0" width="30.4" height="135.0" fill="var(--fg-soft, #a3a19b)"/>
  <text x="94.5455" y="95.0479" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg, #e6e4df)">383k</text>
  <text x="94.5455" y="253" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">Sep 27</text>
  <rect x="128.4" y="84.6" width="30.4" height="151.4" fill="var(--fg-soft, #a3a19b)"/>
  <text x="143.636" y="78.6335" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg, #e6e4df)">430k</text>
  <rect x="177.5" y="83.3" width="30.4" height="152.7" fill="var(--fg-soft, #a3a19b)"/>
  <text x="192.727" y="77.3232" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg, #e6e4df)">434k</text>
  <text x="192.727" y="253" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">Oct 11</text>
  <rect x="226.6" y="116.7" width="30.4" height="119.3" fill="var(--fg-soft, #a3a19b)"/>
  <text x="241.818" y="110.705" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg, #e6e4df)">339k</text>
  <rect x="275.7" y="106.9" width="30.4" height="129.1" fill="var(--fg-soft, #a3a19b)"/>
  <text x="290.909" y="100.901" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg, #e6e4df)">367k</text>
  <text x="290.909" y="253" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">Oct 25</text>
  <rect x="324.8" y="173.7" width="30.4" height="62.3" fill="var(--accent, #059669)"/>
  <text x="340" y="167.703" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg, #e6e4df)">177k</text>
  <rect x="373.9" y="153.9" width="30.4" height="82.1" fill="var(--accent, #059669)"/>
  <text x="389.091" y="147.938" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg, #e6e4df)">233k</text>
  <text x="389.091" y="253" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">Nov 8</text>
  <rect x="423.0" y="159.6" width="30.4" height="76.4" fill="var(--accent, #059669)"/>
  <text x="438.182" y="153.574" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg, #e6e4df)">217k</text>
  <rect x="472.1" y="143.5" width="30.4" height="92.5" fill="var(--accent, #059669)"/>
  <text x="487.273" y="137.467" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg, #e6e4df)">263k</text>
  <text x="487.273" y="253" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">Nov 22</text>
  <rect x="521.1" y="196.2" width="30.4" height="39.8" fill="var(--accent, #059669)"/>
  <text x="536.364" y="190.187" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg, #e6e4df)">113k</text>
  <rect x="570.2" y="162.2" width="30.4" height="73.8" fill="var(--accent, #059669)"/>
  <text x="585.455" y="156.236" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg, #e6e4df)">210k</text>
  <text x="585.455" y="253" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">Dec 6</text>
  <line x1="315.5" y1="46" x2="315.5" y2="236" stroke="var(--fg, #e6e4df)" stroke-dasharray="3 3" stroke-width="1"/>
  <text x="321.455" y="56" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg, #e6e4df)">compacts when idle, from Oct 31</text>
  <line x1="70" y1="236" x2="610" y2="236" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="70" y="276" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">weeks starting Sunday; last bar December 6 to 10</text>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Same session, same model in October and November. Since October 31 it compacts after a quiet spell once it holds more than 150,000 tokens.</figcaption>
</figure>

In the delegation comparison the same change shows up as k, which depends a lot on which days you catch: per token over the whole week before the rule it was 100, against 57 for the two days above, and in the December week 28. Outputs that stayed for over 100 calls had produced 62 percent of what tool output cost me in reads; in December, 8.

## Where the levers meet

Multiplied out, tokens in the main context times their lifetime price, tool output cost $298 in the October week and $108 in December. I priced every main call at Opus rates, because more of them run on cheaper models now and that would flatter December.

<figure style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 360" role="img" aria-label="Tax on tool output per week as an area: tokens landing in the main context times the lifetime price per token, which k sets. October 11 to 17: 10.7 million tokens at 27.88 dollars per million (k 100) cost 298 dollars. December 3 to 9: 8.0 million at 13.38 (k 28) cost 108 dollars. The lower k removed 117, fewer tokens 36, and a corner of 39 dollars would be claimed by either lever alone." style="max-width: 620px; width: 100%; height: auto;">
  <text x="320" y="20" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">ONE PRODUCT, TWO LEVERS</text>
  <rect x="92" y="86.3" width="410.2" height="213.7" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-width="1.4"/>
  <rect x="400.3" y="86.3" width="101.9" height="111.2" fill="var(--fg-soft, #a3a19b)" fill-opacity="0.22"/>
  <rect x="92" y="197.4" width="308.3" height="102.6" fill="var(--accent, #059669)" fill-opacity="0.2" stroke="var(--accent, #059669)" stroke-width="2"/>
  <line x1="400.3" y1="86.3" x2="400.3" y2="197.4" stroke="var(--fg-soft, #a3a19b)" stroke-dasharray="3 3" stroke-width="1"/>
  <line x1="400.3" y1="197.4" x2="502.2" y2="197.4" stroke="var(--fg-soft, #a3a19b)" stroke-dasharray="3 3" stroke-width="1"/>
  <text x="502.242" y="77.2533" text-anchor="end" font-family="var(--serif, serif)" font-size="12.5" fill="var(--fg, #e6e4df)">Oct 11 to 17: $298 a week</text>
  <text x="246.175" y="246.71" text-anchor="middle" font-family="var(--serif, serif)" font-size="13" fill="var(--fg, #e6e4df)">Dec 3 to 9</text>
  <text x="246.175" y="264.71" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="13" fill="var(--fg, #e6e4df)">$108</text>
  <text x="246.175" y="139.837" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="12" fill="var(--fg, #e6e4df)">lower k</text>
  <text x="246.175" y="156.837" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">$117</text>
  <text x="451.296" y="246.71" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg, #e6e4df)">fewer tokens</text>
  <text x="451.296" y="263.71" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">$36</text>
  <text x="451.296" y="139.837" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg, #e6e4df)">claimed by both</text>
  <text x="451.296" y="156.837" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)">$39</text>
  <text x="512.242" y="90.2533" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg-soft, #a3a19b)">k 100.4: $27.88</text>
  <text x="512.242" y="201.42" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg-soft, #a3a19b)">k 27.9: $13.38</text>
  <text x="512.242" y="217.42" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg-soft, #a3a19b)">per million</text>
  <line x1="92" y1="300" x2="552" y2="300" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <line x1="92.0" y1="300" x2="92.0" y2="304" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="92" y="318" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">0</text>
  <line x1="245.3" y1="300" x2="245.3" y2="304" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="245.333" y="318" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">4</text>
  <line x1="398.7" y1="300" x2="398.7" y2="304" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="398.667" y="318" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">8</text>
  <line x1="552.0" y1="300" x2="552.0" y2="304" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="552" y="318" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">12</text>
  <text x="322" y="340" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg-soft, #a3a19b)">tool output landing in the main context, million tokens per week</text>
  <line x1="92" y1="300" x2="92" y2="70" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <line x1="88" y1="300.0" x2="92" y2="300.0" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="84" y="304" text-anchor="end" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$0</text>
  <line x1="88" y1="223.3" x2="92" y2="223.3" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="84" y="227.333" text-anchor="end" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$10</text>
  <line x1="88" y1="146.7" x2="92" y2="146.7" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="84" y="150.667" text-anchor="end" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$20</text>
  <line x1="88" y1="70.0" x2="92" y2="70.0" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="84" y="74" text-anchor="end" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$30</text>
  <text x="84" y="44" text-anchor="end" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">lifetime price</text>
  <text x="84" y="58" text-anchor="end" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">per million</text>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Area is cost: tokens per week times what each token costs over its life. Delegation narrows the rectangle, compaction lowers it. The shaded corner would count toward either lever if it had been pulled alone. Values rounded.</figcaption>
</figure>

The main context received 2.66 million fewer tokens, 2.29 million of them because of the higher delegation share and the rest because I read slightly less overall. Priced at October's lifetime price of $27.88 per million (k 100.4), that alone would have saved $74; at December's $13.38 it saved $36 (what the extra delegation since October saved, against the October week). Lowering k from 100 to 28 with October's token volume would have saved $155; applied to the smaller December volume it saved $117. Counted separately that is $229, yet the bill fell by $191, because each lever shrinks the factor the other one multiplies; the difference is the shaded corner in the figure, which either lever would claim.

The bookkeeping per delegation shows the same from another angle. For each delegation I took what the main session would have paid to carry the tool output itself, at that session's k, and subtracted what the helper, its brief and its summary cost. These savings are measured against a main session that reads everything itself, so they can exceed the $298 that still sat in the main context. Subagent spend stayed at about $100 a week, while the net saving fell from between $192 and $391 a week in October to between $10 and $92 in December. The low end counts the reading alone; the high end adds the extra calls the main session would have needed to do the reading itself.

<figure style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 266" role="img" aria-label="Delegation per week at list prices. October 11 to 17: 259 subagent calls cost 101 dollars and saved a net 192 to 391 dollars, k per token 100. December 3 to 9: 251 calls cost 99 dollars and saved a net 10 to 92 dollars, k per token 28." style="max-width: 620px; width: 100%; height: auto;">
  <text x="320" y="20" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">WHAT DELEGATION SAVED PER WEEK</text>
  <text x="248" y="65" text-anchor="end" font-family="var(--serif, serif)" font-size="14" fill="var(--fg, #e6e4df)">Oct 11 to 17</text>
  <text x="248" y="82" text-anchor="end" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg-soft, #a3a19b)">259 subagent calls, k 100</text>
  <rect x="262" y="54" width="82.0" height="11" fill="var(--fg-soft, #a3a19b)"/>
  <text x="352.037" y="64" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12" fill="var(--fg, #e6e4df)">spent $101</text>
  <line x1="417.4" y1="84" x2="578.4" y2="84" stroke="var(--accent, #059669)" stroke-width="5"/>
  <line x1="417.4" y1="77" x2="417.4" y2="91" stroke="var(--accent, #059669)" stroke-width="1.6"/>
  <line x1="578.4" y1="77" x2="578.4" y2="91" stroke="var(--accent, #059669)" stroke-width="1.6"/>
  <text x="417.423" y="106" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12" fill="var(--fg, #e6e4df)">saved $192 to $391 net</text>
  <text x="248" y="157" text-anchor="end" font-family="var(--serif, serif)" font-size="14" fill="var(--fg, #e6e4df)">Dec 3 to 9</text>
  <text x="248" y="174" text-anchor="end" font-family="var(--sans, sans-serif)" font-size="11.5" fill="var(--fg-soft, #a3a19b)">251 subagent calls, k 28</text>
  <rect x="262" y="146" width="80.1" height="11" fill="var(--fg-soft, #a3a19b)"/>
  <text x="350.117" y="156" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12" fill="var(--fg, #e6e4df)">spent $99</text>
  <line x1="270.2" y1="176" x2="336.6" y2="176" stroke="var(--accent, #059669)" stroke-width="5"/>
  <line x1="270.2" y1="169" x2="270.2" y2="183" stroke="var(--accent, #059669)" stroke-width="1.6"/>
  <line x1="336.6" y1="169" x2="336.6" y2="183" stroke="var(--accent, #059669)" stroke-width="1.6"/>
  <text x="270.189" y="198" text-anchor="start" font-family="var(--sans, sans-serif)" font-size="12" fill="var(--fg, #e6e4df)">saved $10 to $92 net</text>
  <line x1="262" y1="230" x2="586" y2="230" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <line x1="262.0" y1="230" x2="262.0" y2="234" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="262" y="248" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$0</text>
  <line x1="343.0" y1="230" x2="343.0" y2="234" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="343" y="248" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$100</text>
  <line x1="424.0" y1="230" x2="424.0" y2="234" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="424" y="248" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$200</text>
  <line x1="505.0" y1="230" x2="505.0" y2="234" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="505" y="248" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$300</text>
  <line x1="586.0" y1="230" x2="586.0" y2="234" stroke="var(--fg-soft, #a3a19b)" stroke-opacity="0.5" stroke-width="1"/>
  <text x="586" y="248" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--fg-soft, #a3a19b)">$400</text>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Subagent spend stayed flat. What it saved shrank, because the context it protects is re-read far less often now. The range runs from the saving on reading alone to the saving including the turns the main session would have needed.</figcaption>
</figure>

## What the December week cannot tell me

A lot changed in those seven weeks. More of my main calls run on cheaper models (the Opus share fell from 74 to 53 percent), the voice session is only one of 351 sessions in the December week, so idle compaction there cannot explain all of k, and Claude Code itself started compacting earlier. How much of the fall in k belongs to my idle compaction I cannot say, and the split of the $191 is arithmetic on two factors, not a statement about cause.

Money is just as tangled. My daily total at list prices, every session and scheduled agent together, fell from $181 to $88 in early November. My scheduled background agents alone went from $37 a day to $11 in that window, more than a quarter of the drop. In the December week the total was $91.

## Back to the belief

Garg's article separates what he measured, the cost of getting isolation wrong, from what he believes, that a lighter orchestrator decides better. My numbers extend the first part. In December delegation saved a net $10 to $92 a week, and I kept it anyway, because a main session with little to carry is what lets me afford a strong model in it. Garg would call that a belief, and so do I.

For your own setup I would measure k first, because it sets the price of every token and with it what each delegation is worth. If k is high, pull the compaction lever first: in my case it was a small idle timer, far less work than helpers, briefs and a break-even. Compute that break-even with your k, not mine.

What I do not know is whether a main session that forgets after every quiet half hour decides as well as one that remembers. That is Garg's belief again, seen from the other side.

*Sources:*<br>
[1] *The Orchestrator's Tax*, R. Garg (2026). [martinfowler.com](https://martinfowler.com/articles/orchestrator-tax.html)<br>
[2] *Subagents for better context management*, Thoughtworks Technology Radar (2026). [thoughtworks.com](https://www.thoughtworks.com/radar/techniques/subagents-for-better-context-management)<br>
[3] *Subagents*, Agentic Engineering Patterns, S. Willison (2026). [simonwillison.net](https://simonwillison.net/guides/agentic-engineering-patterns/subagents/)<br>
[4] *Pricing*, Anthropic (2026). [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing)
