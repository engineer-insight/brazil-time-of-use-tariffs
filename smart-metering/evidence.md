# Smart metering consultation | Evidence guide

[Study](./README.md) / [Português](./evidence.pt-BR.md) / [Assessment table](./rac.md) / [ANEEL records](https://www.gov.br/aneel/pt-br/canais_atendimento/processo-eletronico/pesquisa-publica)

**Consultation 01/2026 / Case 48500.902339/2024-11 / 17 December 2026**

A technical note records arguments and staff recommendations. The assessment workbook (RAC) records how staff classified each entry. The published resolution establishes the binding requirements.

## Phase 1

[Section X, pp. 10–11](../publications/CP01-2026_Fase-1_Felipe_Figueiro.pdf#page=10) lists my nine proposals. Joint Technical Note 2/2026 (SEI 0368790) names me in paragraphs 41, 76, 81, 124 and 141. The other references below trace related subjects and do not imply formal acceptance.

| No. | Proposal | Evidence |
| --- | --- | --- |
| 1 | Distinguish a national core, operational requirements and future functions | Note 2, § 41, p. 8. My classification concerns when to require each function. PRODIST 9.1 identifies system components. |
| 2 | Require four-quadrant active and reactive energy metering | Note 2, §§ 76 and 83, pp. 12–13. Staff linked bidirectional metering to distributed generation. TYR and CEMIG also supported it. PRODIST 16.9.a.i–ii. |
| 3 | Standardize access for customers and authorized third parties while preserving technology choice | Note 2, § 141, p. 22. The open local interface under 16.9.d.vii and data provision under 16.10 serve different purposes. |
| 4 | Protect meters, communications and data management in proportion to risk | Note 2, § 124, p. 20. PRODIST 16.12 through 16.12.3. In phase 2 I specified controls for remote commands and updates. |
| 5 | Match the configured interval to the tariff and service | Submission, pp. 5–7. Note 2, § 84. Note 11, §§ 101 and 106–107. Programmability alone does not determine the interval used. |
| 6 | Align metering with power quality procedures and make indicators comparable across vendors | Submission, pp. 5–6. Note 2, § 81, p. 13. Note 11, § 136. |
| 7 | Publish cost calculations and the incremental cost of each additional feature | Submission, pp. 7 and 11. Check the cost assumptions against the final specification. |
| 8 | Prioritize local net benefits and link mandatory fraud controls to local losses | Submission, pp. 7–8 and 11. Item 16.9.d.vi requires loss prevention mechanisms, including a tamper alarm, without the proposed local trigger. |
| 9 | Allow demand management and flexibility services to evolve | Submission, pp. 8–11. Items 16.11 and 16.13 cover upgrades, integration and vendor dependence. |

ANEEL’s joint impact assessment 1/2025 (SEI 0232801), §§ 41 and 53, discusses pricing, new services and network operations. A name search of Note 7/2026 (SEI 0478227) found no additional mentions.

### What the Brazilian data added

In my [first submission, pp. 7–10](../publications/CP01-2026_Fase-1_Felipe_Figueiro.pdf#page=7), I used October 2025 SAMP/ANEEL data for a subset of B1 and B3, excluding low-income accounts, B2, public services and B4. I reported 73.3 million units and 15.44 TWh that month. Annualizing a single month gives about 2.53 MWh per unit per year. It is an estimate based on one month.

Across 105 distributors, I reported a range of BRL 465–1,572/MWh, a factor of 3.4 between the extremes. This motivated the proposal to test local scenarios. Estimating the return on a fraud prevention feature would also require evidence on recoverable losses, effectiveness and incremental cost.

The comparisons with Chile, Italy and California use estimates with different scopes and reference years. I used them to discuss scale and consumption per customer. Aggregating many small responses remains a hypothesis. Monthly data cannot establish available capacity in a given hour or participation rates.

## Phase 2

In [my second submission, pp. 3–9](../publications/CP01-2026_Fase-2_Felipe_Figueiro.pdf#page=3), I supported sharing functions across components and proposed verifiable requirements over the system’s lifetime. RAC row 599 records agreement on the general approach. The six specific requests had different outcomes.

| Submission and proposed item | Request | Assessment and final wording |
| --- | --- | --- |
| IV.1, pp. 5–6. New 16.9.c.iv | Log time, origin, applied settings and effective period for each programming or parameter change. The data management system could store this audit trail. | I found no separate assessment of this clause among the 14 entries. The published 16.9.c ends at iii. Note 11, § 107, covers billing traceability. Sections 172–173 address other submissions on remote commands. |
| IV.2, p. 6. Item 16.9.d.iii | State technical exceptions for remote disconnection and reconnection and require an explanation. | Rows 170 and 453. Partial acceptance, detailed below. |
| IV.3, pp. 6–7. Items 16.10 to 16.10.3 | Distinguish measured, estimated, substituted, corrected and missing readings. Allow open-format downloads and customer-authorized sharing for a specific purpose, with the option to revoke consent. | Rows 208 and 492. The additional clauses did not enter item 16.10. I supported the 24-hour deadline for these data. Demand response services may need faster access. |
| IV.4, pp. 7–8. Item 16.12.2 | Authenticate and authorize commands, protect credentials and keys, verify update sources and integrity, and log events. | Rows 244 and 519. The controls informed general guidance. ANEEL did not adopt the detailed wording. |
| IV.5, p. 8. New 16.13.3 | Document interfaces, models, profiles and versions. Demonstrate interoperability where recognized assessment schemes exist. | Rows 276 and 553. Staff considered this appropriate. The published item instead assigns responsibility for technology dependence risk to distributors. |
| IV.6, pp. 8–9. New 16.13.4 | Preserve data, metadata, configurations and audit trails needed for operations and billing checks as components change. | Same rows 276 and 553. Staff supported the practice but omitted this clause. The proposal respected applicable retention periods. |

### Where the technical note names me

Joint Technical Note 11/2026 (SEI 0522109) names me in three paragraphs.

| Reference | Issue | RAC rows |
| --- | --- | --- |
| § 130, p. 22 | Flag estimated readings and supply reusable data | 208 and 492. The additional fields were omitted. |
| § 169, pp. 28–29 | Audit commands and remote updates | 244 and 519. Specific controls informed broader guidelines. |
| § 203, p. 36 | Preserve billing records across system replacements | 276 and 553. Staff supported the practice without writing a specific obligation into this resolution. |

The eight references in the body of these two notes and the [14 assessment entries](./rac.md) count different things.

### Safeguards and service continuity

In [sections V and VI, pp. 9–11](../publications/CP01-2026_Fase-2_Felipe_Figueiro.pdf#page=9), I proposed dedicated prepayment safeguards. An external platform can manage balances, but an incorrect balance or communications failure could interrupt service. I proposed alerts, emergency credit, protected hours, alternative top-up channels, safe reconnection and safeguards for vulnerable customers. Rows 334, 359 and 389 show agreement with the approach. Acceptance did not enact each safeguard.

I proposed logging outages during communications failures and retaining each event until transmission. I questioned the quantitative basis for treating 100 events as optimal. Row 422 retained the draft threshold.

Section VII, p. 11, lists eight edits to wording, terminology, references and dates. See rows 17 and 244 for Article 1 and the date of Resolution 964/2021. The workbook does not assign eight separate outcomes to those edits.

### Where the wording changed

The draft in Note 2, Annex I, p. 3, omitted a technical qualification already in [Ministry Order 111/2025, art. 4, § 6, II, as amended by Order 126/2026](https://www.gov.br/mme/pt-br/acesso-a-informacao/legislacao/portarias/2025/portaria-normativa-mme-n-111-2025.pdf#page=4). In [section IV.2, p. 6](../publications/CP01-2026_Fase-2_Felipe_Figueiro.pdf#page=6), I proposed including the condition and requiring distributors to justify exceptions. Note 11, § 68, discusses several participants’ input. RAC rows 170 and 453 record partial acceptance. PRODIST Module 5, item 16.9.d.iii, ties remote disconnection and reconnection to site characteristics. Staff held that distributors already had a duty to justify exceptions.

### Readings and tariffs

Note 11, §§ 101 and 104–107, pp. 17–18, distinguishes measurement intervals, storage capacity and pricing. Resolution 1,189/2026 sets a programmable power integration interval of 5 to 60 minutes and at least four programmable time bands. Billing software can calculate finer schedules when the readings and applicable pricing rules allow it.

At 15-minute intervals, storage must cover at least 37 days of billing data. Resolution 1,175/2026, art. 6, §§ 4 and 6, addresses access to existing data in scope over the past 12 months. Article 22 sets phased deadlines. An analyst still needs to verify that a complete hourly series exists.

## Sources

- [Resolution 1,189/2026, official gazette, 14 December, p. 105](https://pesquisa.in.gov.br/imprensa/jsp/visualiza/index.jsp?data=14/12/2026&jornal=515&pagina=105) and [p. 106](https://pesquisa.in.gov.br/imprensa/jsp/visualiza/index.jsp?data=14/12/2026&jornal=515&pagina=106).
- [ANEEL on Open Energy](https://www.gov.br/aneel/pt-br/assuntos/noticias/2026/aneel-avanca-com-abertura-do-mercado-e-institui-open-energy) and [reproduction of Resolution 1,175/2026](https://atlaspublico.com.br/regulacao/dou/resolucao-normativa-n-1-175-de-27-de-outubro-de-2026-892198).
- [Consultation 46/2025](../regulatory-record.md), case 48500.034060/2025-88. Note 14/2026, §§ 203–204, p. 39. My proposal focused on interpreting the comparison for each customer. The transition’s three comparison cycles serve a different purpose from the 12-month history and 37-day memory capacity.
- [Phase 3](https://www.gov.br/aneel/pt-br/assuntos/noticias/2026/regras-para-medidores-inteligentes-de-energia-eletrica-vao-a-terceira-fase-da-consulta-publica). Cost-benefit analysis, deployment and digital billing.

The phase 1 reading copy corrects the PDF’s title and subject metadata. Its cover and case number identify Consultation 01/2026. All pages remain unchanged. [SHA-256 checksums](./SHA256SUMS)
