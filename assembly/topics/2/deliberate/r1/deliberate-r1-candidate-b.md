# Candidate B: Operator Arbitrates, One Marked Route

Vendors translate where supported, operators the rest and settle overlaps; one route serves raw and normalized, each value marked; Signals ride the WDPC Data Bus.

## How It Works

Translation is shared, and the operator, who knows what installed equipment serves, settles which translation stands; applications can always set a normalized value beside the source's report. Take a reading a vendor's power distribution unit reports in its native protocol, such as Modbus. Where the vendor's software or adapter supports translation, it publishes the reading in the SILO Semantic Layer, in addition to its native protocol. Where it does not, the operator's interoperability layer translates it. Where site knowledge changes what the reading means, the operator retranslates it and that translation is served. The application receives the normalized reading unless it asks for the reading as the device reported it. Both arrive through the same route, each value marked raw or normalized. A Signal such as a planned rise in workload reaches infrastructure on the WDPC Data Bus, and SILO shows it to applications in the common form.

## The Data Path

| Decision | Answer |
|---|---|
| **D1: Who is responsible for translating source data into the SILO Semantic Layer?** | Shared. Vendor software and adapters translate the data they support, units included, in addition to their native protocol; the operator's interoperability layer translates the rest, units included, and may retranslate any data, choosing which stands. |
| **D2: What may the SILO APIs serve?** | Normalized and raw data through the same route, every value marked as raw or normalized; an application receives normalized data unless it asks for raw. |
| **D3: How do Signals move?** | Visible to consumers through SILO in the common form, but reaching infrastructure directly on the WDPC Data Bus; SILO does not pass them on. |
| **Starting position: How does data reach SILO?** | Through the WDPC Data Bus |

## Trade-offs

**Gains:** This position works best for operators and integrators who hold site context, because they can correct a vendor translation that misreads how equipment is installed or what it serves. It also helps applications that check translations, which can compare raw and normalized values from one route without lining up two sources to find a faulty sensor or a mapping error.

**Gives up:** Vendors lose the assurance that their translation is the one applications see, and operators who retranslate carry that work and must answer for its quality (Topic 5). Every application has to read the mark on each value, because raw and normalized data can arrive together, and raw values on the shared route need their own treatment of lineage (Topic 4).

## Where This Came From

Many participants described operators as holding site context that vendors lack, and a smaller group wanted operators to do the converting or owners to choose among translation paths. Many participants also wanted to compare translated values against what the source reported in order to trace faulty sensors and mapping errors, and this candidate responds by serving both through one route with every value marked. No Discover response held together an operator's choice between translations and a single marked route for raw and normalized data.
