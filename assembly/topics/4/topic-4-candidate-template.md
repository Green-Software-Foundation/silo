# Candidate [Letter]: [Short plain-language title, 3 to 6 words]

[The position in one sentence of 35 words or fewer, saying how much SILO checks, what a consumer sees when a value fails, and what lineage records and how it reaches the consumer. Name the answers on which this candidate differs from at least one of the other two, the two largest first; where there are more than two, name only those two. Never present an answer all three candidates share as a difference. It states the position, not the reasons for it. An operator, vendor or auditor should be able to read it once and repeat back what SILO would check and what they could trace for any value.]

## How It Works

[100 to 150 words in plain language, in the voice of the final Report ("Every value is checked...", not "This candidate proposes..."). First state the principle behind this position: what it treats as most important in making SILO data trustworthy, for example catching faults early against keeping data flowing, or a full record against the cost of sending it. Then show that principle at work on one example: a single power reading at an enterprise or colocation site that arrives wrong, such as a meter reporting ten times its real value after a change at the site, followed until a consumer uses it toward a PUE figure. Say which checks it meets and when, what the consumer sees, and what an auditor could trace back. Do not restate the tables row by row; they carry the answers. Name a protocol or existing standard only as an example. Do not say which element or conformance target runs a check (Topics 1 and 5), who translates (Topic 2, D1), whether raw data is served or how it is marked (Topic 2), how Signals move (Topic 2), or which measurements or units apply (Topic 3). Do not describe how a KPI is calculated or a missing value filled, audit procedures, specific limits, data storage or retention, data fields, storage formats or transport.]

## Limits, Failed Values and Lineage Delivery

[The six decisions are split across three tables: D3, D4 and D6 here, D1 and D2 in The Checks, and D5 in The Lineage Record. Identical rows, in the same order, in all three candidates, so reviewers can compare answers row by row. Never drop a row. Each answer is the agreed text for that decision and must agree with How It Works and with the other two tables. No row's answer may contradict another row's. Where the Discover responses agree on an answer, every candidate gives it in the same words. Candidates differ only on rows where the responses disagree, and every disagreement the Discover synthesis records has each side taken by at least one candidate. Name every party, element and check exactly as in the shared vocabulary and this Topic's terms.]

| Decision | Answer |
|---|---|
| **D3: May an operator change operating-range limits for a site?** | [No, the design limits apply; narrow only, never loosen; or narrow or widen. Never name a specific limit. Up to 25 words.] |
| **D4: What happens to a value that fails a mandatory check?** | [Not served as normalized data, with consumers seeing that a value was withheld, never a zero; or served, marked as failed, with the check it failed. Never say whether the original reading is reachable as raw data (Topic 2, D2) or which conformance target withholds or marks it (Topic 5). Up to 25 words.] |
| **D6: How does lineage reach the consumer?** | [All lineage attached to every value; required items attached and optional items in the same response only if the consumer requests them; or all lineage in the same response only if requested. SILO stores nothing, so never describe storage, retention or transport (out of scope). Up to 30 words.] |

## The Checks

[One row per check, identical rows in the same order in all three candidates, placed by the category rule in the Topic 4 definition. Add a row, in every candidate, for any other check the Discover synthesis records. The same agreement-and-difference rules apply as for the table above.

D1 column: "Mandatory" or "Advisory". Where a check is mandatory only for some values, such as values used in a KPI, say which, in up to 12 words. Never name a range limit.

D2 column: "Before translation", "After translation" or "Both". The unit check is always "After translation". Schema conformance for a source that declares no structure runs after translation whatever the answer; this exception does not count toward the word limit. Where responses gave a reason that changes the answer for some data, add it in up to 12 words. Never name an element or conformance target (Topics 1 and 5).]

| Check | D1: Mandatory or advisory | D2: When it runs |
|---|---|---|
| **Schema conformance** | [ ] | [ ] |
| **Physical range** | [ ] | [ ] |
| **Operating range** | [ ] | [ ] |
| **Internal consistency** | [ ] | [ ] |
| **Unit check** | [ ] | After translation |

## The Lineage Record

[One row per item, identical rows in the same order in all three candidates, placed by the lineage rule in the Topic 4 definition. Add a row, in every candidate, for any other item the Discover synthesis records. The same agreement-and-difference rules apply as for the tables above. Where few Discover responses speak to an item, state it only as precisely as they support.

D5 column: "Required" or "Optional". Where an item is required only for some values, such as values used in a KPI, or only for normalized values, say which, in up to 15 words. Items about translation apply only to normalized values and need not say so. What a failed value carries is D4, not this table. Never describe a data field or format, and never say which conformance target records an item (Topic 5).]

| Item | D5: Required or optional |
|---|---|
| **Originating device** | [ ] |
| **Original reading and its unit** | [ ] |
| **Measured, estimated or calculated** | [ ] |
| **Translation applied** | [ ] |
| **Party that applied the translation** | [ ] |
| **Time of the reading** | [ ] |
| **Time of translation** | [ ] |
| **Checks the value passed** | [ ] |
| **For a Signal: issuing system and time issued** | [ ] |

## Trade-offs

**Gains:** [One or two sentences on who this position works best for among equipment makers, operators, systems integrators, consuming applications and those reporting PUE, WUE or CUE, and what it makes possible or easier for them that the other two candidates do not. Draw only on the answers where this candidate differs; never claim a benefit all three share. Ground it in what participants said in Discover.]

**Gives up:** [One or two sentences on who bears the cost of this position and what it rules out, delays or makes harder compared with the other two candidates, for example data a control system no longer receives, or lineage an enterprise or colocation site must send with every value. Draw only on the answers where this candidate differs; never attribute to it a cost all three share. Include any effect on work owned by other Topics, for example that a check before translation places work before translation without naming who does it (Topic 5), or whether withheld values stay reachable as raw data (Topic 2, D2). Write it as a supporter of this candidate would describe its cost fairly, not as a weakness designed to make it lose. If this is hard to write, the candidate is not yet distinct enough from the other two.]

## Where This Came From

[Two sentences, with no attribution, linking this candidate to the Topic 4 Discover synthesis. The first sentence names the theme or themes from the responses that this candidate builds on, described as the group expressed them, for example "Many participants..." or "A smaller group...". The second names a concern or disagreement raised in Discover that this candidate responds to, and how it responds. If this candidate pairs answers that no Discover response held together, add a third sentence saying so. Use only themes that appear in the Discover synthesis. Describe the evidence, don't argue that the candidate follows from it.]
