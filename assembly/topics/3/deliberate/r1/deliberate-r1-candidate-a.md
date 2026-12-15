# Candidate A: Declared Units and a Fifteen-Minute Floor

Sources declare units once and on change; minimum includes IT device power; energy every 15 minutes; all state accuracy, KPI energy meters meet a minimum.

## How It Works

The floor relies on instruments enterprise and colocation sites already run. It asks for more only where PUE, WUE and CUE depend on it. Units are declared where they cannot be lost. Sampling follows what each figure needs rather than one rate for everything. Accuracy is stated everywhere but enforced only at the meters the KPIs rest on.

Take the IT energy reading at a colocation site's UPS output, read from an existing meter, for example over Modbus. The source declares `kWh` once in the stream's metadata, and declares it again if the meter is replaced or its scaling changes. A new value is made available at least every 15 minutes, preferably from a cumulative counter so a missed reading leaves a gap rather than lost energy. The source states the meter's accuracy, and the meter meets IEC class 2 or better. The reading feeds PUE, WUE and CUE.

## Units, KPIs and Accuracy

| Decision | Answer |
|---|---|
| **D1: Must each source declare the unit it reports?** | Yes, for every measurement, declared once in the source's metadata and again whenever it changes; also with each value where the unit can vary. |
| **D3: Which KPIs must the minimum support?** | PUE, WUE and CUE. PUE draws on power. WUE draws on facility and power. CUE draws on power, with grid carbon intensity and emission factors for on-site fuel from outside SILO. WUE is kept, so water stays in the minimum. |
| **D5: What does SILO require about accuracy?** | Sources state the accuracy of every measurement. Facility energy and IT energy meters, which feed PUE, WUE and CUE, also meet IEC accuracy class 2 or better. Other measurements have no minimum. |

## The Minimum by Domain

| Domain | D2: Minimum measurements (canonical unit) | D4: Minimum sampling resolution |
|---|---|---|
| **Compute** | Server power (`W`) | SILO minimum: every 5 minutes. |
| **Power** | Facility energy (`kWh`), IT energy (`kWh`), facility power (`kW`), IT power (`kW`) | SILO minimum: every 15 minutes for all four. |
| **Cooling** | Supply temperature (`°C`), return temperature (`°C`), cooling energy (`kWh`) | SILO minimum: temperatures every 5 minutes; cooling energy every 15 minutes. |
| **Facility** | Water use (`m³`), outdoor temperature (`°C`) | SILO minimum: water every 24 hours where metered, otherwise once per utility billing period; outdoor temperature every 5 minutes. |
| **Network** | Network device power (`W`) | SILO minimum: every 5 minutes. |
| **Storage** | Storage device power (`W`) | SILO minimum: every 5 minutes. |

## Trade-offs

**Gains:** Those reporting PUE, WUE and CUE, and those auditing them, get energy at the 15-minute interval used for electricity settlement and most grid carbon intensity data. That energy comes from meters of known minimum accuracy, so a claimed saving can be checked against measurement error. Consuming applications also get device power in every IT domain, without the utilization and throughput figures many sites cannot supply.

**Gives up:** Colocation operators without access to tenant equipment cannot provide server, network or storage device power from their own instruments. Sites whose IT boundary meters fall below class 2 need a meter upgrade, and sites with only water bills report WUE no finer than their billing period. Sites doing active load shifting get no guarantee finer than 15 minutes, and because units travel in metadata rather than with each value, lineage must carry each redeclaration so a unit change stays visible (Topic 4).

## Where This Came From

Many participants asked for units declared once per stream in versioned metadata and declared again on change, power and energy metered at the facility and IT boundaries, and intervals that vary by measurement. Participants disagreed over accuracy, between stating it everywhere and requiring a minimum, and this candidate requires statements from all sources and a minimum only at the energy meters PUE, WUE and CUE depend on.
