# Decision Register

Every decision the SILO Assembly must reach, with the one Topic that owns it. A Topic is drafted from its rows here (see [TOPIC-STANDARD.md](TOPIC-STANDARD.md)). Add or move a row before changing a Topic, never after.

Status as of 3 December 2026. Topics 2 and 4 reflect the Assembly document in Notion; check them against their branches when those are merged.

| Topic | Decision | Issue | Notes |
|---|---|---|---|
| 1 | D1 What can conform to SILO? | #5 | Five candidate conformance targets |
| 1 | D2 Which architectural elements does SILO specify? | #5 | Starting position: four elements are context |
| 1 | D3 What must each conformance target do? | #5 | Includes whether a claim may cover only some domains |
| 1 | D4 What does SILO explicitly not require? | #5 | Starting position: SILO does not operate or control infrastructure |
| 2 | D1 Who translates source data into the SILO Semantic Layer? | #3 | Translation includes unit conversion |
| 2 | D2 What may the SILO APIs serve? | #3 | Includes raw data |
| 2 | D3 How do Signals move? | #3 | To revisit after Topic 1 Discover responses |
| 3 | D1 Must each source declare the unit it reports? | #19 | Canonical unit is a ground rule |
| 3 | D2 What must SILO make available for each domain, at minimum? | #19 | Each with its canonical unit |
| 3 | D3 Which KPIs must the minimum support? | #19 | Starting position: PUE, WUE and CUE |
| 3 | D4 What minimum sampling resolution applies? | #19 | |
| 3 | D5 What does SILO require about accuracy? | #19 | |
| 4 | D1 Which checks are mandatory, and where does each run? | #15 | |
| 4 | D2 What lineage must each normalized value carry? | #18 | Includes Signals |
| 4 | D3 How does lineage travel with the data? | #18 | |
| 5 | D1 How is each conflict between Topic outcomes resolved? | TBC | Draft Topic |
| 5 | D2 Must a claim covering only some domains support KPIs that draw on domains it does not cover? | TBC | Draft Topic |
| 5 | D3 What happens to each group of deferred items? | TBC | Draft Topic |

## Questions deliberately owned elsewhere

These are easy to place in the wrong Topic. Check them before drafting.

| Question | Owner | Not |
|---|---|---|
| Who converts units | Topic 2, D1 | Topic 3 |
| Whether raw data counts toward conformance | Topic 5 | Topic 2 |
| Whether SILO operates or controls infrastructure | Topic 1, D4 | Topic 2 |
| Whether a unit check is mandatory | Topic 4, D1 | Topic 3 |
| Which conformance target supplies a measurement | Topic 5 | Topic 3 |
