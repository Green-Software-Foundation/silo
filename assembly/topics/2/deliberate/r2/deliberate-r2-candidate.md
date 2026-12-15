# Candidate D: Shared Translation, Traceable Operator Corrections

Vendors translate where supported, operators the rest and site-context corrections; one route serves raw and normalized, each marked; Signals ride the WDPC Data Bus.

## How It Works

Translation is done once by whoever knows what a reading means, and changed only where the site changes that meaning; applications get one common form they can check against the source. Take a reading a vendor's power distribution unit reports in its native protocol, such as Modbus. Where the vendor's software or an adapter translates it, that translation serves every site using the product. Otherwise the operator's interoperability layer translates it from the vendor's description of what the reading is, such as a counter that resets. If overlapping meters make the reading double-count load, the operator retranslates it, marking it as replacing the vendor's translation, which stays readable. The application receives the normalized reading, and the unaltered report only on request. A Signal, such as a planned rise in workload or an incoming grid congestion signal, travels on the WDPC Data Bus, and SILO shows it in the common form.

## The Data Path

| Decision | Answer |
|---|---|
| **D1: Who is responsible for translating source data into the SILO Semantic Layer?** | Shared. Vendor software and adapters translate data they support, units included, in addition to their native protocol; the operator's interoperability layer translates the rest, units included, and its retranslation stands where site context changes meaning. |
| **D2: What may the SILO APIs serve?** | Normalized and raw data through the same route, every value marked as raw or normalized; raw only on explicit request, unaltered, and matchable to the normalized value translated from it. |
| **D3: How do Signals move?** | Visible to consumers through SILO in the common form, inbound or outbound, but carried on the WDPC Data Bus; SILO does not pass them on. |
| **Starting position: How does data reach SILO?** | Through the WDPC Data Bus |

## Trade-offs

**Gains:** Operators and integrators can correct a vendor translation that installation or overlapping meters make wrong, while a translation built once for a product, including one from an adapter added to installed equipment without replacing it, is reused at every site instead of rebuilt. Applications set raw beside normalized values on one route, receive raw only when they ask, and can see when an operator's translation replaced a vendor's.

**Gives up:** Vendors lose the assurance that their translation is what applications see wherever site context leads an operator to replace it, and operators who retranslate answer for that translation's quality (Topic 5). Applications must still read the mark on every value on the shared route, and recording which translation was in force when a value was used, and how raw values carry lineage, is left to Topic 4.

## Where This Came From

Many participants described vendors as the ones who know what their equipment's readings mean and operators as the ones who hold site context, and wanted applications to receive the common form by default while still reaching source data to diagnose faulty sensors and mapping errors. Many participants also described translation errors, such as wrong scaling or readings tied to the wrong equipment, that only site knowledge exposes, and this candidate responds by letting operators retranslate where site context changes a reading's meaning while the replaced vendor translation stays readable. No Discover response held together an operator's choice between translations and a single marked route for raw and normalized data.
