## Topic 3: Units, Minimum Measurements and Resolution

#### At a glance

- **Closes:** GitHub issue #19
- **Runs:** in parallel with Topics 1, 2 and 4. No decision depends on another Topic's answer.

#### Purpose

Facility and IT systems often report the same quantity in different units. Unit errors are silent: a value passes validation, looks plausible, and is wrong by a factor. Separately, cross-domain data models tend to grow into large vocabularies nobody implements. A small, mandatory minimum for each domain is what gets adopted. That minimum also has to support the efficiency figures SILO is expected to automate: PUE, WUE and CUE.

#### What this Topic must decide

**D1 Must each source declare the unit it reports?** (Choice)

- **A.** Yes. Every source declares the unit of every measurement it reports.
- **B.** Only where the unit differs from the canonical unit.
- **C.** No. The unit each source reports is recorded once, when the source is mapped, not with each value.

Every measurement has a canonical unit in the SILO Semantic Layer (see Ground rules). This decision covers only what sources declare.

**D2 What must SILO make available for each domain, at minimum?** (List per domain: compute, power, cooling, facility, network, storage)

The measurements SILO must make available for that domain, each with its canonical unit. This Topic does not decide which conformance target supplies them; Topic 5 does. The minimum is stated per domain so that it holds whether a conformance claim covers one domain or all of them, which is Topic 1's decision. A domain's minimum may be empty.

**D3 Which KPIs must the minimum support, and which domains does each need?** (List)

For each KPI, the measurements and domains it draws on, and which inputs come from outside SILO's internal layer, such as the carbon intensity of grid electricity for CUE. Every measurement a KPI draws on from inside SILO's internal layer must appear in the D2 minimum.

Starting position: PUE, WUE and CUE. Participants can challenge this.

**D4 What minimum sampling resolution applies?** (Values, per measurement or group of measurements)

For reference, the WDPC Technical Specification already sets temporal resolutions for data on the WDPC Data Bus, from 100 ms for node power profiling to 15 minutes for external coordination (WDPC Table 1). These serve real-time coordination on the bus; SILO's minimum may be coarser.

**D5 What does SILO require about accuracy?** (Choice)

- **A.** Sources must state the accuracy of each measurement.
- **B.** Measurements must meet a minimum accuracy, with values set per measurement or group of measurements.
- **C.** Neither. Accuracy is left to the source.

#### Terms this Topic adds

- **Measurement:** a quantity a data source reports, such as power draw or inlet temperature. A measurement may be carried as a WDPC Metric. This Topic uses "measurement" so it is not confused with the WDPC term Metric.
- **Engineering unit:** the physical unit a measurement is expressed in, such as kilowatts or degrees Celsius.
- **Canonical unit:** the single unit the SILO Semantic Layer sets for a measurement.
- **Sampling resolution:** how often a new value for a measurement is made available. A source may take readings more often than it makes them available.
- **Stated accuracy:** the accuracy a source declares for a measurement.
- **PUE, WUE and CUE:** Power Usage Effectiveness, Water Usage Effectiveness and Carbon Usage Effectiveness, efficiency figures reported for a data center.

#### Required shape and level of detail

Candidates follow the Topic 3 candidate template. They name measurements and units and give values for resolution and accuracy. They may name a device-class schema or protocol only as an example. They do not describe the full semantic model, data fields, protobuf schemas or KPI calculation methods.

Each measurement belongs to one domain only, and sits in the same domain in every candidate. The Discover synthesis assigns each measurement named in the responses to a domain.

Where a KPI needs a measurement from inside SILO's internal layer that responses say a typical enterprise or colocation site cannot provide with the instruments it already has, candidates either drop the KPI from D3, or keep it and include the measurement in D2. Where responses disagree, each side is taken by at least one candidate.

#### Discover questions

**1 How should SILO make sure everyone means the same unit?**
*Describe a time a unit mismatch got through: how it was caught and what it cost. Every measurement will have one agreed unit. Say whether each source should also say which unit it reports, and whether once or with every value.*

**2 For each domain you know, what is the least SILO must make available?**
*The domains are compute, power, cooling, facility, network and storage. Name each measurement and the unit you would expect it in, and say which a typical enterprise or colocation site could provide with the instruments it already has.*

**3 Which efficiency figures must that minimum support?**
*SILO starts from PUE, WUE and CUE. Say which you report or rely on and which measurements each needs, including any that come from outside the data center, such as grid carbon intensity. Name any figure you would add or drop.*

**4 How often must a new value for each measurement be available?**
*Drawing on systems you run or report from, say what interval makes a figure usable and where a shorter one would cost more than it is worth. Also say whether sources should state their accuracy, or meet a minimum accuracy.*

#### Ground rules

- Every measurement has one canonical engineering unit declared in the SILO Semantic Layer, as the SILO project page commits to.
- The minimum is a floor, not a wishlist.
- The minimum must be achievable by enterprise and colocation operators, not only hyperscalers.
- Where the WDPC protobuf data model already defines a measurement or unit, SILO aligns with it rather than redefining it.
- Vendor neutrality applies.

#### What this Topic does not cover

- **Decided in other Topics:** who converts units and where translation happens (Topic 2); whether a unit check is mandatory (Topic 4); whether a conformance claim may cover only some domains (Topic 1); what a claim covering only some domains must provide, and which conformance target supplies each measurement (Topic 5).
- **Out of scope for this Assembly:** optional or extended measurements, the full semantic model, KPI calculation methods.

Material another Topic owns is deferred, not excluded. Candidates leave it out, and the Discover synthesis records it on the deferred-items list for Topic 5.

#### How this fits with other Topics

The minimum is set per domain, independent of how Topic 1 rules on claims covering only some domains. Topic 5 combines the two, including whether a claim covering only some domains must support KPIs that draw on domains it does not cover. Topic 1 may also defer specific measurements, units or sampling rates raised in its responses; Topic 5 checks them against this Topic's outcome.
