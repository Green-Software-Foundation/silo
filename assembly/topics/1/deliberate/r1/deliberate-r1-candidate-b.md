# Candidate B: Minimum Core, Open Vocabularies

Five target types claim scoped conformance, sites may exclude tenant equipment; SILO defines adapter interfaces, optional reference adapters, APIs and a minimum common model ontologies extend.

## How It Works

SILO conformance applies to a small common core of meaning that every claim carries. The protocol, richer domain vocabulary and what a tenant chooses to share stay with whoever owns them. Take a building automation gateway that speaks BACnet. To claim conformance, its vendor maps the gateway's points to the minimum common model, using a SILO reference adapter or its own. Each reading leaves with its meaning, unit, time and source asset, and a gap is marked missing rather than zero. The vendor may go on describing the cooling plant in an established building ontology through a declared mapping. The gateway keeps speaking BACnet and needs no tenant server data. How the facility runs its plant on data it receives from the IT side is not part of the claim. The claim names the cooling data it covers and nothing beyond it.

## The Conformance Boundary

| Decision | Answer |
|---|---|
| **D1: What can conform to SILO?** | Equipment and devices; vendor software and adapters; the interoperability layer an operator runs; a data center facility or site; consuming applications. |
| **D2: Are Protocol Adapters part of SILO?** | Middle position: SILO defines the adapter interface and required output; no protocol is mandatory; SILO publishes optional reference adapters. |
| **D2: Which other elements does SILO specify?** | Mapping and Translation: SILO, for the mapped output, not the method. SILO Semantic Layer: SILO, a minimum common model; established ontologies may describe further detail through declared mappings. SILO APIs: SILO. |
| **D3: What must each conformance target do?** | Each claim declares covered domains and assets and shows exchange with an independent system. Equipment: exposes own readings with meaning, unit, time, source asset; gaps marked missing. Adapters: emit that output. Interoperability layer: serves it via SILO APIs with asset relationships, including containment; some domains or all. Site: same, declared domains only; tenant equipment optional. Consuming applications: interpret it, treating gaps as incomplete. |
| **D4: What does SILO explicitly not require?** | Changing native protocols; any specific protocol or transport; replacing equipment; covering every domain; operating or controlling infrastructure; guaranteed accuracy; any efficiency or sustainability result; tenants' internal server data; new metering. |

## Trade-offs

**Gains:** Operators and platforms that already describe their sites in established building or equipment ontologies keep them and map only the minimum core. Smaller vendors and operators can start from reference adapters instead of building each one, and colocation operators can claim a site without their tenants' server data.

**Gives up:** Specification authors take on maintaining reference adapters and keeping declared mappings consistent with the core, and consuming applications may meet domain detail beyond the core in more than one vocabulary. Topic 3 builds its metric set inside a minimum core rather than one complete model, and a site claim that leaves out tenant equipment says less about compute.

## Where This Came From

The Discover synthesis converged on claims that declare their scope, an adapter interface with no mandatory protocol, and conformance shown through exchange with an independent system. It also recorded a call to permit several ontologies rather than one framework, interest in reusable reference adapters, concern that colocation claims not depend on tenants' server data, and concern that gaps be read as incomplete rather than zero. This candidate responds by keeping a required minimum model that established ontologies may extend, publishing reference adapters without requiring them, letting a site leave tenant equipment out, and requiring consuming applications to treat gaps as incomplete. No single response paired optional reference adapters with a minimum model that other ontologies extend.
