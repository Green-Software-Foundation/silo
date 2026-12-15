# Candidate C: PUE and CUE, No Water

Floor supports PUE and CUE only, without water; units declared once and on change; energy every 15 minutes; KPI energy meters meet minimum accuracy.

## How It Works

A floor gets adopted when every figure it supports can be produced at every enterprise and colocation site from meters already installed, so the minimum supports PUE and CUE and leaves WUE out. Sites that report WUE draw on water data the floor does not guarantee. Take the facility energy reading from an enterprise site's main incoming meter, read for example through its building management system over BACnet. The source declares `kWh` once in the stream's metadata, and again if the meter is swapped or rescaled. A new value is made available at least every 15 minutes. The source states the meter's accuracy, and since the reading feeds PUE and CUE, the meter meets IEC accuracy class 2 or better. Nothing in the floor asks the same site to install a water meter or to enter figures from a water bill.

## Units, KPIs and Accuracy

| Decision | Answer |
|---|---|
| **D1: Must each source declare the unit it reports?** | Yes, for every measurement, declared once in the source's metadata and again whenever it changes; also with each value where the unit can vary. |
| **D3: Which KPIs must the minimum support?** | PUE and CUE; WUE is dropped from the minimum. PUE draws on power. CUE draws on power, with grid carbon intensity and emission factors for on-site fuel from outside SILO. No KPI draws on water, so water leaves the minimum. |
| **D5: What does SILO require about accuracy?** | Sources state the accuracy of every measurement. Facility energy and IT energy meters, which feed PUE and CUE, also meet IEC accuracy class 2 or better. Other measurements have no minimum. |

## The Minimum by Domain

| Domain | D2: Minimum measurements (canonical unit) | D4: Minimum sampling resolution |
|---|---|---|
| **Compute** | Server power (`W`) | SILO minimum: every 5 minutes. |
| **Power** | Facility energy (`kWh`), IT energy (`kWh`), facility power (`kW`), IT power (`kW`) | SILO minimum: every 15 minutes for all four. |
| **Cooling** | Supply temperature (`°C`), return temperature (`°C`), cooling energy (`kWh`) | SILO minimum: temperatures every 5 minutes; cooling energy every 15 minutes. |
| **Facility** | Outdoor temperature (`°C`) | SILO minimum: every 5 minutes. |
| **Network** | Network device power (`W`) | SILO minimum: every 5 minutes. |
| **Storage** | Storage device power (`W`) | SILO minimum: every 5 minutes. |

## Trade-offs

**Gains:** Sites with no water meter, or only a utility bill, meet the whole floor from electrical meters and building systems they already run, so every figure the floor supports can be produced at every conforming site rather than marked unavailable. Those reporting PUE and CUE get both on one 15-minute energy basis, with no billing-period input mixed in.

**Gives up:** Those reporting WUE, including for filings that ask for water use, get no water figure from the floor, and consuming applications cannot count on water data at any conforming site. Because every KPI in the minimum draws on power alone, the question of what a claim covering only some domains must carry to support PUE and CUE narrows to the power domain, which Topic 5 then weighs.

## Where This Came From

Many participants named PUE as the figure they rely on first and asked that the minimum need no instruments a site does not already have, while a smaller group noted that water metering varies by site and that many sites hold only utility bills. Discover raised the concern that a site without a water meter must never report zero; where responses asked for WUE to be phased in or calculated only where the data exists, this candidate removes WUE from the minimum, a step no response took outright.
