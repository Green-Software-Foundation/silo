# Sustainability Interoperability Layer for Optimization (SILO) Assembly

> **About this document**
>
> This is the anonymised synthesis of one Deliberate round of the SILO Assembly.
> **Nothing in this document is decided, agreed, or endorsed by the Assembly**, and it is not a consensus position of the Green Software Foundation or its members.
>
> This synthesis selects the strongest signals rather than reporting everything; the complete record is held by the facilitator and available if required.
> Individual responses are never published, and no synthesis identifies who said what.
> Counts describe how many responses supported a point.

## Topic 2 (Deliberate, Round 1)

Deliberate round 1 on **How Data Flows and What the APIs Serve** (Topic 2) is closed. Thank you to everyone who read, rated and commented on the candidates.

Nothing is being asked of you in this email. It is here so you can see where the group has landed.

---

## Where the Group Stands

Participants broadly agree that translation should be shared: vendors translate what they know and operators translate the rest. They also agree that operators need to correct translations where site context changes a reading's meaning, that applications should receive normalized data by default while raw data stays reachable and matchable for diagnosis, and that Signals should travel on the WDPC Data Bus with SILO showing but not delivering them. Operator-only translation was widely rejected for its duplicated cost and cross-site inconsistency. The operator-arbitration candidate scored best, but participants asked that overrides be bounded and visible, with the vendor translation kept readable, and that raw data be requested explicitly. The proposed Candidate D builds on that candidate and adds these safeguards, along with vendor descriptions as the basis for operator translation, reuse of product translations across sites, and inbound Signals. It defers per-value provenance, history, Signal message semantics and access control to the Topics and standards that own them. One participant focused on Signal semantics and provenance remains a medium risk; all others appear low risk.

## How the Group Reacted

### Candidate A: Shared Translation, Separate Raw Route

Vendors translate supported data, operators the rest; SILO serves normalized data, raw on a separate route; Signals ride the WDPC Data Bus, visible in SILO.

**Overall rating:** 8.1/10
**Strong support:** 100% (11 of 11) rated it 7 or higher

**What worked**

- Splitting translation by knowledge, with vendors handling equipment meaning and operators handling site context and legacy gear
- Vendors translate once per product line, which reduces repeated work across sites
- Normalized data by default, with raw data on a separate route, protects applications from confusing the two

**What people wanted changed**

- No way for the operator to correct a vendor translation when site context changes what a reading means
- No guarantee that raw values on the separate route can be matched to the normalized values they produced
- Signals are shown only flowing outward, with no inbound Signals such as grid or carbon signals

### Candidate B: Operator Arbitrates, One Marked Route

Vendors translate where supported, operators the rest and settle overlaps; one route serves raw and normalized, each value marked; Signals ride the WDPC Data Bus.

**Overall rating:** 7.8/10
**Strong support:** 82% (9 of 11) rated it 7 or higher

**What worked**

- The operator settles which translation stands, because site knowledge exposes wrong scaling and readings tied to the wrong equipment
- One route with every value marked makes it easy to set a normalized value beside the source's report
- Shared translation keeps vendor expertise while letting operators fix site-specific errors

**What people wanted changed**

- Operator overrides should not be unrestricted or silent, and the replaced vendor translation should stay inspectable
- Relying on applications to read a mark on every value risks silent errors if an integration misses it
- Overrides could create inconsistency across sites and unclear accountability

### Candidate C: Operators Translate Every Source

Each operator's interoperability layer translates every source; applications get normalized data, raw via a separate route; Signals travel the WDPC Data Bus, shown through SILO.

**Overall rating:** 5.9/10
**Strong support:** 36% (4 of 11) rated it 7 or higher

**What worked**

- One translator per site reconciles overlapping meters in one place
- Translation sits with the party that knows how equipment is installed
- Asking vendors to describe what their data means is valuable whichever candidate goes forward

**What people wanted changed**

- Translating every source at every site duplicates work and raises cost, especially for smaller operators
- The same device can be translated differently at different sites, undermining cross-site orchestration and comparable reporting
- The vendor description has no defined minimum or format, yet each translation depends on it

## Common Ground

- Shared translation: vendor software and adapters translate what they support, and the operator's interoperability layer translates the rest
- The operator can correct a translation where site context changes what a reading means
- Normalized data is what applications receive by default
- Raw data stays reachable for diagnosis and can be matched to the normalized value it produced
- Signals reach infrastructure on the WDPC Data Bus, with SILO showing them but not delivering them

## What the Group Moved Away From

- Making the operator translate every source at every site
- Silent or untraceable operator overrides of vendor translations
- Raw and normalized values that an application could confuse or could not line up

## Where Views Still Differ

The main residual risk is a participant who wants Signal semantics, per-value provenance and visibility controls decided now. Most of these belong to WDPC, Topic 4 or out-of-scope security work, so they can be resolved by clear deferral rather than text changes. No participant raised a factual objection that the proposed text leaves standing within this Topic's scope.
