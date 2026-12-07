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

## Topic 2: How Data Flows and What the APIs Serve (Discover, Round 1)

This round received 12 responses from the 26 invited participants.

## Summary

The strongest agreement in this round was on what consuming systems receive. Ten of 12 responses want normalized data by default, with raw data still reachable. No response asked for normalized data only. This came up under what the SILO APIs may serve.

Points about Signals not granting control will be carried to Topic 1. Transport and security mechanisms are outside this Assembly and are set aside.

The question that divides the group is whether vendors should translate their data or only describe it. Seven responses want vendors to translate what they can. Two want vendors to describe their data and operators to convert it.

## What the Group Agrees On

### Translation should not rest with one party alone.

All 12 responses share the work in some way. None gave the whole job to one party in every case. Three said operators must take part because they know the site, such as which room a unit serves. No response disagreed.

### Consumers should get normalized data by default, with raw data reachable.

Ten responses want this. Reasons given include diagnosing faulty sensors and telling a measurement fault from a translation fault. One more response wants normalized data by default and says nothing about raw data. No response disagreed. Nine responses listed what should mark a value as raw or translated:

- source identifier (9)
- unit (7)
- timestamp (6)
- translation rule, mapping version or conversion applied (5)
- link back to the source record (3)
- missing values shown as missing, not zero (3)
- kind of value, such as measured, estimated or calculated (2)

Six other items were each named by one response.

### The WDPC Data Bus should deliver Signals, and SILO should not.

Seven responses want the bus to deliver Signals. In their view, SILO gives Signals a common meaning or shows them. They differ on which of those two SILO should do. Two more responses want SILO to make Signals available, without saying how Signals travel. No response chose Metrics only, and none clearly disagreed. One response wants SILO to support exchange of Signals and leaves transport open. One of the seven calls SILO a carrier of Signals while leaving delivery to the bus.

### A Signal should say what it concerns and how long it is valid.

Nine responses listed what a Signal should carry. Seven described harm from a Signal arriving late or at the wrong place. No item was named by all nine:

- the period it is valid for, or its expiry (8)
- source (7)
- equipment, area or asset it concerns (6)
- intended recipient (5)
- type, such as forecast, instruction or policy (5)
- time it was issued (4)
- receivers reject expired Signals (2)

Six other items were each named by one response.

## Where Views Differ

### Should vendors translate their data, or only describe it?

Seven of 12 responses, a majority, want vendors to translate what they can. Operators or integrators would cover the rest. Two of these said only vendors know what their registers and scaling mean. One added a cost point. Vendor translation is paid once per product. Operator translation is paid again by every operator. Two responses want vendors to document their data while the operator converts it. One reason given is that the operator knows which meters overlap. Three responses fit neither side. One has vendors explain the mapping where practical. Another lets owners choose among all paths. A third gives the work to whoever most needs the data understood.

## Open Questions

### Should raw data use a separate route, or the same route with marks?

Only three responses said how raw data should be reached. One wants a separate, labelled route only. Another wants a separately labelled original record linked to each reading. A third accepts either labels or separate interfaces. The rest asked for clear marks without choosing a route.

### Where does a third party that translates data fit?

The choices offered name only vendors or the operator's interoperability layer. Five responses also named another party doing translation. One example is an integrator working where vendor support is missing. No response placed such a party on the vendor side or the operator side.

## A Different Angle

Most responses asked who knows the data best. One response asked who most needs the data to be understood. A vendor with many competitors has a reason to publish translated data. A vendor with no competitor does not.

If that is right, a vendor-first rule still leaves equipment from a sole supplier to be translated on the SILO side. This moves the question from "who knows the data best?" to "who has a reason to do the work?"

*This covers the strongest signals only. The full record sits with the facilitator. Nothing here is decided, and the specifics get tested in the next phase.*
