# ![Tarifas horárias, flexibilidade e redes de distribuição | Felipe Figueiró](./assets/header-pt.svg)

**Português** | [English](./README.md) | [Medição inteligente](./smart-metering/README.pt-BR.md) | [Publicações](./publications/README.md) | [Metodologia](./methodology.pt-BR.md) | [Participação regulatória](./regulatory-record.pt-BR.md) | [Fontes](./sources.md) | [Como citar](./CITATION.md)

Simulei a mudança para a Tarifa Branca em dois perfis comerciais com o mesmo consumo de **12 mil kWh por ano**. Sem mudar a rotina, um economizaria **R$ 744** por ano. O outro pagaria **R$ 864 a mais**. A diferença vem de como cada estabelecimento distribui o consumo ao longo do dia e da semana. [Nota Técnica I, p. 4](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf)

Comecei a estudar a escolha tarifária em 2018. No [TCC da PUCRS](https://hdl.handle.net/10923/27902), avaliei 12 unidades comerciais no Sul e no Sudeste. Em 2026, ampliei a análise para investigar também o que acontece com a rede quando vários consumidores transferem o consumo para o mesmo horário.

![Nota Técnica II de 2026. A análise tarifária compara 499 perfis em 12 concessões. O estudo de potência usa 99 redes-tipo.](./figures/research-overview-pt.svg)

## Resultados da pesquisa independente

### 01 | O perfil de consumo determina a aderência econômica

Na [Nota Técnica II, p. 4](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf), calculei o custo anual de energia e uso da rede (TE + TUSD) nas tarifas Branca e Convencional. Com os horários originais, a Branca custou o mesmo ou menos em **291 dos 499 perfis (58,3%)**. Ao transferir 15% da energia da ponta dos dias úteis para o período fora de ponta, esse número chegou a **387 (77,6%)**.

![Com deslocamento de 0%, 5%, 10%, 15% e 20% da energia de ponta, 291, 321, 359, 387 e 419 perfis, respectivamente, tiveram custo igual ou menor na Branca.](./figures/tariff-scenarios-pt.svg)

Cada curva tem o mesmo peso. Os percentuais descrevem os perfis simulados, sem micro ou minigeração distribuída, tributos, bandeiras ou iluminação pública. Para estimar quantos clientes de uma carteira se beneficiariam, é preciso conhecer a composição da carteira e quais cargas admitem mudança de horário.

### 02 | A duração da reposição também importa para a rede

Em um circuito ilustrativo, mudei o acionamento de uma bomba de 5 kW das 18h para o meio-dia ou para as 22h. A economia foi de **R$ 11,37 por dia útil** nos dois casos. Nas janelas analisadas, a máxima do circuito caiu de 35 para **33 kW** com a partida ao meio-dia. Com a partida às 22h, subiu para **38 kW**. [Nota Técnica I, p. 11](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf)

Na [Nota Técnica II, pp. 6–7](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf), testei esse efeito em 99 redes-tipo. Ao transferir 20% da energia da ponta para duas horas a partir do meio-dia, **37 curvas** superaram a máxima original de 15 minutos. No início do fora de ponta noturno, foram **67**. Concentrar a mesma energia em meia hora elevou as contagens para **93 e 91**, respectivamente.

![Curvas acima da máxima original ao meio-dia e no início do fora de ponta noturno. Em duas horas, 37 e 67. Em uma hora, 62 e 76. Em meia hora, 93 e 91.](./figures/network-peak-sensitivity-pt.svg)

Para programar a recarga de veículos ou baterias, interessa saber quantos equipamentos vão ligar ao mesmo tempo. Verificar uma sobrecarga exige conhecer a demanda e os limites dos equipamentos do circuito real.

[Metodologia, premissas e limites](./methodology.pt-BR.md)

## Medição inteligente | CP 01/2026

Na comparação tarifária, o que acontece se o consumo total estiver correto, mas faltar o horário de parte das leituras? Em um exemplo com 300 kWh por mês, **5 kWh sem horário identificado** bastam para mudar a recomendação. Na CP 01/2026, propus indicar a qualidade das leituras e preservar o histórico na troca de componentes.

[Síntese em PDF](./publications/CP01-2026_Medicao_Inteligente_BT.pdf) | [Estudo e simulação](./smart-metering/README.pt-BR.md) | [Duas fases da consulta](./smart-metering/evidence.pt-BR.md) | [14 avaliações da ANEEL](./smart-metering/rac.pt-BR.md)

## Participação regulatória | CP 46/2025

Na [contribuição à ANEEL, p. 14](./publications/2026-03-08_CP46-2025_Contribuicao_Tecnica.pdf), propus que o consumidor pudesse verificar, com base no próprio consumo medido, se a mudança de tarifa traria economia, manteria o custo ou encareceria a conta.

A [Nota Técnica Conjunta nº 14/2026, p. 39](https://canalsolar.com.br/wp-content/uploads/2026/11/nota-aneel-tarifa-hora-certa.pdf#page=39) cita minha proposta no § 203. No § 204, a equipe técnica retoma o perfil de consumo ao orientar as mensagens na fatura impressa. No relatório de análise da consulta, a ANEEL classificou cinco registros da minha contribuição como aceitos e cinco como parcialmente aceitos.

[Análise dos dez registros e referências](./regulatory-record.pt-BR.md) · [Propostas apresentadas](./consultation-cp46-2025.pt-BR.md)

## Tarifa Hora Certa | Decisão de 11 de dezembro de 2026

A ANEEL aprovou a ampliação da tarifa horária na baixa tensão. A regra geral considera a média dos últimos 12 meses de faturamento e prevê três etapas de enquadramento automático.

| Início da etapa | Consumo médio mensal |
| :--- | ---: |
| Abril de 2028 | ≥ 1.800 kWh |
| Abril de 2029 | ≥ 1.000 kWh |
| Abril de 2031 | ≥ 500 kWh |

Antes da mudança, a distribuidora deve notificar cada consumidor abrangido e informar por pelo menos três ciclos quanto ele pagaria na nova modalidade. Há regras específicas para geração distribuída e recarga comercial de veículos elétricos.

[Decisão da ANEEL e regras de transição](https://www.gov.br/aneel/pt-br/assuntos/noticias/2026/entenda-o-que-muda-na-sua-conta-de-energia-com-a-aprovacao-da-tarifa-hora-certa) · [Voto da relatora](https://www2.aneel.gov.br/aplicacoes/noticias_area/arquivos/6rpe2026-item01-48500.034060-2025-88.pdf)

As simulações acima usam os parâmetros da Tarifa Branca disponíveis até **9 de dezembro de 2026**, dois dias antes da decisão. Os efeitos das regras aprovadas terão de ser avaliados com dados de implantação.

## Aplicação em decisões de investimento

Quanto ainda vale investir em uma bateria depois de ajustar a rotina de consumo? Em 12 perfis comerciais com geração solar, simulei uma bateria de 2 kW / 8 kWh após transferir 15% da energia de ponta. A R$ 12 mil, o valor presente líquido foi positivo em **2 de 12 perfis**. A R$ 13,2 mil, em nenhum. Considerei apenas arbitragem tarifária, com horizonte de 15 anos e taxa real de desconto de 6% ao ano.

[Ensaio financeiro e premissas](https://github.com/engineer-insight/energy-decision-support/blob/main/cases/techno-economic-models.pt-BR.md) · [Nota Técnica II, p. 12](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf)

## Publicações | Evolução da pesquisa

| Data do documento | Trabalho | Questão estudada |
| :--- | :--- | :--- |
| 24 jun 2020 | [TCC de Engenharia Elétrica, PUCRS](https://hdl.handle.net/10923/27902) | Em quais das 12 unidades comerciais a Tarifa Branca reduziria o custo? |
| 8 mar 2026 | [Contribuição à CP 46/2025](./publications/2026-03-08_CP46-2025_Contribuicao_Tecnica.pdf) | Como informar o consumidor sobre o impacto esperado na conta? |
| 22 nov 2026 | [Nota Técnica I](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) | Quanto se economiza ao mudar a rotina em 12 perfis comerciais B3? |
| 9 dez 2026 | [Nota Técnica II, revisão 3](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf) | Como o horário e a duração da reposição afetam a demanda máxima? |

[Publicações em PDF](./publications/README.md) · [Bases e datas de referência](./sources.md) · [Como citar](./CITATION.md)

## Continuidade da pesquisa

A próxima questão é quanto da variação na conta resulta da mudança de preço e quanto vem de uma mudança efetiva nos horários de consumo. A resposta interessa a quem [estrutura ofertas no varejo](https://github.com/engineer-insight/brazil-electricity-market/blob/main/README.pt-BR.md) e a quem [estuda a flexibilidade do sistema elétrico](https://github.com/engineer-insight/brazil-power-system-flexibility/blob/main/README.pt-BR.md).

[Projetos](https://github.com/engineer-insight/energy-decision-support/blob/main/README.pt-BR.md) · [Pesquisa aplicada](https://github.com/engineer-insight/engineer-insight/blob/main/research/README.pt-BR.md) · [Contribuições regulatórias](https://github.com/engineer-insight/engineer-insight/blob/main/regulatory/README.pt-BR.md) · [Felipe Figueiró](https://github.com/engineer-insight) · [ORCID](https://orcid.org/0009-0004-5838-2555)

---

## Direitos autorais e condições de uso

**Copyright © 2026 Felipe Figueiró. Todos os direitos reservados.** Citações acadêmicas com atribuição são bem-vindas.
[Direitos autorais e condições de uso](./COPYRIGHT.md).
