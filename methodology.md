# Methodology

[Research](./README.md) · [Português](./methodology.pt-BR.md) · [Sources](./sources.md)

The 2020 and 2026 studies address related questions using different datasets. This page summarizes the main parameters of the two technical notes from 2026.

## Data and scope

**PUCRS final project (2020).** Tariff assessment of 12 commercial units in six business categories, located in southern and southeastern Brazil and served by at least six distribution utilities. [Institutional record](https://hdl.handle.net/10923/27902).

**[Technical Note I (22 Nov 2026 version)](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf).** Twelve B3 commercial curves for Energisa Minas Rio, normalized to **12,000 kWh/year**. Tariffs from **22 June 2026 to 21 June 2027**, with **15% of weekday peak-period energy** moved to 12:00–15:00. Includes distributed-generation, battery and illustrative circuit scenarios.

**[Technical Note II (9 Dec 2026, revision 3)](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf).** **499 representative CTR load profiles** across 12 concessions: **103 B1, 100 B2 and 296 B3**. B1 and B2 use **600 kWh/month** and B3 uses **1,000 kWh/month**. Profiles carry equal weights in the main comparison.

## Tariff calculations

The synthetic 2026 calendar comprises **250 working days, 52 Saturdays and 63 Sundays or equivalent days**, with 96 fifteen-minute intervals per day type.

Energy in each time band is multiplied by the applicable **TE and TUSD** rates. Annual demand is kept constant while **0%, 5%, 10%, 15% or 20% of weekday peak-period energy** is moved off-peak.

The main comparison uses **Conventional and White tariffs**, without distributed generation, taxes, tariff flags or street-lighting charges. Other designs, including a hypothetical temporary flat rate, are examined separately.

## Network sensitivity

Note II examines **99 representative A4-to-B network curves** from distribution-tariff processes dated 2022–2026. From 5% to 20% of peak-period energy is removed and uniformly returned over two-hour, one-hour and 30-minute windows. Each simulated maximum is compared with the original 15-minute peak.

With a 20% shift, two-hour replenishment exceeded the original peak in **37 curves at midday** and **67 during nighttime off-peak**. Over 30 minutes, the respective counts were **93** and **91**.

The note also includes separate analyses of commercial BDGD records (reference date **31 Dec 2025**), distributed generation, batteries and historical ONS residual load (**Jan–Oct 2026**).

## Interpretation

Representative curves and hypothetical load shifts support scenario comparisons; they do not measure actual consumer response or physical feeder conditions. Site-specific decisions require measured load, operational constraints and network data. Processing code and intermediate matrices are not included in this public collection.
