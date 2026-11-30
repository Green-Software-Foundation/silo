# Candidate C: Suppliers Claim, Consumers Stay Context

SILO stops at the data it serves: consuming applications cannot claim; equipment, adapters, operator layers and sites can, within one common model and adapter interface.

## How It Works

SILO conformance is a promise made by whoever supplies SILO data, about what that data means as it leaves them. Applications that use the data stay context: SILO sets them no obligations and they make no claims, so every claim is checked where data is handed over. Take a rack power distribution unit that speaks SNMP. Its vendor supplies an adapter that maps the unit's readings to the SILO semantic model. Each reading leaves with its meaning, unit, time and the asset it describes, and an absent reading is flagged as missing, never sent as zero. The vendor shows this working with a system someone else built, such as an operator's capacity planning tool, and that tool claims nothing. The unit keeps speaking SNMP and covers only power. Its vendor answers for none of what a consuming application later does with the readings.

## The Conformance Boundary

| Decision | Answer |
|---|---|
| **D1: What can conform to SILO?** | Equipment and devices; vendor software and adapters; the interoperability layer an operator runs; a data center facility or site. Not consuming applications. |
| **D2: Are Protocol Adapters part of SILO?** | Middle position: SILO defines the adapter interface and its required output; no protocol is mandatory. |
| **D2: Which other elements does SILO specify?** | Mapping and Translation: SILO, for the mapped output, not the method. SILO Semantic Layer: SILO, one common model that existing ontologies map into. SILO APIs: SILO. |
| **D3: What must each conformance target do?** | Each claim declares covered domains and assets and shows exchange with an independent system. Equipment: exposes its own readings with meaning, unit, time and source asset; gaps marked missing. Adapters: emit that output. Interoperability layer: serves it through SILO APIs with asset relationships, for some domains or all. Site: the same, declared domains only. |
| **D4: What does SILO explicitly not require?** | Changing native protocols; any specific protocol or transport; replacing equipment; covering every domain; operating or controlling infrastructure; guaranteed accuracy; any efficiency or sustainability result; any claim by consuming applications. |

## Trade-offs

**Gains:** Every SILO claim a buyer meets speaks to data someone supplies, so vendors, adapter suppliers and operators know exactly what a claim covers. Application developers build on SILO data without a conformance requirement of their own, and consuming applications keep the context role the starting position gives them.

**Gives up:** Analytics and reporting platforms cannot advertise that they interpret SILO data correctly, so their buyers get no SILO assurance about the figures shown, including whether a gap is read as incomplete. Topic 4 can place no data-handling duties on consuming applications.

## Where This Came From

The Discover responses broadly wanted claims to state their scope, adapters defined by interface rather than by protocol, and proof through working exchange with a system built by someone else. The synthesis also recorded skepticism that reading SILO data should be enough to earn a claim, and a view that connecting to a conformant layer confers nothing by itself. This candidate responds by leaving consuming applications as context and placing every obligation on those who supply the data.
