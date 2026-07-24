---
title: The Generator Was the Wrong Instinct
date: 2026-07-24
slug: the-generator-was-the-wrong-instinct
description: A slide generator that had worked for two years broke the moment I pointed it at an editable file, and why editability quietly turns a quality problem into a verification problem.
---

Two years ago I built a small tool I am still a little proud of. Give it a title and some content and it generates a slide deck: one self-contained HTML file, no dependencies, opens in any browser, prints to a clean PDF. It holds a house style, a fixed palette and hard geometry, so that whatever comes out is on-brand whether I look at it or not. It works. It has worked for two years. And the way it works is a generator: intent goes in one end, a finished artifact comes out the other, and the code in between is the only thing that ever writes a file.

That is a good shape, and reaching for it is the correct reflex when you wire a language model to a file format. I want to be clear about that up front, because this is a story about the same instinct being right for years and then, one format later, being specifically and instructively wrong.

The next format was [Bento](https://bento.page). If you have not seen it: a Bento deck is a single `.bento.html` file that carries its own editor. You open the file and you are not looking at a rendered slideshow, you are looking at a running application: viewer, editor, and document folded into one artifact, with no server, no account, and no cloud link behind it. Its makers call it *the office suite that fits in a file*, and they mean it literally: Slides is the first app, with Docs and Sheets to follow, each one shipping as its own self-contained file with the app inside it. The pitch is portability, the pitch is correct, and it quietly undersells what actually happens.

Here is what actually happens. Because the file *is* the app, the file is editable by a human, in the browser, at any time. Bento leans all the way into this; its makers even ship an [agent skill](https://bento.page) so an assistant can take *make me a deck about X* from an empty folder to a finished, opened file in a single pass. Wiring my own assistant to it was the obvious move. So I built my slide generator again, the proven shape, pointed at the new format. And the instinct that had been right for two years broke on contact.

## A generator is write-only

A generator maps one direction: intent to artifact. That is not a limitation when the artifact is dead on arrival. My old decks are static HTML. You open one, you read it, you export a PDF. Nobody drags a rectangle four pixels to the left. There is exactly one author and it lives upstream, in the code, and the file downstream is a leaf. Read-only by nature. The generator owns it completely because nothing else ever writes to it.

A Bento deck is not a leaf. A colleague opens it, likes it, and moves a box. Now there are two authors, my generator and that person, and one of them is structurally blind to the other. Re-run the generator and it does the only thing it knows: it writes the whole file from the upstream source, silently erasing every edit the human made, with no warning and no recoverable copy. The same code that was a convenience for two years is, against a living file, a shredder.

<figure style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 300" role="img" aria-label="Left: a one-way pipeline from intent through a generator to a dead file, one author upstream. Right: a living document with a human and an agent editing it directly, two peers on one file." style="max-width: 620px; width: 100%; height: auto;">
  <defs>
    <marker id="ah1" markerWidth="10" markerHeight="10" refX="7" refY="3" orient="auto-start-reverse">
      <path d="M0,0 L7,3 L0,6 Z" fill="var(--fg, #e6e4df)"/>
    </marker>
  </defs>
  <line x1="320" y1="28" x2="320" y2="272" stroke="var(--rule, #555)" stroke-width="1" stroke-dasharray="4 5"/>

  <text x="150" y="30" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="12.5" letter-spacing="1.5" fill="var(--muted, #9a978f)">STATIC HTML · A GENERATOR</text>
  <rect x="60" y="48" width="180" height="40" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.3"/>
  <text x="150" y="73" text-anchor="middle" font-family="var(--serif, serif)" font-size="17" fill="var(--fg, #e6e4df)">intent</text>
  <line x1="150" y1="88" x2="150" y2="116" stroke="var(--fg, #e6e4df)" stroke-width="1.3" marker-end="url(#ah1)"/>
  <rect x="60" y="118" width="180" height="40" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.3"/>
  <text x="150" y="143" text-anchor="middle" font-family="var(--serif, serif)" font-size="17" fill="var(--fg, #e6e4df)">the generator</text>
  <line x1="150" y1="158" x2="150" y2="186" stroke="var(--fg, #e6e4df)" stroke-width="1.3" marker-end="url(#ah1)"/>
  <rect x="60" y="188" width="180" height="40" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.3"/>
  <text x="150" y="213" text-anchor="middle" font-family="var(--serif, serif)" font-size="17" fill="var(--fg, #e6e4df)">a dead file</text>
  <text x="150" y="253" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--muted, #9a978f)">one author, upstream</text>

  <text x="490" y="30" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="12.5" letter-spacing="1.5" fill="var(--muted, #9a978f)">LIVING FILE · IN PLACE</text>
  <rect x="400" y="50" width="180" height="38" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.3"/>
  <text x="490" y="74" text-anchor="middle" font-family="var(--serif, serif)" font-size="17" fill="var(--fg, #e6e4df)">a human</text>
  <rect x="400" y="121" width="180" height="46" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="2.2"/>
  <text x="490" y="150" text-anchor="middle" font-family="var(--serif, serif)" font-size="17" fill="var(--fg, #e6e4df)">the document</text>
  <rect x="400" y="200" width="180" height="38" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.3"/>
  <text x="490" y="224" text-anchor="middle" font-family="var(--serif, serif)" font-size="17" fill="var(--fg, #e6e4df)">an agent</text>
  <line x1="490" y1="88" x2="490" y2="119" stroke="var(--fg, #e6e4df)" stroke-width="1.3" marker-start="url(#ah1)" marker-end="url(#ah1)"/>
  <line x1="490" y1="167" x2="490" y2="198" stroke="var(--fg, #e6e4df)" stroke-width="1.3" marker-start="url(#ah1)" marker-end="url(#ah1)"/>
  <text x="490" y="264" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--muted, #9a978f)">two peers, one file</text>
</svg>
</figure>

I noticed the shape of the problem by the shape of the thing I built to contain it. I wrote a guard: fingerprint the document the generator produced, and on the next run, if the file on disk no longer matched, if a human had touched it, refuse to overwrite and drop the freshly generated version in a sidecar file beside the original for the person to reconcile by hand. It worked. It was also a confession. When your safety mechanism exists to protect a document from your own tool, the tool is standing in the wrong place. The sidecar was me negotiating a truce with a medium I was fighting. You do not need a truce with a medium you are working *with*.

## The document is the source of truth

The fix was to stop generating. Not to generate more carefully. To stop.

In the new arrangement the agent does exactly what the human does: it opens the file and edits the document in place. It reads the structured document inside the file, changes the parts it means to change, and leaves everything else untouched, including whatever a person did last Tuesday. There is no upstream source anymore, because the document *is* the source. The human and the agent are peers now, two editors taking turns on one living file, and neither regenerates it from anything. Nothing is overwritten because there is nothing to overwrite. The entire class of failure I had built a fingerprinting guard to survive simply stopped existing, the way a disease stops mattering when you drain the swamp.

The generator did not die. It shrank to its honest size, a bulk tool for the rare case where you genuinely want to mint fifty fresh decks from a spreadsheet with no human in the loop. For anything a person will touch, the agent edits in place, as a peer. That is the move the portability story misses. Bento does not only collapse the app into the file. It collapses the author into the tool. And that collapse is what breaks the generator: you cannot own a document with a write-only tool once someone else has an equal claim to write it.

## Something had to move

But the generator had been carrying something for free, and when I tore it out I felt the weight land.

It had been carrying the guarantee. My old static decks are on-brand *by construction*: the only code path that produces a file already obeys the house style, so there is no way to be wrong. The palette holds because the generator is mechanically incapable of emitting a color that isn't in it. The guarantee was free because it was structural, upstream, on the single road to an artifact.

The instant I let a human and an agent write the document directly, that guarantee evaporated. Anyone can now type a rounded corner or pick a red that isn't in the palette. The rule still exists as an intention, but it has nowhere to live. The one place it had been enforced, the generator, is no longer on the road between intent and artifact. There is no single road anymore.

<figure style="margin: 2.5rem auto; text-align: center;">
<svg viewBox="0 0 640 300" role="img" aria-label="Left, by construction: the only path to a file runs through a generator that has the rules baked in. Right, by checking: a human and an agent both write the document, and every state passes through a validator gate." style="max-width: 620px; width: 100%; height: auto;">
  <defs>
    <marker id="ah2" markerWidth="10" markerHeight="10" refX="7" refY="3" orient="auto-start-reverse">
      <path d="M0,0 L7,3 L0,6 Z" fill="var(--fg, #e6e4df)"/>
    </marker>
  </defs>
  <line x1="320" y1="28" x2="320" y2="272" stroke="var(--rule, #555)" stroke-width="1" stroke-dasharray="4 5"/>

  <text x="150" y="30" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="12.5" letter-spacing="1.5" fill="var(--muted, #9a978f)">BY CONSTRUCTION</text>
  <rect x="70" y="50" width="160" height="36" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.3"/>
  <text x="150" y="73" text-anchor="middle" font-family="var(--serif, serif)" font-size="16" fill="var(--fg, #e6e4df)">intent</text>
  <line x1="150" y1="86" x2="150" y2="112" stroke="var(--fg, #e6e4df)" stroke-width="1.3" marker-end="url(#ah2)"/>
  <rect x="70" y="114" width="160" height="60" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.3"/>
  <text x="150" y="138" text-anchor="middle" font-family="var(--serif, serif)" font-size="16" fill="var(--fg, #e6e4df)">the generator</text>
  <rect x="92" y="146" width="116" height="20" fill="none" stroke="var(--muted, #9a978f)" stroke-width="1" stroke-dasharray="3 3"/>
  <text x="150" y="160" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="11" fill="var(--muted, #9a978f)">rules baked in</text>
  <line x1="150" y1="174" x2="150" y2="200" stroke="var(--fg, #e6e4df)" stroke-width="1.3" marker-end="url(#ah2)"/>
  <rect x="70" y="202" width="160" height="36" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.3"/>
  <text x="150" y="225" text-anchor="middle" font-family="var(--serif, serif)" font-size="16" fill="var(--fg, #e6e4df)">on-brand file</text>
  <text x="150" y="258" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--muted, #9a978f)">the guarantee is upstream</text>

  <text x="490" y="30" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="12.5" letter-spacing="1.5" fill="var(--muted, #9a978f)">BY CHECKING</text>
  <rect x="352" y="48" width="120" height="36" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.3"/>
  <text x="412" y="71" text-anchor="middle" font-family="var(--serif, serif)" font-size="16" fill="var(--fg, #e6e4df)">a human</text>
  <rect x="508" y="48" width="120" height="36" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.3"/>
  <text x="568" y="71" text-anchor="middle" font-family="var(--serif, serif)" font-size="16" fill="var(--fg, #e6e4df)">an agent</text>
  <rect x="430" y="116" width="120" height="40" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="2.2"/>
  <text x="490" y="141" text-anchor="middle" font-family="var(--serif, serif)" font-size="16" fill="var(--fg, #e6e4df)">document</text>
  <line x1="412" y1="84" x2="470" y2="114" stroke="var(--fg, #e6e4df)" stroke-width="1.3" marker-end="url(#ah2)"/>
  <line x1="568" y1="84" x2="510" y2="114" stroke="var(--fg, #e6e4df)" stroke-width="1.3" marker-end="url(#ah2)"/>
  <line x1="490" y1="156" x2="490" y2="184" stroke="var(--fg, #e6e4df)" stroke-width="1.3" marker-end="url(#ah2)"/>
  <rect x="418" y="186" width="144" height="40" fill="none" stroke="var(--fg, #e6e4df)" stroke-width="1.6"/>
  <text x="490" y="211" text-anchor="middle" font-family="var(--serif, serif)" font-size="16" fill="var(--fg, #e6e4df)">the validator</text>
  <text x="490" y="258" text-anchor="middle" font-family="var(--sans, sans-serif)" font-size="12.5" fill="var(--muted, #9a978f)">a gate both authors pass</text>
</svg>
</figure>

Readers of the changelog will recognize this move, because it is the oldest one in the verification playbook: a guarantee that used to hold by construction, once the system opens up, has to migrate from construction to *checking*. So I built the checker. A small standalone validator that runs on any finished `.bento.html`, no matter who or what produced it, and enforces the house rules against the document itself instead of the generator. By-construction became by-checking.

And this is the part that surprised me. It was not a downgrade. It was strictly more coverage. The generator could only ever vouch for its own output; it was constitutionally unable to say anything about a deck a human had edited. The validator polices *both* authors, the agent's writes and the person's, because it inspects states of the world, not the intentions of a producer. The guarantee got weaker in one sense (it is now a claim you check, not a fact you assume) and much stronger in another (it now covers the collaborator the generator never could). Which is the whole lesson of unsupervised autonomy compressed into one build: how much you can let another writer touch the document without watching them is exactly how good your validator is. Editability did not remove the need for a guarantee. It moved the guarantee to the one gate both authors pass through.

## And then the validator didn't validate

There is a last turn, and it is the failure, not the design, that carries the point.

I had agents review the whole thing adversarially before I trusted it, the sensible reflex when you are about to let a tool run unsupervised. And the review found that my validator, the object whose entire reason for existing was to enforce the palette, was passing colors it should have caught. It checked the obvious places and stopped there. A color written a slightly different but perfectly legal way, or tucked one level down inside a gradient, sailed straight through with a green check.

Sit with the recursion for a second. I had correctly diagnosed that opening the artifact to editing turns a quality problem into a verification problem. I had correctly moved the guarantee from the generator to a validator. And then I failed the verification. Quietly, confidently, with a passing status line, which is precisely the failure mode that makes an unexamined green check more dangerous than no check at all. A validator that doesn't validate is worse than none, because none doesn't lie to you.

That is the whole thing, really. The batch era's instinct is the generator: intent in, artifact out, done, and the guarantee rides along in the machinery for free. It is the right instinct for a dead file, and it was right in my slide tool for two years. The agent era's artifacts are increasingly alive: documents, spreadsheets, notebooks, design files, the code itself, all opened and changed by people and agents in turns. For those, the generator is nostalgia. Build two things instead. An editor, so the agent works the living document in place like the peer it now is. And a validator, because the guarantee that used to be free is now something you earn on every state, and had better actually run.

Bento's real disruption is not that the app fits in the file. It is that the file, by being alive, quietly turns editability into a verification problem, and hands the bill to whoever was still reaching for a generator.
