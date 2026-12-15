# Candidate B: Per-Value Units, Stated Accuracy, Rack Power

Every value carries its unit; IT equipment is covered by rack power alone, refreshed every minute like cooling temperatures; ERF added; accuracy stated, not enforced.

## How It Works

The floor asks only for what an enterprise or colocation site already measures with equipment it controls, and lets every value carry what is needed to judge it wherever it goes. No meter is shut out for its accuracy class, and nothing depends on reaching tenant servers. Take the IT energy reading at a colocation site's UPS output, read from an existing meter, for example over Modbus. The source declares `kWh` in the stream's metadata, declares it again if the meter is replaced or rescaled, and sends `kWh` with every value. A new value is made available at least every 15 minutes, preferably from a cumulative counter so a missed reading leaves a gap rather than lost energy. The source states the meter's accuracy class, or states that it is unknown, and no minimum applies. The reading feeds PUE, WUE and CUE.

## Units, KPIs and Accuracy

| Decision | Answer |
|---|---|
| **D1: Must each source declare the unit it reports?** | Yes, for every measurement: declared in the source's metadata, declared again whenever unit or scaling changes, and carried with every value. |
| **D3: Which KPIs must the minimum support?** | PUE, WUE, CUE and ERF. PUE draws on power. WUE draws on facility and power. CUE draws on power, with grid carbon intensity and on-site fuel emission factors from outside SILO. ERF draws on facility and power. |
| **D5: What does SILO require about accuracy?** | Sources state the accuracy of every measurement, as an accuracy class or uncertainty, or state that it is unknown. No measurement must meet a minimum accuracy. |

## The Minimum by Domain

| Domain | D2: Minimum measurements (canonical unit) | D4: Minimum sampling resolution |
|---|---|---|
| **Compute** | Rack power (`kW`) | SILO minimum: every 1 minute. |
| **Power** | Facility energy (`kWh`), IT energy (`kWh`), facility power (`kW`), IT power (`kW`) | SILO minimum: every 15 minutes for all four. |
| **Cooling** | Supply temperature (`°C`), return temperature (`°C`), zone temperature (`°C`), cooling energy (`kWh`) | SILO minimum: temperatures every 1 minute; cooling energy every 15 minutes. |
| **Facility** | Water use (`m³`), outdoor temperature (`°C`), heat exported (`kWh`) | SILO minimum: water and heat exported every 24 hours where metered, otherwise once per utility billing period; outdoor temperature every 5 minutes. |
| **Network** | None | None |
| **Storage** | None | None |

## Trade-offs

**Gains:** Colocation operators and other sites without access to tenant equipment can meet the whole floor from meters, PDUs and building systems they own, and no meter is excluded for its accuracy class. Consuming applications get the unit on every value, rack power and cooling temperatures each minute to read side by side, and heat reuse reported as ERF.

**Gives up:** Those auditing PUE, WUE, CUE and ERF get stated accuracy rather than an assured meter class, and consuming applications get no server, network or storage figures from the floor. Every value must carry its unit, sites must refresh rack power and cooling temperatures every minute and meter any heat they export, keeping WUE leaves water-bill sites reporting per billing period, and what a claim covering only some domains must supply for ERF is left for Topic 5 to settle.

## Where This Came From

Many participants asked for units declared in metadata and declared again on change, power and energy metered at the facility and IT boundaries, and intervals that vary by measurement, while a smaller group asked for the unit to travel with every value, for IT power taken at rack or zone level where tenant equipment is out of reach, and for ERF alongside the starting three. Participants disagreed over whether an accuracy minimum would exclude meters sites already run, and this candidate requires every source to state accuracy while setting no minimum. No single response paired units on every value with an IT minimum confined to rack power.
