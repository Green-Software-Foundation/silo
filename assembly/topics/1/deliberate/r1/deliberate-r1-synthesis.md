# Sustainability Interoperability Layer for Optimization (SILO) Assembly

> **About this document**
>
> This is the anonymised synthesis of one Discover round of the SILO Assembly. 
> Discover explores the problem space. **Nothing in this document is decided,
> agreed, or endorsed by the Assembly**, and it is not a consensus position of the Green
> Software Foundation or its members.
>
> This synthesis selects the strongest signals rather than reporting everything;
> the complete record is held by the facilitator and available if required.
> Individual responses are never published, and no synthesis identifies who said what.
> Counts describe how many responses supported a point.

## Topic 1: Conformance Boundary (Deliberate, Round 1)

Deliberate round 1 on **Conformance Boundary** (Topic 1) is closed. Thank you to everyone who read, rated and commented on the candidates.

Nothing is being asked of you in this email. It is here so you can see where the group has landed.

---

## Where the Group Stands

Participants converged clearly on Candidate B's minimum core, declared mappings, optional reference adapters and tenant exclusion, and gave it a floor of 8. The two features that sank the other candidates, A's single complete model and C's exclusion of consuming applications, were rejected widely and consistently. The detailed feedback asked for concrete additions: containment that separates subtotals from totals, directed relationships, persistent identity, machine-checkable mappings and scope declarations, plainly stated tenant exclusions, device claims through named third-party adapters, and an optional application claim with concrete interpretation rules. A minority wanted SILO kept out of application logic, which the optional claim and the exclusion of rules on algorithms accommodate. The proposed Candidate D integrates these additions within the template's limits and defers metrics, data flow and validation detail to later Topics. The only medium residual risk is a participant seeking explicit staleness detection and semantic portability mechanisms, which this Topic cannot specify.

## How the Group Reacted

### Candidate A: Scoped Claims, One Common Model

Equipment, adapters, operator layers, sites and consuming applications claim scoped conformance, equipment only for data it exposes; SILO defines adapter interfaces, one semantic model, APIs.

**Overall rating:** 8.6/10
**Strong support:** 100% (13 of 13) rated it 7 or higher

**What worked**

- Scoped claims that declare covered domains and assets
- Proof through exchange with an independently built system
- Gaps marked missing rather than zero

**What people wanted changed**

- Do not force established ontologies into one complete model
- Define what correct interpretation means for consuming applications
- Allow devices reached through third-party gateways or validated adapters to claim

### Candidate B: Minimum Core, Open Vocabularies

Five target types claim scoped conformance, sites may exclude tenant equipment; SILO defines adapter interfaces, optional reference adapters, APIs and a minimum common model ontologies extend.

**Overall rating:** 6.9/10
**Strong support:** 54% (7 of 13) rated it 7 or higher

**What worked**

- A minimum common core that established ontologies extend through declared mappings
- Optional reference adapters that lower the barrier without mandating protocols
- Colocation sites can claim without tenants' server data

**What people wanted changed**

- State that containment must let a checker tell a subtotal from a total
- Go beyond containment to directed relationships and persistent identity over time
- Clarify which elements the minimum core must carry

### Candidate C: Suppliers Claim, Consumers Stay Context

SILO stops at the data it serves: consuming applications cannot claim; equipment, adapters, operator layers and sites can, within one common model and adapter interface.

**Overall rating:** 5.4/10
**Strong support:** 15% (2 of 13) rated it 7 or higher

**What worked**

- Clear supplier accountability for data at the point of handover
- Claims are checkable where data is handed over
- Application developers build on SILO data without a conformance burden

**What people wanted changed**

- Allow consuming applications to claim correct interpretation
- Replace the single common model with a minimum core
- Give buyers assurance that gaps are read as incomplete

## Common Ground

- Every claim declares its scope (domains and assets covered)
- Conformance is shown through exchange with an independently built system
- Middle position on Protocol Adapters: SILO defines the interface and required output, no protocol is mandatory
- Vendors keep their native protocols and equipment is not replaced
- Each reading carries meaning, unit, time and source asset, and gaps are marked missing, never zero
- SILO does not operate or control infrastructure

## What the Group Moved Away From

- Excluding consuming applications from any possibility of a conformance claim
- Forcing all established ontologies into one complete common model
- Treating missing readings as zero anywhere in the chain
- Making any specific protocol mandatory

## Where Views Still Differ

The main residual risk is a participant focused on rich semantics who wants staleness detection, semantic portability mechanisms and spatial context stated explicitly. The first two are deferred to later Topics or barred by the scope rule against naming mechanisms. A smaller risk is a supplier-side supporter uneasy about any application claim, which is mitigated by making the claim optional and ruling out rules on algorithms. Both look resolvable.

---

## What Happens Next

The next email opens Decide, where you will be asked to endorse, consent to, or object to the leading candidate.

Thanks again for the care you're putting into this.

The GSF team

<small>Thread ID: mwt5oaijgroy1wi</small>
