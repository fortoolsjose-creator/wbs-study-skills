# AI writing signs: what to avoid and what to write instead

Source: Wikipedia "Signs of AI writing" (WikiProject AI Cleanup, Dec 2026 snapshot). It is a field guide to the habits of chatbot prose. Use it as a checklist while drafting and again in step 6 (before `no-ai-slop` and `humanizer`).

## Core rules

1. **Cause.** LLMs regress to the mean: the most statistically likely, most widely applicable, most positive wording. Specific, unusual, nuanced facts get swapped for generic praise ("inventor of the first train-coupling device" becomes "a revolutionary titan of industry"). The subject gets vaguer and more exaggerated at once. Fix: put the specific fact back.
2. **Fix the cause.** A sign points at a deeper problem (an unsupported claim, a missing source, no real point). Deleting the flagged word and keeping the empty claim only makes the text harder to detect. Ask "what is the concrete fact here?" and write that.
3. **No single tell proves anything.** Humans write some of these too. Density is the signal: many signs together, repeated, in the same passage. Clear a passage of clusters, not only isolated words.
4. **Vocabulary drifts by model and year.** Swapping one flagged word for a synonym does not help, because the pattern (inflation, vagueness, formula) survives. A word is flagged for the way it is used: "underscore" the underline mark or "landscape" the scenery are fine.
5. **Durable signs outrank surface signs.** Structural habits last across model versions: frequent use of the rule of three (B6) and negative parallelism (B4). Surface signs fade fast once people learn them, as em dashes did after chatbots were identified by them. Weight a cluster of durable signs above a stray em dash, and rewrite durable patterns even when the surface words look clean.
6. **Output of a model that is told to avoid a sign shifts to the next sign.** Em dashes suppressed leads to flat comma-and-period rhythm in short 8 to 20 word sentences. Vary rhythm on purpose.

## A. Content signs

### A1. Inflated significance, legacy, broader trends
Words to watch: stands/serves as, is a testament/reminder, a crucial/pivotal/vital/significant/key role/moment, underscores/highlights its importance/significance, reflects broader, symbolizing its ongoing/enduring/lasting, contributing to the, setting the stage for, marking/shaping the, represents/marks a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted, forms part of the wider, "the distinction matters because".
- Adds statements that an arbitrary detail "represents" or "contributes to" a bigger topic. Appears even for trivia (etymology, population figures).
- Sometimes opens with a hedge that the subject is minor, then claims importance anyway.
- Pattern examples: "marking a pivotal moment in the evolution of regional statistics"; "helped solidify its role as a regional hub"; "highlights the enduring legacy of the community's resistance"; "reflects the importance of the location as a route station"; "the episode indicates that X regarded Y as a serious threat" (interpretation stated as fact).
- Biology and nature subjects: inflated ties to "the broader ecosystem", labouring conservation status and "preservation efforts" that may not exist, "vital for cultural heritage".
- **Influence-on-discussion variant.** Words to watch: has/have shaped conversations/discussions/debate about. Often in threes: "has generated debate about authenticity, consent, and the psychological effects of...", "prompted broader reflection on mortality and memory".
- **Write instead:** one concrete event, date, number or named effect with a source. If no specific effect exists, cut the sentence.

### A2. Notability and media-coverage padding
Words to watch: independent coverage, local/regional/national media outlets, music/business/tech outlets, trade publications, cited/featured/profiled in.
- Proves importance by listing outlets and naming their type ("featured in Vogue, Wired, and other prominent media outlets"; "extensively documented across major national and regional media networks"). The focus is on the sources (their kind, availability, search visibility), and it echoes the wording of Wikipedia's own guidelines.
- Often credits the source with the writer's own superficial analysis.
- **Write instead:** say what the source reported, with a citation. Never write that the source exists as proof of importance.

### A3. Emphasis on identification by primary or tertiary sources (2026)
Words to watch: databases/records/listings/filings/materials identify/list/describe X as..., was identified by [source] as..., is listed in, their professional profile lists, "His institutional CV also records...", "His parliamentary biography records that...".
- Stresses that a CV, website, directory or archive "identifies" or "records" a trivial or uncontested fact. Stronger when the fact is trivial.
- **Write instead:** state the fact and cite the record.

### A4. Online presence
Words to watch: maintains an active / a strong digital presence, social media presence. Cut unless the presence is the topic.

### A5. Superficial analysis (the trailing "-ing" clause)
Words to watch: highlighting/underscoring/emphasizing..., ensuring..., reflecting/symbolizing..., contributing to..., cultivating/fostering..., encompassing..., enhancing..., valuable insights, align/resonate with.
- A present-participle phrase bolted to the end of a sentence to add meaning: "...creating a lively community", "...further enhancing its significance", "...showcasing how these dishes have integrated", "...demonstrating the ongoing relevance of his research".
- Retrieval-enabled models attach the claim to a named source ("Roger Ebert highlighted the lasting influence") whether or not the source says it.
- Also fills with tourist-brochure lines ("captivates both residents and visitors alike", "stunning natural beauty") and "symbolism" stacked on neutral details (colours "resonate with the region's natural beauty").
- **Write instead:** end the sentence at its fact. Add analysis only as a separate, evidenced, attributed claim.

### A6. Vague connection or association
Words to watch: in connection with/to, connected with/to, in association with, associated with, particularly/widely associated.
- Replaces a direct relation: "was associated with leadership of ExampleCorp", "became associated with musical education", "in connection with her work founding X".
- **Write instead:** the real relation and date ("was CEO of ExampleCorp in 2017", "taught violin at X").

### A7. Vague attributions and overgeneralised opinion (weasel wording; older examples, still worth catching)
Words to watch: Industry reports, Observers have cited, Experts argue, Some critics argue, several sources/publications (when few are cited), "widely interpreted as", "is described in scholarship as", "such as" before a list that implies more exist.
- One or two sources presented as a consensus; one "reviewer" turned into "scholars"; example lists implied to be non-exhaustive with no basis.
- **Write instead:** name the person or study, give the count, cite it.

### A8. Outline-style "challenges and future prospects" endings
Words to watch: Despite its... faces several challenges..., Despite these challenges, Challenges and Legacy, Future Outlook, Future Directions, "continues to thrive", "positions X as a critical component for...".
- Formula: positive statement, "Despite this, X faces challenges including [...]", then a vaguely optimistic close or speculation about initiatives. Often a rigid outline with a separate "Future Prospects" section. The flag is the formula; mentioning a real challenge is fine.
- **Write instead:** specific, sourced problems with their specific consequences. End on the last fact.

### A9. "X and Y" headers and "Awards and recognition"
Headers shaped "Challenges and Legacy", "Awards and recognition", "Recognition", "Legacy and impact" are near-ubiquitous in AI output. Use a plain header that names the content, and include it only if the content exists.

## B. Language and grammar signs

### B1. AI vocabulary (density matters; words co-occur)
Core list: Additionally (esp. sentence-initial), align with, boasts (meaning "has"), bolstered, crucial, deep dive, delve, emphasizing, enduring, enhance, fostering, garner, highlight (verb), interplay, intricate/intricacies, landscape (abstract noun), meticulous/meticulously, pivotal, robust, showcase, tapestry (abstract noun), testament, underscore (verb), valuable, vibrant.
Era groups (approximate, use the later list for current model output):
- 2023 to mid-2024 (GPT-4): Additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant.
- Mid-2024 to mid-2025 (GPT-4o): align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant.
- Mid-2025 to mid-2026 (GPT-5): emphasizing, enhance, highlighting, showcasing, plus the notability-padding phrases in A2.
- Mid-2026 on (GPT-6, lower confidence, source flagged unreliable): challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally, with many periods and commas and short sentences within a strict 8 to 20 word band.
- Grok: pseudo-scientific words (causal, empirical, correlate), still "underscore" in 2026.
- Pairs that cluster: "rich tapestry", "vibrant culture", "intricate and diverse fusion", "enduring testament", "valuable insights", "delve into the intricacies".
- **Write instead:** the plain verb. has, shows, says, uses, helps, matters because [reason].

### B2. Avoiding "is/are" (copula avoidance)
Words to watch: serves as/stands as/marks/functions as/operates as/represents [a], boasts/features/maintains/offers [a], refers to, "ventured into politics as a candidate" (for "was a candidate"), "began his career as" (for "was").
- Studies show over 10% fewer "is/are" in post-2022 academic writing; AI copyedits "improve" text this way. Lead sentences swap "X is..." for "X refers to...", as though the article were about the term.
- (Not the present perfect "has been featured".)
- **Write instead:** "is", "are", "has". "The gallery has four spaces", not "The gallery boasts four separate spaces".

### B3. Missing concrete comparisons (the "penguin" sign)
Words to watch: remarkably small/large, quickly, efficiently, multifaceted.
- AI avoids a direct, familiar comparison and uses an abstract one: "boasts 15 employees, highlighting its status as a remarkably small but growing company" versus "15 employees, below the typical size of an emperor penguin breeding colony".
- **Write instead:** a measured or concrete comparison ("smaller than X", "twice Y").

### B4. Negative parallelism (contrast structures)
Three shapes, all stereotyped AI signs:
- **Not just X, but also Y:** "not only..., but also...", "It is not just..., it's...", "This doesn't just undermine X; it questions Y", "However" turns: "took a path that intertwined both personal ambition and familial complexities".
- **Not X, but Y:** "It's not..., it's...", "no..., no..., just...", "This isn't X, it's Y", "not a mirror but a portal", "not a career, not a body of work, just a moment".
- **Y rather than X** (increasingly common): "emphasized suppression rather than ideological purity", "Rather than introducing a new decompiler, it acts as an interface...", "a bridge rather than a replacement".
- Also across sentences: "He hailed from the esteemed family. His life, however, took a path that...".
- **Write instead:** state the positive claim once, directly. Drop the straw-man misconception.

### B5. Titles as proper nouns in leads
For list or broad-topic titles, the opening sentence defines the title as if it were an entity: "The 'List of songs about Mexico' is a curated compilation of...", "Historic churches of Lamont County refers to...", "Afghan nationalism under Sher Shah Suri refers to the deliberate political mobilisation of...". Start with the subject itself in natural words.

### B6. Rule of three
Adjective, adjective, adjective. Short phrase, short phrase, and short phrase. "Authenticity, consent, and the psychological effects". Triplets make shallow analysis look complete and appear even in places people never bother with flourishes (edit summaries). Also seen as three bold-labelled bullets. **Write instead:** list the number of items that exist, as many as the evidence supports (one, two, four).

### B7. Hedges and over-qualified closings (see D2).

## C. Style and formatting signs
- Title Case in headings (use sentence case).
- Bold sprinkled through prose, including broken Markdown asterisks (`**word**`) left in plain text.
- Inline-header vertical lists: "**Standard Rotary Saws**: Typically used for...", "**Heavy-Duty**: Designed for...".
- Wrong heading levels (a level-1 title repeated, several level-1 headings).
- Emoji at the start of headings or list items.
- Curly quotes and apostrophes (“ ” ’) where the document uses straight ones. Match the document's convention.
- Markdown leaking into non-Markdown output: asterisks for bold, `#` for headings, `---` dividers, code fences wrapped round prose, Markdown-style links.
- Over-structured output: headings, bullet lists and a "Conclusion" for content that wants two paragraphs.
- Em dash overuse (2022 to Sept 2026): used where commas, brackets, colons or hyphens fit, and in punched-up sales-style clauses. The house rule is no em dashes. Do not replace them all with commas; recast the sentence.

## D. Chatbot communication left in the text

### D1. Collaborative or correspondence phrases
Words to watch: a Wikipedia-style article (or "a [genre] about X"), I hope this helps, Of course!, Certainly!, You're absolutely right!, Would you like..., is there anything else, let me know, more detailed breakdown, here is a..., "Absolutely! Here's an in-depth essay on...", "If you have any more questions, feel free to ask", "I hope you find this essay informative and engaging!". Also warm coaching tone, emoji reassurance ("You are exactly where you should be"), and options menus ("1. Recommended: 2. More formal: 3. Closer to the original"). Delete all of it. Check for hidden notes and annotations too.

### D2. Hedging disclaimers about sources and usage
- **Mid-2026 on:** "[claim] should be treated/presented as [speculative/symbolic/partial] rather than [definitive/verified/complete]", "based on available information", "...does not (by itself) establish that...", "While specific details are limited/scarce...", "not widely available/documented/disclosed", "...in the provided sources / search results...", "should not be confused with [other topic]" (less reliable). Corrective framings and "the numerical figure should not be treated as an exact census".
- **2024 to 2025:** formulaic claims that expected information is "not publicly available" or "not found in web searches", with speculation about what it "likely" is. For people: "maintains a low profile", "keeps personal details private".
- **2023 to 2024:** didactic "it's important to note..." advice to an imagined reader (safety, jurisdiction differences) and partial refusals.
- Where support is thin, the fix is to find the source or leave the claim out. Do not narrate the gap.

### D3. Placeholders and leftovers
- Fill-in templates: [Insert source here], INSERT_SOURCE_URL, "2026-XX-XX" dates, "Name", "[Company]", example.com or example.com/source1 links.
- Editing notes to the user: [Add/Check/Verify/Confirm]... before publishing, Editor/drafting/submission note, once confirmed/available, source audit, "see note below".
- Knowledge-cutoff statements (2022 to 2023): "As of my last knowledge update", "Up to my last training update".
- Prompt refusals: "As an AI language model", "I cannot offer medical advice, but I can...", "I'm sorry...".
- Abrupt cut-off mid-sentence from token limits.
- Section summaries: "In summary", "In conclusion", "Overall", a paragraph that restates the paragraph, a "Conclusion" section added by default.

### D4. Leaked tool markup
`contentReference[oaicite:1]`, `utm_source=openai`, `utm_source=chatgpt.com`, `utm_source=copilot.com`, `referrer=grok.com`, `↩` footnote characters, doubled footnote syntax after every sentence. Strip all of them from pasted text and URLs. A UTM tag shows an AI found the source, which is why every source still needs to be opened and read.

## E. Citation signs (hallucination checks)
- Several dead links in one draft, especially ones missing from the Internet Archive.
- DOI or ISBN that does not resolve or fails the ISBN checksum.
- DOI that resolves to an unrelated paper.
- Real book, no page number, and the cited pages do not contain the claim. Search the text for the claim.
- Citing a source the writer never opened. This ties to the "real sources only, V1 to V4" rule: open each source, check the exact passage.
- Sources listed in the bibliography and never cited in the text.
- Citation access dates that look outdated for the draft date.

## F. Comment and argument tone (replies, feedback, peer review)
- Misquoted or invented policy or guideline shortcuts.
- Headings and sections inside a short reply.
- Customer-service register: "I have carefully reviewed", "apologies for any inconvenience", "please point out specific issues and I will resolve them".
- Claims of human effort, "this reflects my own thoughts".
- Asking critics to say what to improve.
- Dismissing concerns as "unsubstantiated speculation".
- Over-citing rules to justify a plain edit. Human notes are short ("fixed typo", "added source"), and AI notes are procedural: "ensured X adheres to...", "refined/enhanced/streamlined/improved", "while preserving/retaining/avoiding...", "with sourced/verified information", "added independent, reliable, secondary sources", naming every parameter touched, and mentioning that the reviewer's feedback was addressed. Any change note, commit message or AI-use note follows the same rule: say what changed in plain words, once.

## G. Signs of human writing (use these as targets)
- Simple "is/has" phrases ("there is a", "it has a").
- Plain words over stiff or euphemistic ones: wrote (not authored), moved (not relocated), used (not utilised), tried (not attempted), died (not passed away).
- Definite and superlative statements when the source supports them: "the first", "the only", "one of the best".
- Natural qualifiers and intensifiers: very, perhaps, tends to.
- Isolated wordy constructions that humans leave in: as a result of, in order to, all of the, a part of, the fact that.
- Specific names, numbers, dates, places, and odd details.
- Uneven rhythm: short and long sentences mixed, no strict length band.
- Repeating a plain word when the noun is the same. Rotating synonyms for one thing ("the company", "the firm", "the organisation", "the enterprise") is "elegant variation", a mark of older models and also of non-native writers taught to avoid repetition.
- Being able to explain each choice in the writing, including why a source was used.
- Consistency with the writer's earlier style. A sudden jump to flawless, generic prose reads as AI use.

## H. Do not treat these as signs
Perfect grammar, formal or "fancy" words in general, mixed casual and clinical register, bland prose, isolated transition words (Additionally, Consequently, Notably appear in much human essay writing), unsourced content, correct formatting. Detectors (GPTZero, Pangram) have non-trivial error rates. Humans spot AI text barely better than chance, so check against the sign lists above and the density rule, not on gut feel.

## I. Historical tells (older models, still seen from cheaper tools)
- Promotional and travel-brochure tone: boasts a, vibrant, rich, profound, enhancing, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, featuring, diverse array.
- Knowledge-cutoff statements, "As an AI language model", section summaries, abrupt cut-offs, outdated access dates, elegant variation, em dash overuse. Details are in sections D and G.

## Pass procedure
1. Scan the draft for: A to B word lists, trailing "-ing" clauses, "not X but Y / rather than", triplets, "serves as/boasts/features", "associated with", "Despite... challenges", "In conclusion".
2. For each hit, ask what concrete fact it replaced and write that fact. If there is none, delete the sentence.
3. Replace "serves as/boasts/features/represents" with is or has. Break up triplets. State contrasts once and positively.
4. Remove the chat leftovers (D), the formatting signs (C), and the tool markup (D4).
5. Open every source and verify every number and page (E).
6. Read aloud for rhythm. Add specific detail from the writer's own knowledge.
7. Run `no-ai-slop`, then `humanizer`. Re-check meaning, numbers, citations and word count.
