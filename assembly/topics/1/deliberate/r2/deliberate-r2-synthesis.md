# Sustainability Interoperability Layer for Optimization (SILO) Assembly

> **About this document**
>
> This is the anonymised synthesis of one Deliberate round of the SILO Assembly.
> **Nothing in this document is decided, agreed, or endorsed by the Assembly**, and it is not a consensus position of the Green Software Foundation or its members.
>
> This synthesis selects the strongest signals rather than reporting everything; the complete record is held by the facilitator and available if required.
> Individual responses are never published, and no synthesis identifies who said what.
> Counts describe how many responses supported a point.

## Topic 1: Conformance Boundary (Deliberate, Round 2)

Deliberate round 2 on **Conformance Boundary** (Topic 1) is closed. Thank you to everyone who read, rated and commented on the candidates.

Nothing is being asked of you in this email. It is here so you can see where the group has landed.

---

## Where the Group Stands

Candidate D drew broad, well-reasoned support (8.78 average, minimax 8), an improvement on every Round 1 candidate, and one participant explicitly confirmed their earlier concerns were resolved. Participants consistently valued the minimum common model extended by established ontologies, optional reference adapters, the optional interpretation-only application claim, tenant exclusion, and persistent asset identity. Remaining feedback asks for refinements: containment whenever readings nest, readings that say whether they are measured, estimated or forecast, mappings supplied by vendors and declaring how closely they match, exclusions that survive aggregation, flagging of undeclared streams, and a growth path for the core. The proposed Candidate E incorporates each of these at the requirement level this Topic permits. It defers named relationship types, detailed metadata and validation tooling to later Topics or out-of-scope work. With no objections and one medium-risk participant whose detailed requests are partly deferred, the risk of an OBJECT vote is low.

## How the Group Reacted

### Candidate D: Minimum Core, Assurance at Both Ends

Five targets claim scoped conformance, applications optionally for interpretation, sites optionally excluding tenants; SILO defines adapter interfaces, APIs and a minimum, extensible common model.

**Overall rating:** 8.8/10
**Strong support:** 100% (9 of 9) rated it 7 or higher

**What worked**

- A minimum common model that established ontologies extend, which lowers the burden on existing equipment and makes brownfield adoption realistic
- Optional, non-normative reference adapters that keep adapter maintenance out of the core specification
- An optional application claim limited to interpretation (keep units, treat gaps as incomplete, avoid parent-child double counting) without governing algorithms

**What people wanted changed**

- Containment is only required of the layer and site, and partial domains could omit the link between a parent reading and its nested subtotal
- Readings do not say whether a value was measured, sampled, estimated or substituted, and forecasts are not explicitly marked as forecasts
- The minimum core's floor and its growth process are undefined, including which directed relationship types must be served

## Common Ground

- A minimum common model that established ontologies extend through declared, machine-checkable mappings, rather than one comprehensive model
- The middle position on Protocol Adapters: SILO defines the interface and required output, no protocol is mandatory, and reference adapters are optional and non-normative
- An optional application claim limited to interpretation (keep units, treat gaps as incomplete, no parent-child double counting) that does not govern algorithms
- Persistent asset identity with containment and directed relationships
- Scoped claims that machine-readably declare domains, assets and exclusions, including tenant exclusion for colocation sites
- No change to native protocols, no operation or control of infrastructure, and source-measurement accuracy outside SILO

## What the Group Moved Away From

- Mandating any specific protocol
- Requiring a single comprehensive data model that replaces existing ontologies
- Governing consuming applications' internal algorithms
- Making colocation claims depend on tenants' server data

## Where Views Still Differ

No participant registered an objection. The most detailed requests (named relationship types, full value-kind and aggregation metadata, a validation framework, public presentation rules) can only be partly met in this Topic because later Topics or out-of-scope work own them. These are resolvable through the deferrals stated in remainingRisks. The participant pressing them still rated the previous text 9.
