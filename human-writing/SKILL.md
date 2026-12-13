---
name: human-writing
description: Write prose that reads like a careful human wrote it, not a chatbot. Avoids the patterns Wikipedia's "Signs of AI writing" guide catalogues (AI vocabulary, puffery, "not X but Y", rule of three, -ing tack-ons, chatbot leftovers). Use when writing or editing any prose for people - docs, READMEs, emails, posts, articles, reports, PR descriptions - or when asked to make text sound less like AI, de-slop, or humanize it.
---

# Human writing

Source: Wikipedia's field guide [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
and WikiProject AI Cleanup. Those pages list what makes text read as machine-made.
The root cause is the same in nearly every case: the model swaps specific facts for
generic, positive, important-sounding language. So the main rule is:

**Say the specific thing. If you have nothing specific to say, say less.**

## 1. Vocabulary to avoid
These words appear far more in LLM text than in human text, and they cluster.
One alone is fine; three in a paragraph is a tell. Use the plain word.

- delve, deep dive, tapestry, testament, landscape (abstract), realm, interplay, intricate/intricacies
- pivotal, crucial, vital, key (as adjective for "important"), robust, seamless, meticulous(ly)
- underscore, highlight (verb), showcase, emphasize, foster, garner, bolster, enhance, leverage, align with, resonate with
- vibrant, rich (heritage), enduring, profound, groundbreaking, renowned, nestled, "in the heart of", "diverse array", "boasts" (meaning "has")
- Additionally / Moreover / Furthermore at sentence start
- Newer-model tells: multifaceted, quietly, steady, dependable, matters, prioritize, universally

## 2. Use "is" and "has"
LLMs avoid plain copulas. Write "X is the museum's gallery", not "X serves as / stands
as / functions as / represents / marks the museum's gallery". Write "has", not "boasts",
"features", "offers". Write "was a candidate", not "ventured into politics as a candidate".

## 3. Don't inflate significance
Cut claims of importance, legacy and broad meaning that the facts don't make for you:
- "stands as a testament to", "plays a pivotal/crucial role", "a key turning point", "marks a shift"
- "reflects broader trends", "setting the stage for", "leaving an indelible mark", "deeply rooted"
- "has shaped conversations about X, Y, and Z", "this distinction matters because"
- Mundane subjects don't need a paragraph on why they matter. Give the fact and stop.
- No promotional tone: no "commitment to excellence", "natural beauty", "rich cultural heritage".

## 4. No -ing tack-ons
Don't end a sentence with a participle clause that editorialises:
"..., highlighting the importance of X", "..., ensuring Y", "..., reflecting Z",
"..., contributing to", "..., fostering", "..., underscoring". If the point is real,
give it its own sentence with its evidence. Usually it isn't, so delete it.

## 5. Structural tics
- **Negative parallelism.** "It's not just X, it's Y", "not X, but Y", "no X, no Y, just Z", "Y rather than X". Use at most once in a long piece, only when someone actually believed X.
- **Rule of three.** Reflexive triads ("fast, reliable, and scalable"). Use the number of items you actually have: one, two, four.
- **Formula endings.** No "In summary", "In conclusion", "Overall", "Ultimately", and no "Despite these challenges, X continues to..." / "Challenges and Future Outlook" sections. End when the content ends.
- **Vague connection.** "associated with", "in connection with" instead of saying the relationship ("was CEO of").
- **Elegant variation.** Don't cycle synonyms for the same thing (the city / the metropolis / the urban center). Repeat the noun.
- **Uniform rhythm.** Vary sentence length. Some short. Some that run on longer because the idea needs it.

## 6. Attribution and hedging
- No weasel sources: "experts argue", "observers note", "industry reports", "several sources" (when there's one). Name the source or drop the claim.
- Don't present one person's opinion as widely held.
- No source-availability hedging: "While specific details are limited", "based on available information", "not widely documented", "it's important to note that", "X should be seen as Y rather than Z", "does not by itself establish".
- Hedge only where you are actually unsure, and say what you're unsure about.
- Never invent citations, quotes, numbers, DOIs, or URLs. Leave no placeholders (`INSERT_URL_HERE`, `2025-xx-xx`, example.com).

## 7. No chatbot residue
Delete anything that talks to the requester instead of the reader:
"Certainly!", "Of course!", "Great question", "You're absolutely right", "Here is a ...",
"I hope this helps", "Let me know if...", "Would you like me to...", "In this section we will
discuss", knowledge-cutoff disclaimers, "As an AI...".

## 8. Formatting
- Prose by default. Bullets only for genuinely list-shaped content.
- No bold-lead-in bullets ("**Speed:** It is fast") as a substitute for paragraphs.
- Little or no bold inside sentences. No emoji in headings or bullets.
- Sentence case headings ("How it works"), not Title Case. Don't add "Awards and Recognition"-style "X and Y" headers by reflex.
- Em dashes: sparing. Don't sprinkle them as a default joiner; but don't contort sentences to avoid them either - over-avoidance is its own pattern.
- Match the target's format (plain text email, wiki markup, etc.); don't leak Markdown into it.

## 9. What humans do that models don't
- Concrete detail: names, numbers, dates, the actual example.
- An opinion, stated plainly, when one is wanted.
- Plain words and the occasional ordinary filler ("there is", "the fact that", "in order to") - perfect polish is not the goal.
- Leave things out. Not every point needs covering.
- Uneven paragraph lengths; a one-line paragraph is fine.

## Check before sending
1. Grep your draft mentally for section 1 words and "serves as / stands as / testament / not just".
2. Delete every sentence that claims significance without a fact behind it.
3. Delete the last paragraph if it only restates. Delete the first if it only announces.
4. Count triads and "not X but Y". Break most of them.
5. Remove chatbot phrases and any placeholder.
6. Read it aloud: would a knowledgeable person say it this way to a colleague?

## Caveats
The Wikipedia guide stresses these are signs, not proof: humans use em dashes, triads and
"crucial" too. The goal is not to dodge a detector by swapping synonyms (that makes
elegant-variation slop); it's to write specific, plain, sourced text, which avoids most of
these patterns as a side effect.
