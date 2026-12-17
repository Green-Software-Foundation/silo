## Topic 4: Validation, Provenance and Lineage

#### At a glance

- **Closes:** GitHub issues #15 and #18
- **Runs:** in parallel with Topics 1, 2 and 3. No decision depends on another Topic's answer.

#### Purpose

SILO's purpose is producing normalized data people can trust. The SILO project page says data is validated for schema compliance, quality and consistency, but the architecture does not show where that happens or what becomes of data that fails. Translation also transforms data: schemas change, units convert, and vendor formats collapse into a common form. Without a record of those changes, a consumer cannot tell which device produced a value, what it originally read, or what was done to it. For sustainability reporting, that is the difference between an auditable figure and an assertion.

#### What this Topic must decide

**D1 Which checks are mandatory?** (Choice for each check: mandatory or advisory)

- Schema conformance
- Physical range
- Operating range
- Internal consistency
- Unit check

Each check is defined in Terms this Topic adds. Participants can propose other checks in Discover.

**D2 When must each check run?** (Choice for each check except the unit check)

- **A.** Before translation: on data as the source reported it.
- **B.** After translation: before the value is served.
- **C.** Both, before and after translation.

The unit check tests translated values, so it always runs after translation. Responsibility for a value's checks sits at the point where it is translated, before and after translation. Which conformance target that makes responsible is for Topic 5.

**D3 May an operator change operating-range limits for a site?** (Choice)

- **A.** No. The limits are those the equipment or system was designed to operate within.
- **B.** Narrow only. An operator may tighten the design limits for a site, but never loosen them.
- **C.** Narrow or widen. An operator may tighten or loosen the design limits for a site.

**D4 What happens to a value that fails a mandatory check?** (Choice)

- **A.** It is not served as normalized data. Consumers see that a value was withheld, never a zero.
- **B.** It is served, marked as failed, with the check it failed.

Whether the original reading can still be reached as raw data is Topic 2, D2.

**D5 What must the lineage of each value record?** (Choice for each item: required or optional)

- The originating device: the device or data source that produced the reading
- The original reading and its unit
- Whether the value was measured, estimated or calculated
- The translation applied, including any unit conversion
- The party that applied the translation
- The time of the reading
- The time of translation
- The checks the value passed
- For a Signal SILO serves or makes visible: the system that issued it and when

Items about translation apply only to normalized values. What a failed value carries is D4. Participants can propose other items in Discover.

For reference, WDPC Annex A defines a core message wrapper that carries a message timestamp and the identity of the publishing component. The publishing component may be an adapter rather than the device that took the reading.

**D6 How does lineage reach the consumer?** (Choice)

- **A.** All lineage is attached to every value SILO serves.
- **B.** Required items are attached to every value SILO serves; optional items are included in the same response as the value, only if the consumer requests them.
- **C.** All lineage is included in the same response as the value, only if the consumer requests it.

SILO is stateless, so lineage reaches a consumer only in the same response as the value it describes. SILO sets no retention for either; how long a value and its lineage are kept belongs to consumers (issue #13).

#### Terms this Topic adds

- **Validation:** checking data against defined rules before it is used.
- **Check:** a single validation rule.
- **Mandatory check:** a check SILO requires on every value it applies to.
- **Advisory check:** a check SILO recommends but does not require.
- **Schema conformance:** a check that data has the structure expected of it. Before translation, that is the structure its source declares; after translation, the structure the SILO Semantic Layer sets for its measurement. Where a source declares no structure, this check can run only after translation.
- **Physical range:** a check that a value falls within limits physically possible for its measurement, the same at every site, such as an inlet temperature that is not 500°C.
- **Operating range:** a check that a value falls within the operating limits of the equipment or system that produced it, such as a chiller's rated supply temperature range. By default, these are the limits it was designed to operate within; D3 decides whether an operator may change them for a site. Where no design limits are stated, this check cannot run for that value.
- **Internal consistency:** a check that a value agrees with related values, such as rack power readings that do not add up to more than the feed supplying them, or a meter reading that does not jump impossibly from its previous value.
- **Unit check:** a check that, after translation, each value is in the canonical unit for its measurement.
- **Provenance:** where a value came from: the device or data source that produced it.
- **Lineage:** the record of a value's provenance and of everything done to it before it was served.
- **Measured, estimated or calculated:** measured means read directly from an instrument; estimated means filled in or modeled where no reading exists; calculated means derived from other values.

This Topic also uses terms other Topics add, as they define them: translation, normalized data and raw data (Topic 2); measurement and canonical unit (Topic 3).

#### Required shape and level of detail

Candidates follow the Topic 4 candidate template. They say which checks are mandatory, when each runs, whether an operator may change operating-range limits, what happens to a value that fails, what lineage records and how it reaches the consumer. They may name a protocol or existing standard only as an example. They do not describe audit procedures, specific limits, data fields, storage formats or transport mechanisms.

Each check belongs to one category, the same in every candidate:

- A check of a value's structure is schema conformance.
- A check that a translated value is in its canonical unit is the unit check. A check, before translation, of the unit a source reports is deferred to Topic 5, since whether sources declare units is Topic 3, D1.
- A check of one value against limits that hold at every site is physical range; against limits for the equipment or system that produced it, from its design or as changed for a site under D3, operating range.
- A check of a value against other values, including earlier values of the same measurement, is internal consistency.

The Discover synthesis places each check named in the responses. A check that fits none of these, such as a check that data has arrived on time, becomes its own row in every candidate.

Lineage items follow the same approach. Anything that identifies or describes the device or data source that produced a reading, such as its firmware version, belongs to the originating device. Anything that describes how a value was translated, such as the mapping version, belongs to the translation applied. An item about an instrument's condition, such as its last calibration, is out of scope, and its stated accuracy is Topic 3, D5. An item that fits none of the listed items, such as the component that published a value, becomes its own row in every candidate.

Where a response names a specific limit, such as a temperature range, or a retention period, candidates leave it out and the Discover synthesis records it on the deferred-items list.

#### Discover questions

**1 Which checks should every reading pass?**
*Drawing on data you have relied on, describe a bad reading that got through: what was wrong with it and how it was found. Say which checks should always run, and whether each should run before data is translated into the common form, after, or both. Also say whether an operator should be able to tighten or loosen the equipment's design limits for a site, and why.*

**2 What should happen to a reading that fails a check?**
*It could be withheld, with users told a value was withheld, or passed on with a mark saying which check it failed. Say which you would want for the systems you run or report from, and what each would cost you when a sensor misbehaves.*

**3 What would an auditor need to trace behind a figure built from SILO data?**
*Think of a PUE, WUE or CUE figure you have reported or relied on. Say what an auditor would need to trace for each value behind it, such as the device it came from, its original reading or how it was converted, and which of these you could record today. Say whether you need the same for forecasts or instructions another system sends you. Say whether that record should arrive with every value or only when you request it, and what each would cost you.*

#### Ground rules

- Requirements reflect the assurance that sustainability reporting needs. The EU Energy Efficiency Directive (EED) and Corporate Sustainability Reporting Directive (CSRD) may be cited as examples only.
- Mandatory checks and required lineage must be proportionate and achievable by enterprise and colocation operators, not only hyperscalers.
- Vendor neutrality and "augment, don't replace" apply. Vendors must not have to change their native protocols for their data to be checked or traced.
- Where the WDPC protobuf data model already carries an item of lineage, such as a timestamp or the identity of the publishing component, SILO aligns with it rather than redefining it.
- The unit check tests against the canonical unit the SILO Semantic Layer sets for each measurement, as Topic 3's ground rules set out.
- SILO is stateless: it does not store data, and how long data is kept belongs to consumers (issue #13). The same applies to lineage.
- SILO assumes that every instrument and piece of equipment that provides data SILO receives is properly maintained and calibrated. Checks catch faults; they do not replace maintenance.

#### What this Topic does not cover

- **Decided in other Topics:** which elements are part of SILO and what each conformance target must do (Topic 1); who translates data, what the SILO APIs serve, including how raw data is marked, and how Signals move (Topic 2); whether sources declare units, the minimum measurements and accuracy (Topic 3); how this Topic's answers apply to Topic 1's boundary and conformance targets (Topic 5).
- **Out of scope for this Assembly:** audit and certification procedures, reporting templates, specific range limits, data storage and retention, data fields and storage formats, transport and security mechanisms, how instruments are maintained and calibrated, external ESG output (covered by the External Interface Specification).

Material another Topic owns is deferred, not excluded. Candidates leave it out, and the Discover synthesis records it on the deferred-items list for Topic 5.

#### How this fits with other Topics

This Topic decides when checks run, whether operators may change operating-range limits, what happens to failed values and what lineage records, without assuming where Topic 1 draws the boundary or whom Topic 2, D1 makes responsible for translation. Checks sit at the point of translation, so this holds whatever Topic 2 decides; Topic 5 assigns responsibility and applies these answers to Topic 1's boundary. For example, if D2 runs a check before translation and Topic 1 places Protocol Adapters in context, Topic 5 decides how that check can be required and of which conformance target. Where more than one party may translate, D5 says whether lineage records which party did.
