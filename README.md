# Time-of-use tariffs, demand flexibility and distribution networks in Brazil

**Felipe Figueiró · Electrical engineer and energy consultant · Electricity sector since 2014 · Tariff research since 2018** · [ORCID](https://orcid.org/0009-0004-5838-2555)

[Português](./README.pt-BR.md) · **English**

[Publications](./publications/README.md) · [Methodology](./methodology.md) · [Regulatory record](./regulatory-record.md) · [Sources](./sources.md) · [Citation guide](./CITATION.md)

![2026 research: 499 load profiles across 12 distribution concessions and 99 representative network curves.](./figures/research-overview-en.svg)

How do tariff structures affect electricity bills, and when does shifting demand also benefit distribution networks? These questions have guided my research since 2018. The work connects electrical engineering, energy economics and regulation, with applications in energy management, demand flexibility and new low-voltage services.

## Professional and consulting context

I have worked in Brazil's electricity sector since June 2014 (nearly 13 years of experience as of December 2026), including more than a decade at **GV Energy / ENGIE Soluções (2014–2025)** and independent consulting through **AXIONN since 2025**.

This research line, developed since 2018, is grounded in practical energy consulting: assessing consumption and tariff suitability, optimizing contracts and energy costs, and working with metering, telemetry and billing for large consumers and multisite portfolios. The public studies extend that perspective to low-voltage consumers, distributed generation and storage, and the technical and economic implications for distribution networks.

Applications include comparative billing, load-management strategies, feasibility assessment of behind-the-meter resources and regulatory analysis. The published simulations are independent research, not client case files or studies issued by a former employer.

[Professional experience](https://github.com/engineer-insight/engineer-insight/blob/main/README.md#professional-experience-and-delivery) · [AXIONN consulting](https://axionnenergia.com/sobre)

## Tarifa Hora Certa | Decision of 11 December 2026

ANEEL's Board approved the expansion of time-of-use pricing for low-voltage customers. Under the consumption criterion, the estimated target group comprises **5.8 million consumer units by 2031**. *Tarifa Branca* (White Tariff) remains the regulatory name; *Tarifa Hora Certa* is the customer-facing name.

| Implementation stage | Reference average monthly consumption |
| :--- | ---: |
| April 2028 | ≥ 1,800 kWh |
| April 2029 | ≥ 1,000 kWh |
| April 2031 | ≥ 500 kWh |

The decision includes individual advance notice and at least three information-only billing cycles, without financial effects, for customers enrolled under these stages. Under Cycle 2, utilities are to submit tariff-structure proposals within 120 days of the resolution taking effect.

[**Read ANEEL's decision summary**](https://www.gov.br/aneel/pt-br/assuntos/noticias/2026/entenda-o-que-muda-na-sua-conta-de-energia-com-a-aprovacao-da-tarifa-hora-certa) · [Rapporteur's vote](https://www2.aneel.gov.br/aplicacoes/noticias_area/arquivos/6rpe2026-item01-48500.034060-2025-88.pdf) · [Regulatory record](./regulatory-record.md)

*Source: vote of 11 December 2026, paragraphs 323 and 352–354, and decision item IV. The table summarizes the consumption criterion; other rules, exceptions and transition arrangements are detailed in the official documents.*

---

## Independent research findings

The simulations below were completed on **9 December 2026**, before ANEEL's decision. They examine White Tariff parameters and demand-flexibility scenarios; they do not estimate the effects of the approved framework.

### 01 | Load profiles determine economic suitability

In Technical Note II, **58.3% of the 499 profiles analyzed** had annual TE + TUSD charges at or below Conventional tariff charges, without changing demand timing. With a simulated shift of 15% of weekday peak-period energy to off-peak, the share rose to **77.6%**.

![Scenarios shifting 0%, 5%, 10%, 15% and 20% of peak-period energy: respectively 291, 321, 359, 387 and 419 of 499 profiles at or below Conventional tariff charges.](./figures/tariff-scenarios-en.svg)

*Scope:* equally weighted CTR representative profiles, constant total energy consumption, no distributed generation, excluding taxes, tariff flags and public-lighting charges. These shares describe the simulated profiles, not the national customer population.

**Practical implication:** monthly consumption is an eligibility criterion, but understanding load profiles and customers' operational constraints is essential to assess tariff suitability and available flexibility.

[Technical Note II — full methods and results](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf)

### 02 | Load-restoration duration also matters for networks

Across 99 representative network curves, shifting 20% of peak-period energy into a two-hour window raised the original maximum in 37 curves with restoration starting at noon, compared with 67 at the start of nighttime off-peak. With restoration concentrated into 30 minutes, the counts increased to 93 and 91.

![Network curves exceeding their original maximum, out of 99: two hours, 37 at noon and 67 at nighttime off-peak start; one hour, 62 and 76; 30 minutes, 93 and 91.](./figures/network-peak-sensitivity-en.svg)

These are sensitivity results for representative curves, not evidence of actual feeder overload. [Technical Note I](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) also presents an illustrative pump example in which equal tariff savings coincide with different circuit peaks.

**Practical implication:** scheduling EV charging, storage and other flexible loads requires consideration of prices, local net load, asset constraints and the concentration of restored demand. This is relevant to tariff redesign under Cycle 2.

[Methods, assumptions and limitations](./methodology.md)

---

## Publications | Research timeline

| Date | Document | Scope |
| :--- | :--- | :--- |
| **2020** | [Electrical Engineering undergraduate thesis · PUCRS](https://hdl.handle.net/10923/27902) | 12 multisite commercial units; four economically suitable for the White Tariff. |
| **8 Mar 2026** | [Submission to ANEEL Public Consultation 46/2025](./publications/2026-03-08_CP46-2025_Contribuicao_Tecnica.pdf) | Tariff suitability, consumer information, transition and response monitoring. |
| **22 Nov 2026** | [Technical Note I](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) | 12 B3 commercial profiles, load shifting, distributed generation and storage. |
| **9 Dec 2026** | [Technical Note II · revision 3](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf) | 499 profiles, 12 concessions and 99 representative network curves. |
| **Under revision** | Policy note | Integrates Technical Notes I and II and their technical-regulatory context. |

The full-text documents are in Portuguese. Technical Note I is dated **22 November 2026**.

[**Browse the full-text publications**](./publications/README.md)

## Regulatory participation | Public Consultation 46/2025

In March 2026, I submitted an individual contribution covering the seven consultation topics. The contributions assessment report (RAC, IDs 546–555) classified five entries as accepted and five as partially accepted.

ANEEL's **Joint Technical Note 14/2026**, paragraph 203, highlights the contribution on individualized communication. Paragraph 204 uses that reasoning to guide messages according to each customer's profile. The approach appears in paragraph 308, VII and VIII, of the rapporteur's vote.

The acceptance count refers to entries, not individual recommendations. The decision reflects the work of ANEEL's technical teams and Board and the participatory regulatory process.

[**Read the documentary record and references**](./regulatory-record.md) · [Original submission (PDF, Portuguese)](./publications/2026-03-08_CP46-2025_Contribuicao_Tecnica.pdf)

## Ongoing research

The research agenda includes actual demand response, time-band calibration, distributed energy resource integration and flexibility opportunities as the low-voltage retail market opens.

Technical Notes I and II are being integrated into a **policy note under revision**, with participation by **Prof. Dr. Géremi Gilson Dranka**. It has not been submitted or published; the formal author list will be recorded in the final version.

The tariff research also connects to [ongoing work on Brazilian power-system operation and flexibility](https://github.com/engineer-insight/brazil-power-system-flexibility). Technical Note I, pp. 11 and 14, includes an ONS-based residual-load chart and references the work in progress. The related manuscript remains private.

The [electricity-market and retail research area](https://github.com/engineer-insight/brazil-electricity-market) examines the complementary questions of market opening, commercialization and consumer decisions. Together, the three lines connect price signals, customer and network constraints, system flexibility and market design.

[Integrated research portfolio](https://github.com/engineer-insight/engineer-insight/blob/main/research/README.md)

[Methodology](./methodology.md) · [Source data and reference dates](./sources.md) · [Citation guide](./CITATION.md) · [Felipe Figueiró's profile](https://github.com/engineer-insight)

---

## Copyright and permitted use

**Copyright © 2026 Felipe Figueiró. All rights reserved.**

Public access to this repository does not grant permission to reproduce, redistribute, adapt or commercially exploit original materials for which Felipe Figueiró holds the rights without prior written authorization, except as permitted by applicable law, GitHub's Terms of Service or an express license applicable to a specific work. Academic citation with proper attribution is welcome. Third-party materials, public data and co-authored works remain subject to their respective rights and terms.

[Full copyright notice (English and Portuguese)](./COPYRIGHT.md)
