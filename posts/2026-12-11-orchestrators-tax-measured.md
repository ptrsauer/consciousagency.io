---
title: The Orchestrator's Tax, Measured
date: 2026-12-11
slug: orchestrators-tax-measured
description: Garg called it a belief. I profiled my own agent setup for seven weeks and found two levers on the same bill: delegation cuts the tokens, compaction cuts how often they are re-read, and each eats into the other's saving.
---

In July, Rahul Garg described a status check that went wrong. He asked his main coding agent how a background agent was doing, and it pulled the background agent's full raw transcript into the main thread, tens of thousands of tokens of JSONL. His conclusion: subagents exist to protect the orchestrator's working memory, not to save time (Simon Willison, too, puts their main value in "preserving that valuable root context" [3]). Then Garg adds, to his credit, "That's a belief, though, not a measurement." [1]

In November the Thoughtworks Radar noted that the benefit "hasn't been measured systematically" and told teams to "use context profiling to check whether the orchestrator's context actually shrinks" [2]. I have been running that profiling on my own setup since October. Between one week in October and one in December, what tool output cost me in the main sessions fell from $298 to $108. Delegation turned out to be one of two levers on that bill.

## Tokens times k

My setup: one person, one home machine, Opus 5.5 in the main Claude Code session and helpers on a mix of Haiku, Sonnet and Opus. I pay a flat subscription, so every dollar figure in this post is what the same tokens would cost at Anthropic's API list prices [4].

A token that lands in the main context is not paid for once. The model has no memory between calls, so every call sends the whole conversation again. The prompt cache makes that affordable: the first call writes the token into the cache, every later call reads it back at a fraction of the price. That goes on until the session ends or compacts (replaces the conversation so far with a short summary). I call the number of calls a token rides along in the re-read multiplier, k.

<figure data-art="schema" data-fig="cache" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 620 336" role="img" aria-label="Schematic: a token in the main session is written once for 8 dollars per million and re-read on each of k calls for 0.20; a Haiku helper reads it once." font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)" style="max-width: 620px; width: 100%; height: auto;">
<text x="310" y="16" text-anchor="middle" font-size="12" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">ONE TOKEN OF TOOL OUTPUT, PRICES PER MILLION</text>
<path d="M150 58h40v44h-40zM200 58h40v44h-40zM250 58h40v44h-40zM300 58h40v44h-40zM350 58h40v44h-40zM450 58h40v44h-40zM522 58h40v44h-40zM150 206h40v32h-40zM200 256h40v32h-40zM250 256h40v32h-40zM300 256h40v32h-40zM350 256h40v32h-40zM450 256h40v32h-40z" fill="none" stroke="var(--fg-soft, #a3a19b)"/>
<rect x="206" y="276" width="28" height="6" fill="var(--accent, #059669)"/>
<g fill="var(--accent, #059669)" fill-opacity=".4">
<rect x="256" y="276" width="28" height="6"/>
<rect x="306" y="276" width="28" height="6"/>
<rect x="356" y="276" width="28" height="6"/>
<rect x="456" y="276" width="28" height="6"/>
</g>
<path d="M170 238V272H192" fill="none" stroke="var(--fg, #e6e4df)"/>
<path d="M198 272l-7 -4v8z"/>
<rect x="156" y="82" width="28" height="14" fill="var(--accent, #059669)"/><rect x="156" y="215" width="28" height="14" fill="var(--accent, #059669)"/>
<g fill="var(--accent, #059669)" fill-opacity=".4">
<rect x="206" y="82" width="28" height="14"/>
<rect x="256" y="82" width="28" height="14"/>
<rect x="306" y="82" width="28" height="14"/>
<rect x="356" y="82" width="28" height="14"/>
<rect x="456" y="82" width="28" height="14"/>
</g>
<rect x="528" y="90" width="28" height="6" fill="var(--fg-soft, #a3a19b)"/>
<path d="M506 36V116" fill="none" stroke="var(--fg, #e6e4df)" stroke-dasharray="3 3"/>
<path d="M200 110v5H490v-5M150 166v-5H490v5" fill="none" stroke="var(--fg-soft, #a3a19b)"/>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="middle">
<text x="170" y="50">call 1</text>
<text x="220" y="50">2</text>
<text x="270" y="50">3</text>
<text x="320" y="50">4</text>
<text x="370" y="50">5</text>
<text x="420" y="50">…</text>
<text x="470" y="50">k</text>
<text x="542" y="50">k + 1</text>
</g>
<g text-anchor="middle">
<text x="170" y="132">written</text>
<text x="170" y="148">$8</text>
<text x="345" y="132">read again on every later call</text>
<text x="345" y="148">$0.20 each time</text>
<text x="506" y="30">compaction</text>
<text x="320" y="184">k calls: $8 + (k − 1) × $0.20 over the token's life</text>
</g>
<g text-anchor="end">
<text x="616" y="132">only a summary</text>
<text x="616" y="148">is carried on</text>
</g>
<g text-anchor="middle">
<text x="345" y="308">brief and summary are paid in the main session;</text>
<text x="345" y="324">the summary is read again on every call, like any other token</text>
</g>
<g font-family="var(--serif, serif)" font-size="13.5" text-anchor="end">
<text x="136" y="78">main session</text>
<text x="136" y="220">helper</text>
</g>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="end">
<text x="136" y="95">Opus</text>
<text x="136" y="237">Haiku</text>
<text x="136" y="286">main session</text>
</g>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="middle">
<text x="420" y="278">…</text>
</g>
<text x="202" y="219">reads it once, in a context of its own: $0.13 to $0.20</text>
<text x="202" y="236" font-size="12" fill="var(--fg-soft, #a3a19b)">only its summary goes to the main session</text>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Schematic: a token in the main context is written once and read again on every later call until the session ends or compacts. k counts those calls. A helper reads it once; its brief and summary are paid in the main session.</figcaption>
</figure>

From October 15 to 17 I measured k for 2,405 tool outputs across 92 sessions. A tool output is whatever a command, a file read, a search or a screenshot returns into the conversation. Per output the median k was 27. A tenth of them, though, stayed for 348 calls or more, and the bill is paid per token, so those long stayers count with every token they hold. Averaged over tokens instead of outputs (each output's k weighted by its size), k was 57. That 57 belongs to these two days and to the break-even below. The week comparison further down runs over October 11 to 17, where k was 100; I did not measure why the longer window comes out higher. In my voice session, a Claude Code session I talk to and that runs for days, it was 339 calls.

<figure data-art="daten" data-fig="kdist" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 620 312" role="img" aria-label="Share of 2,405 tool outputs and of tokens re-read, by calls stayed: median 27, per token 57; the tenth at 348 or more carries 38 percent." font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)" style="max-width: 620px; width: 100%; height: auto;">
<text x="310" y="16" text-anchor="middle" font-size="12" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">HOW LONG 2,405 TOOL OUTPUTS STAYED</text>
<g fill="var(--fg-soft, #a3a19b)">
<rect x="98" y="134" width="47" height="16"/>
<rect x="149" y="126.5" width="47" height="23.5"/>
<rect x="200" y="114" width="47" height="36"/>
<rect x="251" y="88.4" width="47" height="61.6"/>
<rect x="302" y="98.2" width="47" height="51.8"/>
<rect x="353" y="101" width="47" height="49"/>
<rect x="404" y="104.4" width="47" height="45.6"/>
<rect x="455" y="129.6" width="47" height="20.4"/>
<rect x="506" y="115.7" width="47" height="34.3"/>
<rect x="557" y="132.2" width="47" height="17.8"/>
</g>
<g fill="var(--accent, #059669)">
<rect x="98" y="150" width="47" height="0.1"/>
<rect x="149" y="150" width="47" height="0.4"/>
<rect x="200" y="150" width="47" height="2.6"/>
<rect x="251" y="150" width="47" height="22.5"/>
<rect x="302" y="150" width="47" height="28.5"/>
<rect x="353" y="150" width="47" height="38.1"/>
<rect x="404" y="150" width="47" height="61"/>
<rect x="455" y="150" width="47" height="35.8"/>
<rect x="506" y="150" width="19.1" height="84"/>
<rect x="528.1" y="150" width="24.9" height="84"/>
<rect x="557" y="150" width="47" height="82.9"/>
</g>
<g text-anchor="middle" font-size="12">
<text x="121.5" y="129">4%</text>
<text x="172.5" y="121.5">7%</text>
<text x="223.5" y="109">10%</text>
<text x="274.5" y="83.4">17%</text>
<text x="325.5" y="93.2">15%</text>
<text x="376.5" y="96">14%</text>
<text x="427.5" y="99.4">13%</text>
<text x="478.5" y="124.6">6%</text>
<text x="529.5" y="110.7">10%</text>
<text x="580.5" y="127.2">5%</text>
<text x="121.5" y="165.1">0%</text>
<text x="172.5" y="165.4">0%</text>
<text x="223.5" y="167.6">1%</text>
<text x="274.5" y="187.5">6%</text>
<text x="325.5" y="193.5">8%</text>
<text x="376.5" y="203.1">11%</text>
<text x="427.5" y="226">17%</text>
<text x="478.5" y="200.8">10%</text>
<text x="529.5" y="249">24%</text>
<text x="580.5" y="247.9">23%</text>
</g>
<path d="M338.5 32V78.2M393.7 208.1V248" fill="none" stroke="var(--fg, #e6e4df)" stroke-dasharray="3 3"/>
<g text-anchor="end">
<text x="332.5" y="42">median output: 27 calls</text>
<text x="387.7" y="246">average per token: 57 calls</text>
<text x="606" y="278">the tenth of outputs that stayed 348 calls or more: 15% + 23% = 38%</text>
</g>
<path d="M526.6 257v5H606v-5" fill="none" stroke="var(--fg, #e6e4df)"/>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="end">
<text x="86" y="128">share of</text>
<text x="86" y="143">outputs</text>
<text x="86" y="167">share of</text>
<text x="86" y="182">tokens re-read</text>
</g>
<path d="M96 150H606" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-opacity=".5"/>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="middle">
<text x="96" y="297">1</text>
<text x="147" y="297">2</text>
<text x="198" y="297">4</text>
<text x="249" y="297">8</text>
<text x="300" y="297">16</text>
<text x="351" y="297">32</text>
<text x="402" y="297">64</text>
<text x="453" y="297">128</text>
<text x="504" y="297">256</text>
<text x="555" y="297">512</text>
<text x="606" y="297">1,024</text>
<text x="86" y="297" text-anchor="end">calls stayed (k)</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Two days in October, 92 sessions, logarithmic scale. Above, the share of outputs; below, the share of re-reading, each output weighted by its tokens times the calls it stayed. The tenth that stayed 348 calls or more carries 38 percent of the re-reading.</figcaption>
</figure>

Writing a token into the cache for an hour costs $8 per million, twice the normal input price, and every read after that $0.20. A token with k of 57 is written once and read 56 more times, $8 + 56 × $0.20 = $19.20 per million over its life. One in the voice session costs $75.60. A Haiku subagent that reads the same token once pays 13 cents per million for a five-minute cache, 20 for an hour. That is the floor for one read. My helpers in the October week came, their own calls counted, to $14 per million tokens of tool output read. Their briefs and summaries come on top.

<figure data-art="daten" data-fig="lifetime" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 620 228" role="img" aria-label="Cost of a million tokens over their life: one Haiku read 0.13 to 0.20 dollars, my helpers 14.10, main context 19.20 at 57 calls, 75.60 at 339." font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)" style="max-width: 620px; width: 100%; height: auto;">
<text x="310" y="16" text-anchor="middle" font-size="12" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">WHAT ONE MILLION TOKENS COST OVER THEIR LIFE</text>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="end">
<text x="246" y="48">read by a helper</text>
<text x="246" y="132">carried in the main context</text>
</g>
<g font-family="var(--serif, serif)" font-size="13.5" text-anchor="end">
<text x="246" y="71">one Haiku read (floor)</text>
<text x="246" y="99">mine, Oct week, all their calls</text>
<text x="246" y="155">57 calls (average per token)</text>
<text x="246" y="183">339 calls (voice session)</text>
</g>
<g fill="var(--fg-soft, #a3a19b)">
<rect x="258" y="59" width="1.5" height="14"/>
<rect x="258" y="87" width="51.1" height="14"/>
</g>
<g fill="var(--accent, #059669)">
<rect x="258" y="143" width="69.6" height="14"/>
<rect x="258" y="171" width="274.1" height="14"/>
</g>
<text x="267.5" y="71">$0.13 to $0.20</text>
<text x="317.1" y="99">$14.10</text>
<text x="335.6" y="155">$19.20</text>
<text x="540.1" y="183">$75.60</text>
<path d="M258 200H548M258 200v4M330.5 200v4M403 200v4M475.5 200v4M548 200v4" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-opacity=".5"/>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="middle">
<text x="258" y="218">$0</text>
<text x="330.5" y="218">$20</text>
<text x="403" y="218">$40</text>
<text x="475.5" y="218">$60</text>
<text x="548" y="218">$80</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Opus 5.5 list prices: $8 per million to write into a one-hour cache, $0.20 per later read. The 57 calls are the two-day value, October 15 to 17. Helpers: one Haiku read is the floor, the second bar what mine cost in the October week.</figcaption>
</figure>

What tool output costs me is therefore a product: the tokens that land in the main context, times a lifetime price that k sets. Drawn as a rectangle, the tokens are its width, the price its height, the bill its area. Delegation makes the rectangle narrower: a helper (a subagent with its own, separate context) reads the raw output there and sends back only a summary. Compaction makes it lower, because a token that has been summarized away is no longer read on every call.

## Fewer tokens in

To see what the width is made of, I sorted every block of context in one voice session from mid October into categories. I estimated each block's size from its length and took the total from the API: 1.33 billion tokens over all 2,394 calls. What the API counted beyond my estimates stayed as a category of its own, 15.5 percent "unattributed". I did not measure what it holds. A third was tool output, command output alone 11 percent, screenshots almost 10. My own input came to 1.7 percent (humbling for the one who thinks he is steering).

<figure data-art="daten" data-fig="anatomy" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 620 369" role="img" aria-label="Percent of what the model re-read in 2,394 calls: tool output 33.2, tool calls 18.0, unattributed 15.5, base load 13.7, running hints 12.1, my input 1.7." font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)" style="max-width: 620px; width: 100%; height: auto;">
<text x="310" y="16" text-anchor="middle" font-size="12" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">WHAT THE MODEL RE-READ, 2,394 CALLS</text>
<g font-family="var(--serif, serif)" font-size="13.5" text-anchor="end">
<text x="238" y="51">tool output</text>
<text x="238" y="174">tool calls (commands, files written)</text>
<text x="238" y="202">unattributed</text>
<text x="238" y="230">base load (prompt, tool lists)</text>
<text x="238" y="258">running hints (reminders, hooks)</text>
<text x="238" y="286">model answers</text>
<text x="238" y="314" font-weight="600">my own input</text>
<text x="238" y="342">compaction summaries</text>
</g>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="end">
<text x="238" y="69">command output</text>
<text x="238" y="88">screenshots</text>
<text x="238" y="107">subagents, web, other tools</text>
<text x="238" y="126">file reads</text>
<text x="238" y="145">searches</text>
</g>
<g fill="var(--accent, #059669)">
<rect x="250" y="39" width="89.5" height="14"/>
<rect x="341" y="39" width="79.5" height="14"/>
<rect x="422" y="39" width="47.5" height="14"/>
<rect x="471" y="39" width="26" height="14"/>
<rect x="498.6" y="39" width="25" height="14"/>
<rect x="250" y="61" width="89.5" height="7"/>
<rect x="341" y="80" width="79.5" height="7"/>
<rect x="422" y="99" width="47.5" height="7"/>
<rect x="471" y="118" width="26" height="7"/>
<rect x="498.6" y="137" width="25" height="7"/>
</g>
<g fill="var(--fg-soft, #a3a19b)">
<rect x="250" y="162" width="149.3" height="14"/>
<rect x="250" y="190" width="128.7" height="14"/>
<rect x="250" y="218" width="113.5" height="14"/>
<rect x="250" y="246" width="100.4" height="14"/>
<rect x="250" y="274" width="36.9" height="14"/>
<rect x="250" y="302" width="13.8" height="14" fill="var(--fg, #e6e4df)"/>
<rect x="250" y="330" width="10.9" height="14"/>
</g>
<text x="533.1" y="51">33.2%</text>
<text x="407.3" y="174">18.0%</text>
<text x="386.7" y="202">15.5%</text>
<text x="371.5" y="230">13.7%</text>
<text x="358.4" y="258">12.1%</text>
<text x="294.9" y="286">4.4%</text>
<text x="271.8" y="314" font-weight="600">1.7%</text>
<text x="268.9" y="342">1.3%</text>
<g font-size="12">
<text x="349" y="69">11.0%</text>
<text x="430" y="88">9.8%</text>
<text x="479" y="107">5.9%</text>
<text x="506.6" y="126">3.3%</text>
<text x="533.1" y="145">3.2%</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">One long session, October 13 to 17, everything sent again on every call. The five thin bars split up tool output. Base load is system prompt and tool descriptions, running hints are notes the tool adds itself, unattributed is what my sorting could not assign.</figcaption>
</figure>

A delegation pays off when helper, brief and summary cost less than carrying the raw output in the main session would. The best case is a narrow Haiku helper with the median values of October 15 to 17: a start of 7,700 tokens and eleven calls, a brief of 850 tokens, a summary of 2,900. The helper itself is almost free, 0.2 cents at Haiku's cache prices. The brief is Opus output at $20 per million and costs 1.7. The summary is the expensive part. It is carried in the main context like the output it replaces: at k 60, near the 57 measured, $8 + 59 × $0.20 = $19.80 per million, 5.7 cents. Those 7.6 cents, plus the little the helper pays to read, carry about 3,900 tokens of tool output in the main session. That is the break-even.

A lower k raises it. The summary gets cheaper to carry, but helper and brief do not, and cheaper carrying takes more tokens to repay them: 5,100 at k 5, 3,600 at the week's k of 100. Those are October's values; December's leaner helpers move the figure's band down. My real helpers cost $14 per million tokens read in the October week, half of the $27.88 that carrying cost in the main session at k 100. In December they cost $11, four fifths of the $13.38 at k 28. On October 18 I wrote a rule into my instructions: reading goes to a small helper when the expected output exceeds about 8,000 tokens, roughly twice that best case. I am leaving it there for now, on purpose well above December's best case of 2,300 to 3,400: at $11 against $13.38, my real helpers are barely cheaper than carrying.


<figure data-art="daten" data-fig="breakeven" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 620 330" role="img" aria-label="Cost against the size of a tool output at k 60: a best-case Haiku helper pays from about 3,900 tokens, 3,600 to 5,100 for k 100 to 5; my rule sits at 8,000." font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)" style="max-width: 620px; width: 100%; height: auto;">
<text x="310" y="16" text-anchor="middle" font-size="12" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">WHEN HANDING OFF PAYS</text>
<rect x="150" y="80" width="37.9" height="200" fill="var(--fg-soft, #a3a19b)" fill-opacity=".28"/>
<rect x="118.3" y="80" width="27.1" height="200" fill="var(--fg-soft, #a3a19b)" fill-opacity=".08" stroke="var(--fg-soft, #a3a19b)" stroke-dasharray="2 2"/>
<rect x="62" y="25" width="12" height="12" fill="var(--fg-soft, #a3a19b)" fill-opacity=".28"/>
<rect x="62.5" y="43.5" width="11" height="11" fill="var(--fg-soft, #a3a19b)" fill-opacity=".08" stroke="var(--fg-soft, #a3a19b)" stroke-dasharray="2 2"/>
<text x="80" y="36">best case crosses here, October's values, k 100 to 5: 3,600 to 5,100</text>
<text x="80" y="54">with December's leaner helpers: 2,300 to 3,400</text>
<path d="M259 80V280" fill="none" stroke="var(--fg, #e6e4df)" stroke-dasharray="3 3"/>
<path d="M62 232.7L456 230.9" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-width="2"/>
<path d="M62 280L456 82" fill="none" stroke="var(--accent, #059669)" stroke-width="2"/>
<circle cx="157" cy="232.3" r="3.5"/>
<text x="265" y="208.4">my rule: from 8,000,</text>
<text x="265" y="224.4">about twice the break-even</text>
<text x="192.9" y="249.3" font-size="12">break-even</text>
<text x="192.9" y="265.3" font-size="12">≈ 3,900</text>
<text x="464" y="94">main session carries</text>
<text x="464" y="110">the output, k 60</text>
<text x="464" y="210.9">best-case Haiku helper,</text>
<text x="464" y="226.9">Oct 15 to 17 medians;</text>
<text x="464" y="242.9">helper, brief, summary:</text>
<text x="464" y="258.9">7.6 cents</text>
<path d="M62 280H456M62 280v4M160.5 280v4M259 280v4M357.5 280v4M456 280v4" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-opacity=".5"/>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="middle">
<text x="62" y="298">0</text>
<text x="160.5" y="298">4,000</text>
<text x="259" y="298">8,000</text>
<text x="357.5" y="298">12,000</text>
<text x="456" y="298">16,000</text>
</g>
<path d="M62 280V80M58 280h4M58 217.5h4M58 155h4M58 92.5h4" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-opacity=".5"/>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="end">
<text x="54" y="284">0</text>
<text x="54" y="221.5">10</text>
<text x="54" y="159">20</text>
<text x="54" y="96.5">30</text>
<text x="54" y="72">cents</text>
</g>
<text x="259" y="320" text-anchor="middle" font-size="12" fill="var(--fg-soft, #a3a19b)">size of one tool output, tokens</text>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">One tool output at k 60: carried in the main session, or handed to a best-case Haiku helper (medians of October 15 to 17). The bands show the crossing for k from 100 to 5. My rule sits at about twice the crossing.</figcaption>
</figure>

Of all the tool output read in the week before the rule, October 11 to 17, helpers read 40 percent. From December 3 to 9 helpers read 53. The total stayed almost the same, 17.9 million tokens a week against 17.3, while the part that landed in the main context fell from 10.70 million to 8.04.

## A shorter stay

Claude Code compacts a session on its own when the context is nearly full, which for my voice session meant at around 970,000 tokens. On October 31 I added an idle timer: after ten quiet minutes (thirty since November 11) the session compacts if it holds more than 150,000 tokens. About 40,000 remain on average (the plan was 27,000). One compaction costs 20 to 25 cents: the model reads the whole context once and writes the summary.

<figure data-art="schema" data-fig="idle" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 620 284" role="img" aria-label="Schematic: without the idle timer the context grows to 970,000 tokens before it compacts, with the timer it compacts after a quiet break above 150,000." font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)" style="max-width: 620px; width: 100%; height: auto;">
<text x="310" y="16" text-anchor="middle" font-size="12" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">WHEN THE VOICE SESSION COMPACTS</text>
<path d="M56 45.8H462M56 161H462M56 203.2H462" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-opacity=".6" stroke-dasharray="3 3"/>
<path d="M56 224.3L307.7 45.8L307.7 224.3L462 113.4" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-width="1.5"/>
<path d="M56 224.3L92.5 198.1L92.5 224.3L116.9 206.8L153.4 180.5L153.4 224.3L210.3 183.5L210.3 224.3L238.7 203.9L291.5 166L291.5 224.3L352.4 180.5L352.4 224.3L380.8 203.9L429.5 168.9L429.5 224.3L462 201" fill="none" stroke="var(--accent, #059669)" stroke-width="2"/>
<path d="M56 232H462M92.5 235v7M116.9 235v7M153.4 235v7M210.3 235v7M238.7 235v7M291.5 235v7M352.4 235v7M380.8 235v7M429.5 235v7" fill="none" stroke="var(--fg, #e6e4df)"/>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="end">
<text x="48" y="49.8">970,000</text>
<text x="48" y="165">370,000</text>
<text x="48" y="207.2">150,000</text>
<text x="48" y="228.3">40,000</text>
</g>
<text x="177.8" y="93.8" text-anchor="end" fill="var(--fg-soft, #a3a19b)">without the timer</text>
<text x="212.3" y="155.2" fill="var(--accent, #059669)">with the timer</text>
<text x="470" y="41.8">Claude Code compacts</text>
<text x="470" y="57.8">on its own here</text>
<text x="470" y="165">and here, Dec 3 to 7</text>
<text x="470" y="207.2">idle timer: above this</text>
<text x="470" y="228.3">about 40,000 remain</text>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="start">
<text x="56" y="260">calls; each mark is a quiet break of ten minutes (thirty since Nov 11)</text>
<text x="56" y="276">one idle compaction costs 20 to 25 cents</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Schematic: heights to scale, timing invented. Left alone, the session grows until Claude Code compacts it. The idle timer compacts at the first quiet break above 150,000 tokens, so a token rides along for far fewer calls; a break below the threshold changes nothing.</figcaption>
</figure>

Per week, the tokens per call in that session, its helpers' calls included, ran between 339,000 and 434,000 before that change and between 113,000 and 263,000 after. The lowest week rests on three busy days: December 1 at 113,000, December 4 and 5 at 68,000 and 42,000. The dip began on December 1, two days before a new Claude Code version started, on December 3, to compact on its own at about 370,000 tokens; December 6 to 10 was back at 210,000.

<figure data-art="daten" data-fig="voice" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 620 268" role="img" aria-label="Thousand tokens per call in my voice session per week: 339 to 434 before idle compaction, 113 to 263 from November 1." font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)" style="max-width: 620px; width: 100%; height: auto;">
<text x="310" y="16" text-anchor="middle" font-size="12" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">VOICE SESSION, THOUSAND TOKENS PER CALL</text>
<g fill="var(--fg-soft, #a3a19b)">
<rect x="22.3" y="99.3" width="33.6" height="122.7"/>
<rect x="76.5" y="84.4" width="33.6" height="137.6"/>
<rect x="130.7" y="83.2" width="33.6" height="138.8"/>
<rect x="184.8" y="113.6" width="33.6" height="108.4"/>
<rect x="239" y="104.6" width="33.6" height="117.4"/>
</g>
<g fill="var(--accent, #059669)">
<rect x="293.2" y="165.4" width="33.6" height="56.6"/>
<rect x="347.4" y="147.4" width="33.6" height="74.6"/>
<rect x="401.6" y="152.5" width="33.6" height="69.5"/>
<rect x="455.7" y="137.9" width="33.6" height="84.1"/>
<rect x="509.9" y="185.8" width="33.6" height="36.2"/>
<rect x="564.1" y="154.9" width="33.6" height="67.1"/>
</g>
<g text-anchor="middle" font-size="12">
<text x="39.1" y="93.3">383</text>
<text x="93.3" y="78.4">430</text>
<text x="147.5" y="77.2">434</text>
<text x="201.6" y="107.6">339</text>
<text x="255.8" y="98.6">367</text>
<text x="310" y="159.4">177</text>
<text x="364.2" y="141.4">233</text>
<text x="418.4" y="146.5">217</text>
<text x="472.5" y="131.9">263</text>
<text x="526.7" y="179.8">113</text>
<text x="580.9" y="148.9">210</text>
</g>
<path d="M282.9 30V222" fill="none" stroke="var(--fg, #e6e4df)" stroke-dasharray="3 3"/>
<path d="M530.6 50V163.8" fill="none" stroke="var(--fg, #e6e4df)" stroke-dasharray="1 3"/>
<path d="M530.6 50H561.6v6" fill="none" stroke="var(--fg, #e6e4df)"/>
<text x="288.9" y="42">compacts when idle, from Oct 31</text>
<g text-anchor="end">
<text x="524.6" y="62">Claude Code compacts</text>
<text x="524.6" y="78">at ~370,000, Dec 3 to 7</text>
</g>
<path d="M12 222H608" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-opacity=".5"/>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="middle">
<text x="39.1" y="239">Sep 27</text>
<text x="93.3" y="239">Oct 4</text>
<text x="147.5" y="239">Oct 11</text>
<text x="201.6" y="239">Oct 18</text>
<text x="255.8" y="239">Oct 25</text>
<text x="310" y="239">Nov 1</text>
<text x="364.2" y="239">Nov 8</text>
<text x="418.4" y="239">Nov 15</text>
<text x="472.5" y="239">Nov 22</text>
<text x="526.7" y="239">Nov 29</text>
<text x="580.9" y="239">Dec 6</text>
<text x="12" y="260" text-anchor="start">weeks starting Sunday; last bar December 6 to 10</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Tokens per call across the voice session and its helpers, so more delegation lowers the bars too. Since October 31 the session compacts when idle above 150,000 tokens. The week of December 3 to 9 used in the text straddles the last two bars.</figcaption>
</figure>

Across the two weeks k per token fell as well, from 100 to 28 in the week of December 3 to 9, the seven days before I ran the comparison. Outputs that stayed for over 100 calls had produced 62 percent of what tool output cost me in reads. In December, 8.

<figure data-art="daten" data-fig="stayers" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 620 308" role="img" aria-label="Weekly cost of tool output by calls stayed: outputs that stayed over 100 calls cost 186 dollars in October, 62 percent, and 8 in December, 8 percent." font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)" style="max-width: 620px; width: 100%; height: auto;">
<text x="310" y="16" text-anchor="middle" font-size="12" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">WHAT TOOL OUTPUT COST, BY HOW LONG IT STAYED</text>
<g fill="var(--fg-soft, #a3a19b)">
<rect x="67.3" y="260.6" width="28" height="1.4"/>
<rect x="145.9" y="256.6" width="28" height="5.4"/>
<rect x="224.4" y="219.1" width="28" height="42.9"/>
<rect x="303" y="221.8" width="28" height="40.2"/>
<rect x="381.6" y="226.9" width="28" height="35.1"/>
<rect x="460.1" y="213.4" width="28" height="48.6"/>
<rect x="538.7" y="105.2" width="28" height="156.8"/>
<rect x="72" y="38" width="11" height="11"/>
</g>
<g fill="var(--accent, #059669)">
<rect x="99.3" y="260.9" width="28" height="1.1"/>
<rect x="177.9" y="257.8" width="28" height="4.2"/>
<rect x="256.4" y="213.3" width="28" height="48.7"/>
<rect x="335" y="232.6" width="28" height="29.4"/>
<rect x="413.6" y="235.8" width="28" height="26.2"/>
<rect x="492.1" y="252.7" width="28" height="9.3"/>
<rect x="570.7" y="262" width="28" height="0"/>
<rect x="72" y="56" width="11" height="11"/>
</g>
<g text-anchor="middle" font-size="12">
<text x="81.3" y="255.6">$1</text>
<text x="113.3" y="255.9">$1</text>
<text x="159.9" y="251.6">$5</text>
<text x="191.9" y="252.8">$4</text>
<text x="238.4" y="214.1">$39</text>
<text x="270.4" y="208.3">$44</text>
<text x="317" y="216.8">$36</text>
<text x="349" y="227.6">$27</text>
<text x="395.6" y="221.9">$32</text>
<text x="427.6" y="230.8">$24</text>
<text x="474.1" y="208.4">$44</text>
<text x="506.1" y="247.7">$8</text>
<text x="552.7" y="100.2">$142</text>
<text x="584.7" y="257">$0</text>
</g>
<path d="M450.9 30V262" fill="none" stroke="var(--fg, #e6e4df)" stroke-dasharray="3 3"/>
<text x="89" y="48">Oct 11 to 17, k per token 100</text>
<text x="89" y="66">Dec 3 to 9, k per token 28</text>
<text x="458.9" y="42">stayed over 100 calls:</text>
<text x="458.9" y="58">62% of October's cost,</text>
<text x="458.9" y="74">8% of December's</text>
<path d="M58 262H608" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-opacity=".5"/>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="middle">
<text x="97.3" y="279">1</text>
<text x="175.9" y="279">2 to 5</text>
<text x="254.4" y="279">6 to 20</text>
<text x="333" y="279">21 to 50</text>
<text x="411.6" y="279">51 to 100</text>
<text x="490.1" y="279">101 to 300</text>
<text x="568.7" y="279">over 300</text>
<text x="333" y="300">calls an output stayed in the main context (k)</text>
</g>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="end">
<text x="50" y="266">$0</text>
<text x="50" y="210.7">$50</text>
<text x="50" y="155.3">$100</text>
<text x="50" y="100">$150</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">What tool output cost in the main sessions per week, by how many calls an output stayed, every call priced at Opus rates. Up to 100 calls the two weeks look alike. The outputs that stayed longer cost $186 in October and $8 in December.</figcaption>
</figure>

## Where the levers meet

Multiplied out, tool output cost $298 in the October week and $108 in December. I priced every main call at Opus rates, because more of them run on cheaper models now (the Opus share fell from 74 to 53 percent) and that would flatter December.

<figure data-art="daten" data-fig="product" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 620 388" role="img" aria-label="Weekly tax as an area, tokens times lifetime price: 298 dollars in October, 107.6 in December; lower k took 116.6, fewer tokens 35.6, both 38.5." font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)" style="max-width: 620px; width: 100%; height: auto;">
<text x="310" y="16" text-anchor="middle" font-size="12" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">ONE PRODUCT, TWO LEVERS</text>
<rect x="86" y="80.4" width="311.5" height="189.6" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-width="1.4"/>
<rect x="320.2" y="80.4" width="77.4" height="98.6" fill="var(--fg-soft, #a3a19b)" fill-opacity=".22"/>
<rect x="86" y="179" width="234.2" height="91" fill="var(--accent, #059669)" fill-opacity=".2" stroke="var(--accent, #059669)" stroke-width="2"/>
<path d="M320.2 80.4V179H397.5" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-dasharray="3 3"/>
<text x="397.5" y="71.4" text-anchor="end" font-family="var(--serif, serif)">Oct 11 to 17: $298 a week</text>
<g text-anchor="middle">
<text x="203.1" y="222.5" font-family="var(--serif, serif)" font-size="13.5">Dec 3 to 9</text>
<text x="203.1" y="240.5">$107.6</text>
<text x="203.1" y="127.7">lower k</text>
<text x="203.1" y="144.7">$116.6</text>
<text x="358.9" y="212.5" font-size="12">fewer</text>
<text x="358.9" y="227.5" font-size="12">tokens</text>
<text x="358.9" y="244.5">$35.6</text>
<text x="358.9" y="117.7" font-size="12">claimed</text>
<text x="358.9" y="132.7" font-size="12">by both</text>
<text x="358.9" y="149.7">$38.5</text>
</g>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="start">
<text x="405.5" y="84.4">k 100: $27.88</text>
<text x="405.5" y="183">k 28: $13.38</text>
<text x="405.5" y="199">per million</text>
</g>
<path d="M86 270H610M86 270v4M202.4 270v4M318.9 270v4M435.3 270v4M551.8 270v4" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-opacity=".5"/>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="middle">
<text x="86" y="288">0</text>
<text x="202.4" y="288">4</text>
<text x="318.9" y="288">8</text>
<text x="435.3" y="288">12</text>
<text x="551.8" y="288">16</text>
</g>
<path d="M86 270V66M82 270h4M82 202h4M82 134h4M82 66h4" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-opacity=".5"/>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="end">
<text x="78" y="274">$0</text>
<text x="78" y="206">$10</text>
<text x="78" y="138">$20</text>
<text x="78" y="70">$30</text>
<text x="78" y="40">lifetime price</text>
<text x="78" y="54">per million</text>
</g>
<rect x="86" y="314" width="311.5" height="10" fill="var(--fg-soft, #a3a19b)"/>
<rect x="86" y="349" width="234.2" height="10" fill="var(--accent, #059669)"/>
<g fill="none">
<rect x="398" y="314.5" width="208.2" height="9" stroke="var(--fg-soft, #a3a19b)"/>
<rect x="320.7" y="349.5" width="267.3" height="9" stroke="var(--accent, #059669)"/>
</g>
<g text-anchor="middle" font-size="12">
<text x="241.8" y="309">main context: 10.70 million</text>
<text x="502.1" y="309">helpers: 40% of 17.9 million</text>
<text x="203.1" y="344">main context: 8.04 million</text>
<text x="454.3" y="344">helpers: 53% of 17.3 million</text>
</g>
<g text-anchor="end" font-size="12">
<text x="78" y="323">Oct 11 to 17</text>
<text x="78" y="358">Dec 3 to 9</text>
</g>
<text x="348" y="378" text-anchor="middle" font-size="12" fill="var(--fg-soft, #a3a19b)">tool output read, million tokens per week; the rectangle's width is the main-context part</text>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Area is cost: tokens per week times each token's lifetime price. Delegation narrows the rectangle, a lower k lowers it; either lever alone would claim the shaded corner. Whose compaction lowered k, mine or Claude Code's own from December 3, the figure cannot say.</figcaption>
</figure>

The rectangle got narrower and lower, and the bill fell by $191. The strip that fell away on the right, the tokens that left at December's price, is $36. The strip on top, the price drop on the tokens that stayed, is $117. The rest is the shaded corner: the tokens that left, times the price drop. Either lever pulled alone would have claimed it, so the two savings do not add up. The height did most of the work.

The $36 is the change between two weeks that both had delegation. Against a main session that reads everything itself, with each delegation priced at its own k, the helpers kept $303 of carrying out of the main context in the October week and cost $111, briefs and summaries included: a net $192. In December they cost $110 and kept out $120, a net $10. The lower k had devalued the delegation itself. Had the main session done the helpers' work in calls of its own, each sending its whole context again, the saving rises to at most $391 and $92.

<figure data-art="daten" data-fig="delegation" style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 620 268" role="img" aria-label="Delegation per week, dollars kept out of the main context, cost and net: October 303, 111, 192 to 391; December 120, 110, 10 to 92." font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--fg, #e6e4df)" style="max-width: 620px; width: 100%; height: auto;">
<text x="310" y="16" text-anchor="middle" font-size="12" fill="var(--fg-soft, #a3a19b)" letter-spacing="2">WHAT DELEGATION SAVED PER WEEK</text>
<g font-family="var(--serif, serif)" font-size="14">
<text x="12" y="44">Oct 11 to 17</text>
<text x="12" y="140">Dec 3 to 9</text>
</g>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="start">
<text x="104" y="44">259 delegations, k 100</text>
<text x="104" y="140">251 delegations, k 28</text>
</g>
<g text-anchor="end">
<text x="198" y="68">kept out of the main context</text>
<text x="198" y="88">helpers, briefs, summaries</text>
<text x="198" y="108">net saving</text>
<text x="198" y="164">kept out of the main context</text>
<text x="198" y="184">helpers, briefs, summaries</text>
<text x="198" y="204">net saving</text>
</g>
<g fill="none" stroke="var(--accent, #059669)">
<rect x="208.5" y="58.5" width="241.5" height="10"/>
<rect x="208.5" y="154.5" width="94.7" height="10"/>
</g>
<g fill="var(--fg-soft, #a3a19b)">
<rect x="361.5" y="78" width="89" height="11"/>
<rect x="216.1" y="174" width="87.6" height="11"/>
</g>
<g fill="var(--accent, #059669)">
<rect x="208" y="98" width="153.5" height="11"/>
<rect x="208" y="194" width="8.1" height="11"/>
</g>
<path d="M361.5 103.5H520.5m0 -6v12M216.1 199.5H281.7m0 -6v12" fill="none" stroke="var(--accent, #059669)" stroke-width="2"/>
<text x="458.5" y="68">$303</text>
<text x="458.5" y="88">−$111</text>
<text x="528.5" y="108">$192 to $391</text>
<text x="311.7" y="164">$120</text>
<text x="311.7" y="184">−$110</text>
<text x="289.7" y="204">$10 to $92</text>
<path d="M208 222H528M208 222v4M288 222v4M368 222v4M448 222v4M528 222v4" fill="none" stroke="var(--fg-soft, #a3a19b)" stroke-opacity=".5"/>
<g fill="var(--fg-soft, #a3a19b)" font-size="12" text-anchor="middle">
<text x="208" y="240">$0</text>
<text x="288" y="240">$100</text>
<text x="368" y="240">$200</text>
<text x="448" y="240">$300</text>
<text x="528" y="240">$400</text>
</g>
</svg>
<figcaption style="font-size: 0.85em; color: var(--fg-soft, #999); max-width: 34em; margin: 0.5rem auto 0;">Counted against a main session reading everything itself. Subagent spend stayed flat; what it saved shrank because k, which prices each saving, fell. The net range runs from the saving on reading alone to the saving including the turns the main session would have needed.</figcaption>
</figure>

For your own setup I would measure k before anything else and compute the break-even with it. If it is high, I would shorten the stay before adding helpers. My idle timer was far less work than helpers with their briefs and a break-even, though I cannot say how much of the fall in k is its doing.

## What the December week cannot tell me

The voice session is only one of 351 sessions in the December week, so idle compaction there cannot explain all of k. Claude Code's own compaction at about 370,000 tokens began on that week's first day, and on December 7 I set the voice session back to the old threshold. The split of the $191 is arithmetic on two factors, not a statement about cause.

## Back to the belief

Garg's article separates what he measured, the cost of getting isolation wrong, from what he believes, that a lighter orchestrator decides better. My numbers add to the first part: delegation saved a net $192 to $391 a week at k 100 and $10 to $92 at k 28. I kept it anyway, because a main session with little to carry is what lets me afford a strong model in it. Garg would call that a belief, and so do I.

Since October 31 I have not noticed the voice session forgetting anything after a compaction. I only watched for it; I did not measure it. Whether a main session that forgets after every quiet half hour decides as well as one that remembers, I still do not know.

*Sources:*<br>
[1] *The Orchestrator's Tax*, R. Garg (2026). [martinfowler.com](https://martinfowler.com/articles/orchestrator-tax.html)<br>
[2] *Subagents for better context management*, Thoughtworks Technology Radar (2026). [thoughtworks.com](https://www.thoughtworks.com/radar/techniques/subagents-for-better-context-management)<br>
[3] *Subagents*, Agentic Engineering Patterns, S. Willison (2026). [simonwillison.net](https://simonwillison.net/guides/agentic-engineering-patterns/subagents/)<br>
[4] *Pricing*, Anthropic (2026). [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing)
