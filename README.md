# ![Time-of-use tariffs, demand flexibility and distribution networks in Brazil | Felipe Figueiró](./assets/header-en.svg)

[Português](./README.pt-BR.md) | **English** | [Smart metering](./smart-metering/README.md) | [Publications](./publications/README.md) | [Methodology](./methodology.md) | [Regulatory record](./regulatory-record.md) | [Sources](./sources.md) | [Citation guide](./CITATION.md)

I modelled a switch to Brazil’s time-of-use *Tarifa Branca* (White Tariff) for two commercial load profiles, each using **12,000 kWh a year**. With the original schedules, one business would save **BRL 744** a year and the other would pay **BRL 864 more**. The [simulation in Technical Note I, p. 4](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) traces the difference to when each business uses electricity over the day and across the week.

I began studying tariff choice in 2018. For my [electrical engineering thesis at PUCRS](https://hdl.handle.net/10923/27902), I assessed 12 commercial sites in southern and southeastern Brazil. In 2026, I extended the analysis to examine what happens to the distribution network when many customers shift consumption to the same time.

![Technical Note II, 2026. The tariff analysis compares 499 load profiles across 12 distribution concessions. The network analysis uses 99 representative curves.](./figures/research-overview-en.svg)

## Independent research findings

### 01 | Load profiles determine economic suitability

In [Technical Note II, p. 4](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf), I calculated annual energy and distribution charges (TE + TUSD) under the White and Conventional tariffs. With the original schedules, the White Tariff cost the same or less for **291 of 499 profiles (58.3%)**. Shifting 15% of weekday peak-period energy to off-peak hours raised the count to **387 (77.6%)**.

![Shifting 0%, 5%, 10%, 15% and 20% of peak-period energy put 291, 321, 359, 387 and 419 profiles, respectively, at or below the cost of the Conventional tariff.](./figures/tariff-scenarios-en.svg)

Each profile carries equal weight. The simulations exclude distributed generation, taxes, tariff surcharges and public lighting charges. To estimate how many customers in a retailer’s portfolio would benefit, the retailer needs to know its mix of load profiles and which activities customers can reschedule.

### 02 | Load-restoration duration also matters for networks

In an illustrative circuit, I moved the start time of a 5 kW pump from 6 pm to either noon or 10 pm. Both schedules saved **BRL 11.37 per weekday**. Across the three time windows, the original 35 kW circuit peak fell to **33 kW** with a noon start and rose to **38 kW** with a 10 pm start. [Technical Note I, p. 11](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf)

In [Technical Note II, pp. 6–7](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf), I tested this effect on 99 representative network curves. Shifting 20% of peak-period energy to a two-hour window starting at noon pushed **37 curves** above their original 15-minute peak. Moving that window to the start of the nighttime off-peak period raised the count to **67**. Concentrating the same energy into half an hour raised those counts to **93 and 91**, respectively.

![Curves exceeding their original peak when the new window begins at noon or at the start of nighttime off-peak, respectively. Two hours, 37 and 67. One hour, 62 and 76. Half an hour, 93 and 91.](./figures/network-peak-sensitivity-en.svg)

When scheduling electric vehicle or battery charging, it matters how many devices start at once. Determining whether a particular circuit would overload requires local demand measurements and equipment ratings.

[Methods, assumptions and limitations](./methodology.md)

## Smart metering | Consultation 01/2026

Can a correct monthly total hide enough uncertainty to change the tariff recommendation? In one 300 kWh example, just **5 kWh with missing timestamps** can change the answer. I proposed flagging reading quality and retaining billing records when metering components change.

[Illustrated brief](./publications/CP01-2026_Medicao_Inteligente_BT.pdf) | [Study and example](./smart-metering/README.md) | [Two submissions](./smart-metering/evidence.md) | [14 assessment entries](./smart-metering/rac.md)

## Regulatory participation | Public Consultation 46/2025

In my [submission to Brazil’s electricity regulator, ANEEL, p. 14](./publications/2026-03-08_CP46-2025_Contribuicao_Tecnica.pdf), I proposed using each customer’s metered consumption to show whether switching tariffs would lower their bill, leave it unchanged or increase it.

[Joint Technical Note 14/2026, p. 39](https://canalsolar.com.br/wp-content/uploads/2026/11/nota-aneel-tarifa-hora-certa.pdf#page=39) quotes my proposal in paragraph 203. Paragraph 204 refers back to the customer profile when describing the messages to include on printed bills. ANEEL classified five entries from my submission as accepted and five as partially accepted.

[Assessment of all ten entries and references](./regulatory-record.md) · [Submission summary](./consultation-cp46-2025.md)

## Tarifa Hora Certa | Decision of 11 December 2026

ANEEL approved a phased expansion of time-of-use pricing for low-voltage customers. The general rule for automatic enrolment uses average monthly consumption over the preceding 12 billing months.

| Start date | Average monthly consumption |
| :--- | ---: |
| April 2028 | ≥ 1,800 kWh |
| April 2029 | ≥ 1,000 kWh |
| April 2031 | ≥ 500 kWh |

Before the change, distributors must notify each affected customer and show what they would pay under the new tariff for at least three billing cycles. Separate provisions cover distributed generation and commercial electric vehicle charging.

[ANEEL’s decision and transition rules](https://www.gov.br/aneel/pt-br/assuntos/noticias/2026/entenda-o-que-muda-na-sua-conta-de-energia-com-a-aprovacao-da-tarifa-hora-certa) · [Rapporteur’s opinion](https://www2.aneel.gov.br/aplicacoes/noticias_area/arquivos/6rpe2026-item01-48500.034060-2025-88.pdf)

The simulations above use White Tariff parameters available by **9 December 2026**, two days before the decision. Assessing the impact of the approved rules will require data from the rollout.

## Investment decisions

How much is a battery still worth after a customer reschedules consumption? For 12 commercial profiles with on-site solar generation, I simulated a 2 kW / 8 kWh battery after shifting 15% of peak-period energy. With an upfront investment of BRL 12,000, **2 of 12 profiles** had positive net present value. At BRL 13,200, none did. I considered only tariff arbitrage over 15 years at a real annual discount rate of 6%.

[Financial assumptions](https://github.com/engineer-insight/energy-decision-support/blob/main/cases/techno-economic-models.md) · [Technical Note II, p. 12](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf)

## Publications | Research timeline

| Document date | Publication | Research question |
| :--- | :--- | :--- |
| 24 Jun 2020 | [Electrical engineering thesis, PUCRS](https://hdl.handle.net/10923/27902) | Which of the 12 commercial sites would save under the White Tariff? |
| 8 Mar 2026 | [Submission to Public Consultation 46/2025](./publications/2026-03-08_CP46-2025_Contribuicao_Tecnica.pdf) | How can customers assess the likely impact on their bills? |
| 22 Nov 2026 | [Technical Note I](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) | How much can rescheduling save across 12 B3 commercial profiles? |
| 9 Dec 2026 | [Technical Note II, revision 3](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf) | How do the timing and duration of shifted demand affect network peaks? |

[Full texts in Portuguese](./publications/README.md) · [Data sources and reference dates](./sources.md) · [Citation guide](./CITATION.md)

## Related research

How much of a change in the bill comes from repricing the same consumption, and how much from customers changing their schedules? The answer matters to [electricity retailers designing new offers](https://github.com/engineer-insight/brazil-electricity-market/blob/main/README.md) and to [researchers assessing power system flexibility](https://github.com/engineer-insight/brazil-power-system-flexibility/blob/main/README.md).

[Projects](https://github.com/engineer-insight/energy-decision-support/blob/main/README.md) · [Applied research](https://github.com/engineer-insight/engineer-insight/blob/main/research/README.md) · [Regulatory submissions](https://github.com/engineer-insight/engineer-insight/blob/main/regulatory/README.md) · [Felipe Figueiró](https://github.com/engineer-insight) · [ORCID](https://orcid.org/0009-0004-5838-2555)

---

## Copyright and permitted use

**Copyright © 2026 Felipe Figueiró. All rights reserved.** Academic citation with attribution is welcome.
[Copyright and permitted use](./COPYRIGHT.md).
