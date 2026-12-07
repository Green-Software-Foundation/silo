# Candidate C: Operators Translate Every Source

Each operator's interoperability layer translates every source; applications get normalized data, raw via a separate route; Signals travel the WDPC Data Bus, shown through SILO.

## How It Works

Translation happens in one place at each site: the interoperability layer the operator runs. Every source is therefore converted by the party that knows what is installed and what it serves. Vendors describe what their data means rather than publishing it already translated. Take a reading from a vendor's uninterruptible power supply, reported in its native protocol, such as BACnet. The operator or an integrator acting for them sets up the operator's interoperability layer, working from the vendor's description. That layer translates the reading into the SILO Semantic Layer and converts its units. The consuming application receives the normalized reading, translated the same way as every other source on site. Someone tracing a suspect value reaches the device's own report through a separate, clearly marked route. A forecast of rising workload is delivered to infrastructure over the WDPC Data Bus, while SILO lets applications read it in the common form.

## The Data Path

| Decision | Answer |
|---|---|
| **D1: Who is responsible for translating source data into the SILO Semantic Layer?** | The interoperability layer an operator runs translates data from every source, units included, whether the operator or an integrator acting for them configures it; vendors describe what their data means. |
| **D2: What may the SILO APIs serve?** | Normalized data by default, with raw data available through a separate, clearly marked route; an application tells raw from normalized data by the route it uses. |
| **D3: How do Signals move?** | Visible to consumers through SILO in the common form, but reaching infrastructure directly on the WDPC Data Bus; SILO does not pass them on. |
| **Starting position: How does data reach SILO?** | Through the WDPC Data Bus |

## Trade-offs

**Gains:** This position works best for vendors, who leave their products unchanged apart from describing what their data means, and for applications, which receive every reading at a site translated by the same party. Operators and integrators can line up readings across vendors, such as meters that overlap, without reconciling translations made somewhere else.

**Gives up:** Operators and the integrators they hire carry translation for every source, including equipment a vendor could have mapped once. The same device is therefore translated again at each site, and smaller operators feel that cost most. Translation quality rests on the operator's interoperability layer alone (Topic 5), and each translation is only as sound as the vendor description it works from.

## Where This Came From

A smaller group of participants wanted vendors to say what each value is and operators to do the converting, because operators know which meters overlap and how equipment is installed. Others described site mapping carried out by integrators under the operator's direction. Many participants described translation errors, such as wrong scaling or readings tied to the wrong equipment, that only site knowledge exposes, and this candidate responds by placing all translation with the party that holds that knowledge. No Discover response held operator-only translation together with a separate raw route.
