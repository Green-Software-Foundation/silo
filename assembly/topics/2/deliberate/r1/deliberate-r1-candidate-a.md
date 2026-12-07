# Candidate A: Shared Translation, Separate Raw Route

Vendors translate supported data, operators the rest; SILO serves normalized data, raw on a separate route; Signals ride the WDPC Data Bus, visible in SILO.

## How It Works

Translation is done where knowledge of the data sits, and consuming applications rely on one common form without losing sight of what the source reported. Vendors know what their equipment's readings mean; operators know where that equipment sits and what it serves. Take a reading that a vendor's cooling unit reports in its native protocol, such as Modbus. Where the vendor's software or adapter supports translation, it publishes the reading already in the SILO Semantic Layer, units converted, alongside its native protocol. Where it does not, the operator's interoperability layer translates it. Either way, the application receives the normalized reading by default. A technician diagnosing a faulty sensor reaches the reading as the device reported it through a separate, clearly marked route. A Signal such as a planned rise in workload reaches infrastructure on the WDPC Data Bus, and SILO shows it to consuming applications in the common form.

## The Data Path

| Decision | Answer |
|---|---|
| **D1: Who is responsible for translating source data into the SILO Semantic Layer?** | Shared. Vendor software and adapters translate the data they support, in addition to their native protocol; the interoperability layer an operator runs translates everything else. Each converts units for what it translates. |
| **D2: What may the SILO APIs serve?** | Normalized data by default, with raw data available through a separate, clearly marked route; an application tells raw from normalized data by the route it uses. |
| **D3: How do Signals move?** | Visible to consumers through SILO in the common form, but reaching infrastructure directly on the WDPC Data Bus; SILO does not pass them on. |
| **Starting position: How does data reach SILO?** | Through the WDPC Data Bus |

## Trade-offs

**Gains:** Vendors that already map their equipment translate once per product line, so operators and integrators carry translation only for legacy and unmapped equipment. Consuming applications cannot mistake raw data for normalized data, because raw data arrives only where they deliberately ask for it, while diagnosing a faulty sensor or a mapping error stays possible.

**Gives up:** Operators still carry translation for every vendor that does not support it, so their cost depends on the equipment mix at each site, and translation quality has to be answered for by two different parties (Topic 5). An application that wants raw and normalized values side by side must draw on two routes and line them up itself, and the separate raw route needs its own treatment of lineage (Topic 4).

## Where This Came From

Many participants described vendors as the ones who know what their equipment's readings mean and operators as the ones who hold site context, and wanted applications to receive the common form by default while still reaching source data to diagnose faulty sensors and mapping errors. Many also described forecasts arriving late or at the wrong place, leading to decisions based on stale intent, and this candidate responds by leaving delivery to the WDPC Data Bus while SILO makes Signals readable in a common form.
