[![Smart metering in Brazil. From load profiles to new retail offers. Felipe Figueiró, ANEEL Consultation 01/2026.](./brief-en.png)](../publications/CP01-2026_Medicao_Inteligente_BT.pdf)

**[Read the 8-page brief in Portuguese](../publications/CP01-2026_Medicao_Inteligente_BT.pdf)** | [My submissions](./evidence.md) | [ANEEL’s assessment](./rac.md) | [Tariff research](../README.md) | [Português](./README.pt-BR.md)

## When does switching tariffs pay off?

Two customers each use **300 kWh per month**. At the illustrative prices used here, both pay BRL 270 on a flat rate. With time-of-use pricing, one saves **BRL 36** and the other pays **BRL 58.50 more**. Between 6 pm and midnight, the first customer uses 20% of their monthly energy and the second uses 55%.

In [Consultation 46/2025](../regulatory-record.md), I proposed showing customers how much they would have paid under another tariff with their usual consumption pattern. In Consultation 01/2026, I proposed that customers be able to identify when they used electricity and download their readings to compare offers.

![Customer A uses 60 kWh in the higher-price window and pays BRL 234. Customer B uses 165 kWh and pays BRL 328.50. The two tariffs break even at 100 kWh in that window.](./price-window-en.svg)

Shifting 40 kWh to cheaper hours would cut B’s bill by BRL 36, still leaving B **BRL 22.50 above the flat rate**. Breaking even requires shifting 65 kWh per month. Before recommending a switch, I would check which loads the customer can actually reschedule.

### When 5 kWh can change the recommendation

Now consider a third customer. The monthly total is still 300 kWh, but only 295 kWh have a known time of use. Of those, 98 kWh fall in the higher-price window. Depending on when the remaining 5 kWh were used, the customer could save BRL 1.80 or pay up to BRL 2.70 more. I would recover the missing readings before recommending a switch.

*Illustrative prices in BRL/kWh. Flat rate 0.90, time-of-use rate 1.50 from 6 pm to midnight and 0.60 at other times. Energy only, excluding on-site generation, taxes and other charges. This two-rate example is separate from Brazil’s regulated White Tariff and Tarifa Hora Certa.* [Reproduce the results](./example.py)

## My contributions to Consultation 01/2026

**[Phase 1, 12 pages](../publications/CP01-2026_Fase-1_Felipe_Figueiro.pdf)** | **[Phase 2, 13 pages](../publications/CP01-2026_Fase-2_Felipe_Figueiro.pdf)** | [Nine proposals and six priority amendments](./evidence.md)

[Section VII of my first submission, p. 6](../publications/CP01-2026_Fase-1_Felipe_Figueiro.pdf#page=6) links smart metering to retail competition. In phase 2 I proposed enabling customers to download readings, identify their source and authorize service providers to use them.

A retailer designing an EV charging offer needs to estimate how much demand customers can shift before departure. A distributor also needs to know what happens on a feeder when many customers start charging at the same time.

### What the regulator decided

ANEEL Resolution 1,189/2026 sets minimum requirements for smart metering systems for Group B customers where procurement or contracting began on or after 14 December 2026. Systems must support at least four programmable time bands. ANEEL staff explained that billing software can use interval readings for finer pricing schedules. Metering capability alone does not establish a tariff.

| Issue | What I proposed | Outcome |
| --- | --- | --- |
| Distributed generation | I advocated four-quadrant metering. TYR and CEMIG also supported it. | Note 2, §§ 76 and 83, records this agreement and explains why both flow directions matter. Item 16.9.a.i–ii requires metering and recording active and reactive energy in both directions. |
| Access | Identify timestamps, flow direction and reading quality. | ANEEL kept a 24-hour deadline after collection and recording for the data specified in item 16.10. It omitted the additional fields. |
| Continuity | Retain billing records when replacing system components. | Staff supported the practice but left the specific requirement out of the resolution. |
| Remote services | Include the Ministry’s existing technical qualification for disconnection and reconnection. | Partially accepted. The final rule accounts for site characteristics. Staff considered that distributors already had a duty to justify exceptions. |
| Prepayment | Apply features specific to prepayment only to participating customers. | Rows 334, 359 and 389 record agreement with the approach. The safeguards I proposed for participating customers would require separate rules. |

[Evidence and technical notes](./evidence.md) / [All 14 assessment entries](./rac.md)

### Which records must survive a change of platform?

If a customer disputes a bill, which settings applied on that date? In my [second submission, pp. 5–6 and 8–9](../publications/CP01-2026_Fase-2_Felipe_Figueiro.pdf#page=5), I proposed logging the source and effective period of each change and keeping the records needed to check the bill after switching providers.

The final item 16.13.3 assigns distributors responsibility for managing technology dependence. My proposed item carried the same number but covered interface documentation and evidence of interoperability. ANEEL considered that request alongside historical data retention in rows 276 and 553. The final text omitted those specific requirements.

## Related studies on prices and network demand

In [Technical Note II, p. 4](../publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf#page=4), I tested 499 profiles across 12 distribution areas. The White Tariff cost the same or less than the Conventional Tariff for 291 profiles. Moving 15% of weekday peak-period energy to off-peak hours raised the count to 387. Each profile carries equal weight. The results describe these scenarios and cannot predict national uptake.

For a distributor, it also matters when demand returns. In [Technical Note I, p. 11](../publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf#page=11), starting a pump at noon or 10 pm saved the same BRL 11.37 per weekday. Across the simulated windows the circuit peak moved from 35 kW to 33 kW at noon or 38 kW at 10 pm. [Tests on 99 representative network curves](../publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf#page=6)

Both studies predate the 11 December 2026 decision on Tarifa Hora Certa. [Methods and limitations](../methodology.md) / [Tariff research](../README.md)

## What does a nationwide requirement cost?

In my [first submission, pp. 7–11](../publications/CP01-2026_Fase-1_Felipe_Figueiro.pdf#page=7), I asked for a cost breakdown for each additional requirement, including communications, integration, security and operations. I proposed linking mandatory fraud controls to local non-technical loss levels. Item 16.9.d.vi kept loss prevention mechanisms, including a tamper alarm, in the common minimum requirements.

I compared Brazilian low-voltage customers with those in Chile, Italy and California. The size of the customer base prompted a question about the combined effect of many small adjustments. Quantifying that potential requires evidence on participation, timing and where customers connect to the network. [Scope and limitations](./evidence.md)

## Evaluating deployment

[Phase 3](https://www.gov.br/aneel/pt-br/assuntos/noticias/2026/regras-para-medidores-inteligentes-de-energia-eletrica-vao-a-terceira-fase-da-consulta-publica) covers cost-benefit analysis, deployment plans and digital billing. ANEEL announced a deadline of 12 February 2027. I would assess customer savings separately from the costs that each distribution circuit can avoid. This record covers my first two submissions.

[Sources](./evidence.md) / [Citation guide](../CITATION.md) / [Copyright](../COPYRIGHT.md)
