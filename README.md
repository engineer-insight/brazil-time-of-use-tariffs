# Time-of-use tariffs, demand flexibility and distribution networks in Brazil

**Felipe Figueiró** · Applied research in electrical engineering · 2018–present

[Português](./README.pt-BR.md) · [Full-text documents](./publications/README.md) · [Methodology](./methodology.md) · [Sources](./sources.md) · [Profile](https://github.com/engineer-insight)

How do time-of-use tariffs affect customers' electricity bills, and under what conditions does shifting demand also benefit distribution networks? I have investigated these questions through load-profile and tariff studies since 2018.

The research brings together commercial applications, representative low-voltage consumption profiles, demand-flexibility scenarios and contributions to ANEEL's tariff-modernization process.

## Publications and research history

| Period | Document | Scope |
| --- | --- | --- |
| **2020** | [Electrical Engineering final project, PUCRS](https://hdl.handle.net/10923/27902) | Tariff optimization across 12 multisite commercial units; four had favorable outcomes under the White tariff. |
| **Mar 2026** | [Submission to ANEEL Public Consultation 46/2025](./publications/2026-03-08_CP46-2025_Contribuicao_Tecnica.pdf) | Load-profile suitability, customer communication, demand-response monitoring and tariff transition. |
| **Nov 2026** | [Technical Note I — Tarifa Hora Certa e flexibilidade na baixa tensão](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) | 12 B3 profiles, storage and load-shifting scenarios, illustrative circuit effects. |
| **Dec 2026** | [Technical Note II — Hora Certa e participação da baixa tensão, revision 3](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf) | 499 profiles across 12 concessions and 99 network curves, with tariff and energy-return scenarios. |
| **Under revision** | Policy note | Integrates Technical Notes I and II and their technical-regulatory context, with participation by Prof. Dr. Géremi Gilson Dranka. |

PDFs of the three 2026 technical documents are available in [publications](./publications/README.md). The Technical Note I PDF here is dated **22 November 2026**; a later version dated **25 November 2026** is not included in this repository.

## Findings from the 2026 studies

### Consumer profiles and tariff choice

Technical Note II examines **499 equally weighted representative load profiles**, comparing annual TE and TUSD charges under Conventional and White tariffs. With no change in demand timing, **291 profiles** incurred charges at or below the Conventional tariff. With a simulated shift of **15% of weekday peak-period energy**, the count rose to **387**.

![Representative load profiles with annual TE and TUSD charges at or below Conventional cost under different peak-period energy-shifting scenarios.](./figures/tariff-scenarios-en.svg)

The comparison uses selected representative profile types, excludes on-site generation in its main scenario, and excludes taxes and tariff flags. These are not observed market-wide shares of low-voltage consumers.

### Distribution-network effects

The hour and duration of energy return change the simulated maximum demand. Across **99 representative network curves**, shifting 20% of peak-period energy into a two-hour window produced peaks above the original maximum in **37 curves** with midday return (12:00–14:00), compared with **67 curves** at the start of nighttime off-peak.

When the same energy was returned over 30 minutes, the counts were **93 and 91 curves**, respectively.

![Representative network curves exceeding their original maximum under different return periods and durations.](./figures/network-peak-sensitivity-en.svg)

These are sensitivity results for representative curves, not evidence of actual feeder overload. [Technical Note I](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) also uses an illustrative pump example in which the same tariff savings can coincide with different circuit peaks.

## Regulatory participation

In March 2026, I submitted an [individual contribution to ANEEL Public Consultation 46/2025](./consultation-cp46-2025.md). ANEEL's **Joint Technical Note 14/2026** records that contribution in **items 127, 146 and 203**, concerning demand response, communication and individual customer information.

ANEEL approved the Tarifa Hora Certa framework on **11 December 2026**, after both independent technical notes had been completed. Their simulations reflect the tariff parameters and assumptions available at the respective analysis cutoffs, not a recalculation under the final approved rules.

[Regulatory record and ANEEL references](./regulatory-record.pt-BR.md)

## Ongoing research

Technical Notes I and II are being integrated into a **policy note under revision**, with participation by **Prof. Dr. Géremi Gilson Dranka**. The document consolidates the earlier analyses and their technical-regulatory context ahead of submission. **It has not been submitted or published**, and the formal author list will be recorded in the final version.

The tariff research also connects to ongoing work on Brazil's interconnected power system. [Technical Note I, pages 11 and 14](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf), contains an ONS-based residual-load chart and references academic work in development. The related manuscript remains private.

[Ongoing power-system research](https://github.com/engineer-insight/engineer-insight/blob/main/research/sin-operational-regimes/README.md)

## Research documentation

[Publications and versions](./publications/README.md) · [Methods and assumptions](./methodology.md) · [Source data and dates](./sources.md) · [Citation guide](./CITATION.md)

---

## Copyright and permitted use

**Copyright © 2026 Felipe Figueiró. All rights reserved.**

Public access to this repository does not grant permission to reproduce, redistribute, adapt or commercially exploit original materials for which Felipe Figueiró holds the rights without prior written authorization, except as permitted by applicable law, GitHub's Terms of Service or an express license applicable to a specific work. Academic citation with proper attribution is welcome. Third-party materials, public data and co-authored works remain subject to their respective rights and terms.

[Full copyright notice (English and Portuguese)](./COPYRIGHT.md)
