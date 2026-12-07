# Candidate D: Minimum Core, Assurance at Both Ends

Five targets claim scoped conformance, applications optionally for interpretation, sites optionally excluding tenants; SILO defines adapter interfaces, APIs and a minimum, extensible common model.

## How It Works

SILO conformance applies to a small common core of meaning that survives every handover, from the source to the application that reads it. Protocols, richer domain vocabularies and what tenants share stay with whoever owns them. Take a cooling controller that speaks Modbus. Its vendor, or a third-party gateway, maps the controller's registers to the minimum common model, using a SILO reference adapter or its own. Each reading leaves with its meaning, unit, time and a persistent asset identity that outlasts renaming or relocation, and a gap is marked missing, never zero. The claim names the controller and adapter tested together and the cooling data covered. The vendor may keep describing the plant in an established building ontology through a declared mapping. A forecast of rising IT load reaching the controller carries the same core; acting on it stays with the plant's operators. The controller keeps speaking Modbus.

## The Conformance Boundary

| Decision | Answer |
|---|---|
| **D1: What can conform to SILO?** | Equipment and devices; vendor software and adapters; the interoperability layer an operator runs; a data center facility or site; consuming applications, optionally. |
| **D2: Are Protocol Adapters part of SILO?** | Middle position: SILO defines the adapter interface and required output; no protocol is mandatory; SILO publishes optional, non-normative reference adapters. |
| **D2: Which other elements does SILO specify?** | Mapping and Translation: SILO, for the mapped output, not the method. SILO Semantic Layer: SILO, a minimum common model; established ontologies extend it through machine-checkable declared mappings. SILO APIs: SILO. |
| **D3: What must each conformance target do?** | Every claim machine-readably declares domains, assets and exclusions, proven with an independent system. Equipment: readings with meaning, unit, time, persistent asset identity; gaps marked missing; adapter named. Adapters: same. Interoperability layer: serves them through SILO APIs with containment and directed relationships; partial domains allowed. Site: same; tenant exclusions stated. Consuming applications, optional: keep units, gaps incomplete, no parent-child double counting. |
| **D4: What does SILO explicitly not require?** | Changing native protocols; any protocol, transport or serialization; replacing equipment; tenants' server data; new metering; complete digital twin; operating or controlling infrastructure; rules on applications' algorithms; source-measurement accuracy; sustainability results. |

## Trade-offs

**Gains:** Operators keep established ontologies and map only a minimum core, colocation sites claim without tenants' server data, and owners of installed equipment can claim through a named third-party gateway. Analytics and reporting platforms can show buyers they read gaps and subtotals correctly, while applications that choose not to claim carry no obligation at all.

**Gives up:** Specification authors maintain non-normative reference adapters, machine-checkable mappings and relationship rules, and application vendors who claim must meet interpretation checks that a supplier-only boundary would spare them. Topic 3 builds its metric set inside a minimum core rather than one complete model, a device claim made through a gateway speaks only for that pairing, and a site claim that excludes tenants says less about compute.

## Where This Came From

The Discover synthesis converged on claims that declare their scope, an adapter interface with no mandatory protocol, and conformance shown through exchange with an independent system. It also recorded a call to permit several ontologies rather than one framework, concern that colocation claims not depend on tenants' server data, and doubt about whether a device behind a gateway or an application that only reads data should claim, and this candidate responds with a minimum model that established ontologies extend, optional tenant exclusion, device claims that name their adapter, and an optional application claim limited to interpretation. No single response paired optional reference adapters with a minimum model that other ontologies extend.
