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

## Topic 1: Conformance Boundary (Discover, Round 1)

This round received 13 responses from the 26 invited participants.

## Summary

The strongest agreement in the round was that a conformance claim must state exactly what it covers. Eleven of 13 responses said so. This came up in who can claim and in what a claim must contain.

Protocol Adapters, the weightiest choice, did not divide the group. Nine responses wanted SILO to define what an adapter delivers. None wanted any protocol made mandatory. Five responses kept the WDPC Data Bus outside SILO, and none moved it in.

Points on units and sampling go to Topic 3, and points on data origin and quality go to Topic 4. Shared test suites sit outside this Assembly.

No question split the responses with two or more on each side. The main open question is which products can claim conformance on their own, and on what condition.

## What the Group Agrees On

### Every conformance claim should state exactly what it covers.

Eleven of 13 responses said a claim must name its scope. A claim about one part should not pass for the whole. Eight of these said a site may claim some domains, such as power and cooling, and not others. No response disagreed. One response would tie site claims to the domains the operator fully controls, power and cooling, and not to outside data.

### SILO should define the Protocol Adapter interface without making any protocol mandatory.

Nine of 13 responses wanted SILO to define what an adapter must deliver. Eight of them kept vendors free to choose the native protocol. The ninth did not address protocols. No response disagreed, and three gave no clear position. Vendors keeping their native protocols is already fixed. What stays open is what the interface contains:

- units (6)
- time of measurement (5)
- the equipment measured (3)
- the meaning of each measurement (3)
- required metadata (3)
- relationships to other infrastructure (2)

Nine other items were each named by one response.

### A claim means something only if someone else can check it against real data.

Nine of 13 responses said conformance must be shown through actual data exchange or an independent check. No response disagreed. Two responses added that a missing reading should be flagged as incomplete, never reported as zero. Responses differed on what a checker confirms in each reading:

- its unit (8)
- its time stamp (7)
- the source or asset it came from (7)
- how missing data is marked (5)
- its link to the infrastructure it serves (4)

### Conformance does not mean operating infrastructure or reaching an efficiency result.

Seven of 13 responses kept control of infrastructure outside SILO, matching the starting position. Five said conformance promises no efficiency or sustainability result. No response disagreed. Nor should conformance require:

- every domain (5)
- replacing existing equipment (3)
- a specific protocol or technology (3)
- guaranteed measurement accuracy (3)
- detailed data from customer-owned servers (2)
- one sampling rate for all equipment (2)
- reporting functions such as ESG reporting (2)

Eighteen other items were each named by one response.

## Where Views Differ

No question divided the responses with at least two on each side. The closest was equipment that relies on an adapter. Three responses said equipment may claim only for what it does itself. One would let it conform through an adapter.

## Open Questions

### Can a consuming application claim conformance?

Only five responses addressed this. Four would allow it, judged on whether the application interprets SILO data correctly. One doubted that reading SILO data alone should qualify.

### Does SILO set obligations on Mapping and Translation and the SILO APIs?

Only two responses placed these elements directly. One would put API expectations inside SILO but leave how translation is done to implementers. Another would bring the mapping of equipment to SILO terms into SILO. Whether SILO governs the translation itself, or only its output, is open.

## A Different Angle

Five responses wanted SILO to define a common semantic or data model. One response asked instead whether SILO should connect the models already in use. It would keep each asset's identity and the direction of its links, such as which panel supplies which cooling unit.

If that response is right, correct units and timestamps are not enough. A reading can be well formed yet point to equipment that has since moved. SILO would then define how identities and directed links resolve across models. This moves the question from "what should the single common model contain?" to "how does SILO keep meaning and links intact across existing models?"

*This covers the strongest signals only. The full record sits with the facilitator. Nothing here is decided, and the specifics get tested in the next phase.*
