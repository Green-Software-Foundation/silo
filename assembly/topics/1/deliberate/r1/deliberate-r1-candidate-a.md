# Candidate A: Scoped Claims, One Common Model

Equipment, adapters, operator layers, sites and consuming applications claim scoped conformance, equipment only for data it exposes; SILO defines adapter interfaces, one semantic model, APIs.

## How It Works

SILO conformance applies to what operational data means as it leaves a source, not to how it is collected. SILO defines the shape that adapters hand on and the model that gives readings their meaning. Every claim states what it covers and is shown in exchange with an independently built system. Take a cooling controller that speaks Modbus. To claim conformance, its vendor supplies an adapter that maps the controller's registers to the SILO semantic model. The adapter passes on each reading with its meaning, unit, time and the asset it describes, and marks any gap as missing rather than zero. The claim names the controller and the cooling data it covers. The controller keeps speaking Modbus, and nothing about it is replaced. If a third-party gateway does the mapping instead, the gateway makes the claim, not the controller. The controller makes no claim about power, compute or any other domain.

## The Conformance Boundary

| Decision | Answer |
|---|---|
| **D1: What can conform to SILO?** | Equipment and devices; vendor software and adapters; the interoperability layer an operator runs; a data center facility or site; consuming applications. |
| **D2: Are Protocol Adapters part of SILO?** | Middle position: SILO defines the adapter interface and its required output; no protocol is mandatory. |
| **D2: Which other elements does SILO specify?** | Mapping and Translation: SILO, for the mapped output, not the method. SILO Semantic Layer: SILO, one common model that existing ontologies map into. SILO APIs: SILO. |
| **D3: What must each conformance target do?** | Each claim declares covered domains and assets and shows exchange with an independent system. Equipment: exposes its own readings with meaning, unit, time and source asset; gaps marked missing. Adapters: emit that output. Interoperability layer: serves it through SILO APIs with asset relationships, for some domains or all. Site: the same, declared domains only. Consuming applications: interpret it correctly. |
| **D4: What does SILO explicitly not require?** | Changing native protocols; any specific protocol or transport; replacing equipment; covering every domain; operating or controlling infrastructure; guaranteed accuracy; any efficiency or sustainability result. |

## Trade-offs

**Gains:** Consuming platforms interpret one model instead of each vendor's register maps, units and scaling, and can themselves claim correct interpretation. Buyers can trust that a device claim reflects what the device itself exposes, not a gateway placed in front of it.

**Gives up:** Device makers whose products reach SILO only through a third-party gateway cannot claim conformance for the device. Operators who already describe their sites in established ontologies must map them into the one common model, and Topic 3 builds its metric set inside that single model.

## Where This Came From

The Discover synthesis converged on claims that declare their scope, an adapter interface with no mandatory protocol, and conformance shown through exchange with an independent system. It also recorded doubt about whether a device behind a gateway, or an application that only reads data, should be able to claim, and this candidate admits each only for what it does itself: equipment for the data it exposes, applications for correct interpretation.
