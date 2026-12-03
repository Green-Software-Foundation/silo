# Candidate [Letter]: [Short plain-language title, 3 to 6 words]

[The position in one sentence of 25 words or fewer, saying what sources declare about units, how large the minimum is, and what SILO requires about sampling and accuracy. Name the answers on which this candidate differs from at least one of the other two. Never present an answer all three candidates share as a difference. It states the position, not the reasons for it. An equipment maker or operator should be able to read it once and repeat back what SILO would expect their data to carry and how often.]

## How It Works

[100 to 150 words in plain language, in the voice of the final Report ("Each source declares...", not "This candidate proposes..."). First state the principle behind this position: what it treats as most important in setting a floor that gets adopted, for example the cost of new instruments against what PUE, WUE and CUE need. Then show that principle at work on one example: a single power reading at an enterprise or colocation site, saying what unit is declared and when, how often a new value is made available, what SILO requires about its accuracy, and which KPI it feeds. Do not restate the tables row by row; they carry the answers. Name a device-class schema or protocol only as an example. Do not say who converts units or where translation happens (Topic 2), whether a unit check is mandatory (Topic 4), whether a claim may cover only some domains (Topic 1), or which conformance target supplies a measurement (Topic 5). No KPI calculation methods.]

## Units, KPIs and Accuracy

[The five decisions are split across two tables: D1, D3 and D5 here, and D2 and D4 in The Minimum by Domain below. Identical rows, in the same order, in all three candidates, so reviewers can compare answers row by row. Never drop a row. Each answer is the agreed text for that decision and must agree with How It Works and with The Minimum by Domain. No row's answer may contradict another row's. Where the Discover responses agree on an answer, every candidate gives it in the same words. Candidates differ only on rows where the responses disagree, and every disagreement the Discover synthesis records has each side taken by at least one candidate. A starting position stands in every candidate unless at least one response challenges it. Name every party, element and domain exactly as in the shared vocabulary.]

| Decision | Answer |
|---|---|
| **D1: Must each source declare the unit it reports?** | [Yes, for every measurement it reports; only where the unit differs from the canonical unit; or no, with the unit recorded once when the source is mapped. Say whether the declaration comes once or with each value only where Discover responses addressed it. Never say who converts units or whether a unit check is mandatory. Up to 25 words.] |
| **D3: Which KPIs must the minimum support?** | [Write "PUE, WUE and CUE" unless this candidate challenges the starting position; name any KPI added or dropped. For each KPI, the domains it draws on and any input from outside SILO's internal layer, such as grid carbon intensity for CUE. Every measurement a KPI draws on from inside SILO's internal layer must appear in The Minimum by Domain. Where responses say a typical enterprise or colocation site cannot provide such a measurement, either drop the KPI or keep it and include the measurement, and say which in Gives up. No calculation methods. Up to 50 words.] |
| **D5: What does SILO require about accuracy?** | [Sources state the accuracy of each measurement; measurements meet a minimum accuracy; or accuracy is left to the source. If a minimum applies, give the values per measurement or group of measurements as named in The Minimum by Domain. Where few Discover responses gave values, state them only as precisely as those responses support. Up to 40 words.] |

## The Minimum by Domain

[Identical rows, in the same order, in all three candidates. Never drop a row; write "None" where this candidate sets an empty minimum for a domain. The same agreement-and-difference rules apply as for the table above. Each measurement appears in one domain only, and in the same domain in every candidate, as assigned in the Discover synthesis.

D2 column: the measurements SILO must make available for that domain, each followed by its canonical engineering unit in brackets, for example "IT power (kW)". Where the WDPC protobuf data model already defines the measurement or unit, use it. Include only measurements the Discover responses show a typical enterprise or colocation site can provide with the instruments it already has, except a measurement this candidate keeps because a KPI in D3 needs it; where responses disagree on either, the disagreement is a difference between candidates. Floor only, no optional or extended measurements. Do not say which conformance target supplies them. Up to 35 words per cell.

D4 column: the minimum sampling resolution for those measurements, meaning how often a new value is made available, as a value such as "every 1 minute", for the domain as a whole or per named measurement. Where a value differs from the WDPC temporal resolution for the same data, it must be stated as a SILO minimum, not a change to WDPC. Where few Discover responses gave values, state them only as precisely as those responses support. Up to 30 words per cell.]

| Domain | D2: Minimum measurements (canonical unit) | D4: Minimum sampling resolution |
|---|---|---|
| **Compute** | [ ] | [ ] |
| **Power** | [ ] | [ ] |
| **Cooling** | [ ] | [ ] |
| **Facility** | [ ] | [ ] |
| **Network** | [ ] | [ ] |
| **Storage** | [ ] | [ ] |

## Trade-offs

**Gains:** [One or two sentences on who this position works best for among equipment makers, operators, systems integrators, consuming applications and those reporting PUE, WUE or CUE, and what it makes possible or easier for them that the other two candidates do not. Draw only on the answers where this candidate differs; never claim a benefit all three share. Ground it in what participants said in Discover.]

**Gives up:** [One or two sentences on who bears the cost of this position and what it rules out, delays or makes harder compared with the other two candidates, for example new instruments an enterprise or colocation site would need, or figures a consumer could no longer rely on. Draw only on the answers where this candidate differs; never attribute to it a cost all three share. Include any effect on work owned by other Topics, for example whether units recorded only at mapping leave lineage to carry the original unit (Topic 4), or what a claim covering only some domains would have to provide (Topic 5). Write it as a supporter of this candidate would describe its cost fairly, not as a weakness designed to make it lose. If this is hard to write, the candidate is not yet distinct enough from the other two.]

## Where This Came From

[Two sentences, with no attribution, linking this candidate to the Topic 3 Discover synthesis. The first sentence names the theme or themes from the responses that this candidate builds on, described as the group expressed them, for example "Many participants..." or "A smaller group...". The second names a concern or disagreement raised in Discover that this candidate responds to, and how it responds. If this candidate pairs answers that no Discover response held together, add a third sentence saying so. Use only themes that appear in the Discover synthesis. Describe the evidence, don't argue that the candidate follows from it.]
