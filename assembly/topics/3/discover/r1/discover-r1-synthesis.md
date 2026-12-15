# Sustainability Interoperability Layer for Optimization (SILO) Assembly

> **About this document**
>
> This is the anonymised synthesis of one Discover round of the SILO Assembly. 
> Discover explores the problem space. **Nothing in this document is decided,
> agreed, or endorsed by the Assembly**, and it is not a consensus position of the Green
> Software Foundation or its members.
>
> This synthesis selects the strongest signals rather than reporting everything;
> the complete record is held by the facilitator and available if required.
> Individual responses are never published, and no synthesis identifies who said what.
> Counts describe how many responses supported a point.

## Topic 3: Units, Minimum Measurements and Resolution (Discover, Round 1)

This round received 12 responses from the 26 invited participants.

## Summary

The strongest agreement in the round was on the power floor. Nine of the 10 responses that described a minimum named total facility energy and IT energy in kilowatt-hours (kWh). These are the two inputs PUE needs. So the result shaped both the per-domain minimum and the KPI list.

Points on keeping the original unit traceable will be carried to Topic 2, and unit checks to Topic 4. KPI formulas and optional measurements are outside this Assembly and set aside.

The group split on accuracy. Should sources only state it, or must KPI inputs also meet a minimum? About a third chose the first, and about half chose both.

## What the Group Agrees On

### Energy, temperature and water lead the power, cooling and facility floor.

Ten responses described a minimum. Apart from one response that would keep coolant flow optional, none opposed the items below. Coolant flow came in liters per minute in two responses and liters per second in two. Water came in cubic meters in three and liters in two.

- total facility energy, kWh (9)
- IT energy, kWh (9)
- facility power demand, kW (7)
- IT power demand, kW (5)
- supply and return temperature, °C (6)
- cooling energy where metered, kWh (6)
- cooling power, kW (3)
- coolant flow where liquid cooling is used (4)
- water volume (6)
- outdoor or ambient temperature, °C (4)
- relative humidity, % (3)
- heat exported for reuse, kWh (2)

Twelve other items in these domains were each named by one response.

### Sources should declare the unit they report.

Nine of the 10 responses that answered said so. Eight treated one declaration in metadata as enough. Five of those would declare again on any change, and three would also attach the unit to some values. Only one response disagreed: it wanted the unit with every value, since reconnects and firmware updates can change scaling silently.

### PUE, WUE and CUE stay as the starting set.

Seven responses kept all three, and no response proposed dropping any. Ten named grid carbon intensity or a published emission factor as an outside input to CUE. Six proposed additions but differ on which belong in the floor.

- energy reuse, such as exported heat (4, three for the floor)
- renewable energy share (3, two for the floor)
- carbon per unit of work (3, one for the floor)
- IT load against installed capacity (2)

Two other figures were each named by one response.

## Where Views Differ

### Should sources only state accuracy, or must KPI inputs also meet a minimum?

Nine responses addressed accuracy, and five hold the majority view. They want accuracy stated, plus a minimum only for meters feeding the KPIs. One of them noted that a minimum on every instrument would exclude most existing sites. Three want accuracy stated with no minimum, since a minimum would rule out meters sites already have. None of the three addressed a minimum limited to KPI inputs. One response would set a minimum by use. No response chose to leave accuracy to the source.

### How often must power and energy values be available?

Five responses gave values, and no position holds a majority. Two set 1 to 5 minutes. Two set a 15-minute floor. One of them noted this matches electricity settlement and most grid carbon intensity data. One set hourly where meters log energy, and monthly where bills are the source. Seven of the 10 responses on resolution wanted intervals to vary by measurement.

## Open Questions

### What should the floor require from compute, network and storage?

Three responses put utilization and server power in the compute minimum, one for enterprise sites only. Two kept only IT or rack power in the floor. Four noted that colocation operators often cannot reach tenant equipment. Items named by two or more responses:

- CPU and GPU utilization, % (4 each)
- server or node power, W (4)
- CPU or GPU temperature, °C (2)
- memory utilization, % (2)
- network and storage equipment power, W (4 each)
- network throughput, bit/s (3)
- data sent and received, bytes (2)
- network utilization, % (2)
- storage capacity, used and total (4)
- storage read and write throughput, bytes/s (2)

Ten other items were each named by one response.

### Can WUE or CUE stay in the minimum where a site lacks the data?

Five responses would let either figure be marked unavailable there, rather than required everywhere. Four said water data differs from site to site. No response settled whether a water measurement then belongs in the required floor.

*This covers the strongest signals only. The full record sits with the facilitator. Nothing here is decided, and the specifics get tested in the next phase.*
