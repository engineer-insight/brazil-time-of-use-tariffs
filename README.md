# Time-of-use tariffs and demand flexibility in Brazil

**Felipe Figueiró** · Applied research in electrical engineering · 2018–present

[Português](./README.pt-BR.md) · [Felipe Figueiró](https://github.com/engineer-insight) · [Methodology](./methodology.md) · [Sources](./sources.md)

Tariff choice depends on how and when each consumer uses electricity. Some load profiles benefit from a time-of-use tariff without changing their routine. Others need to move consumption to different hours, while some remain better served by the Conventional tariff. At the distribution level, the timing and concentration of that shift can also change network peaks.

I have worked on these questions systematically since 2018, moving from commercial-unit assessments to studies involving distributed generation, batteries, representative network curves and demand flexibility.

## Research history

| Year | Study | Scope |
| --- | --- | --- |
| **2018** | Systematic studies begin | Load profiles and tariff optimization for low-voltage consumers. |
| **2020** | [Electrical Engineering final project, PUCRS](https://hdl.handle.net/10923/27902) | 12 commercial units across six business categories and at least six utilities. Four units had favorable results under the White tariff. |
| **Mar 2026** | [Contribution to ANEEL Public Consultation 46/2025](./consultation-cp46-2025.md) | Individual billing information, tariff suitability, phased implementation and measured demand response. |
| **Nov 2026** | [ANEEL Joint Technical Note 14/2026](./regulatory-record.pt-BR.md) | Names the author in items 127, 146 and 203 before the independent reports. |
| **Nov 2026** | [*Tarifa Hora Certa e flexibilidade na baixa tensão* · Technical Note I (22 Nov)](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) | 12 B3 commercial profiles at Energisa Minas Rio; tariffs, load shifting, distributed generation, storage and an illustrative circuit. |
| **Dec 2026** | [*Hora Certa e participação da baixa tensão* · Technical Note II, rev. 3](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf) | 499 profiles across 12 concessions and 99 representative network curves, examining bills and the timing of shifted demand. |
| **Under revision** | Policy note on time-of-use pricing in low-voltage electricity distribution | Integrates Technical Notes I and II and their technical and regulatory context, with participation from Prof. Dr. Géremi Gilson Dranka. |

[PUCRS publication](https://hdl.handle.net/10923/27902) · [ANEEL consultation contribution](./consultation-cp46-2025.md) · [References](./CITATION.md)

## Findings from the 2026 studies

In Note II, I compared **499 consumer profiles** under Conventional and White tariffs, first keeping the original schedule and then shifting part of weekday peak-period consumption to off-peak hours. Each profile's annual energy remained constant.

![Profiles with annual TE and TUSD charges at or below Conventional with 0%, 5%, 10%, 15% and 20% of weekday peak energy shifted.](./figures/tariff-scenarios-en.svg)

| Weekday peak energy shifted | Profiles at or below Conventional cost |
| --- | ---: |
| 0% | 291 of 499 |
| 5% | 321 of 499 |
| 10% | 359 of 499 |
| 15% | 387 of 499 |
| 20% | 419 of 499 |

With unchanged consumption timing, **291 profiles** had annual TE and TUSD charges at or below Conventional. That count rose to **387** when 15% of peak-period energy was shifted. The calculation uses equally weighted representative profiles, White-tariff prices, and excludes on-site generation, taxes and tariff flags in this main scenario.

### Consumer savings and distribution-network peaks

The network results varied with the hour and duration of the shifted load. Across **99 representative network curves**, moving 20% of peak-period energy into a two-hour window produced **37 curves** above their original maximum at midday, compared with **67** at the start of nighttime off-peak.

When the same energy was concentrated into **30 minutes**, those counts increased to **93** and **91**, respectively. The return period matters as much as the selected time band.

![Network curves exceeding their original maximum after shifting 20% of weekday peak energy. Two-hour, one-hour and 30-minute return windows, Technical Note II (2026).](./figures/network-peak-sensitivity-en.svg)

Note I illustrates the issue with a pump. Moving its load to midday or nighttime saves the same R$ 11.37 per working day, yet the illustrative circuit reaches **33 kW at midday** or **38 kW at night**, compared with **35 kW** in the original routine.

### Connection to power-system research

[Technical Note I (pages 11 and 14)](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) includes an ONS-based chart showing changes in Brazil's residual load between 15:00 and 19:00. The note itself records the analysis's connection to an academic manuscript in development. This is an existing published link between low-voltage time-of-use pricing and power-system operation research.

[Ongoing research on Brazilian power-system operation and flexibility](https://github.com/engineer-insight/engineer-insight/blob/main/research/sin-operational-regimes/README.md).

## Research and regulatory participation

My [March 2026 contribution to ANEEL Public Consultation 46/2025](./consultation-cp46-2025.md) addressed customer-specific tariff outcomes, information before automatic enrolment and measured response. In November 2026, ANEEL's Joint Technical Note 14/2026 cited the contribution in **items 127, 146 and 203**. Item 203 reproduces part of the proposal for individualized billing information. The December decision introduced at least three information-only billing cycles ahead of the tariff change.

[Regulatory record and original ANEEL references](./regulatory-record.pt-BR.md)

## Uses of the research

Tariff assessment starts with the consumer's load profile and the operational scope for moving demand. Distribution-network assessment also needs the timing, duration and coincidence of that demand. For tariff modernization, individual billing information and measured response can help assess both outcomes.

Technical Notes I and II preceded the **11 December 2026** approval of Tarifa Hora Certa. Their calculations use the White-tariff prices and regulatory assumptions considered at the time, rather than the final approved tariff rules.

## Research continuation

A policy note is being developed and revised with the participation of **Prof. Dr. Géremi Gilson Dranka**. It consolidates Technical Notes I and II and their technical and regulatory context into a single document being prepared for submission. Both original notes remain available as records of the earlier research. The policy note has not yet been submitted or published; its formal author list and final version will be recorded once settled.

## Full-text publications

- [2020 undergraduate research, PUCRS](https://hdl.handle.net/10923/27902)
- [Technical submission to ANEEL Public Consultation 46/2025 (March 2026)](./publications/2026-03-08_CP46-2025_Contribuicao_Tecnica.pdf)
- [Technical Note I, version of 22 November 2026](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf)
- [Technical Note II, revision 3, 9 December 2026](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf)

[Publications and versions](./publications/README.md) · [Citation guide](./CITATION.md)

## Research material

[Methodology](./methodology.md) · [Data sources and dates](./sources.md) · [Regulatory record (Portuguese)](./regulatory-record.pt-BR.md) · [Citation details](./CITATION.md)
