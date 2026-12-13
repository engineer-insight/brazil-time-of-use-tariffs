# Tarifas horárias e flexibilidade do consumo no Brasil

**Felipe Figueiró** · Pesquisa aplicada em engenharia elétrica · 2018–presente

[English](./README.md) · [Felipe Figueiró](https://github.com/engineer-insight) · [Metodologia](./methodology.pt-BR.md) · [Fontes](./sources.md)

A escolha tarifária depende da curva de carga de cada consumidor. Há situações em que a mudança de modalidade já reduz a conta, enquanto outras exigem alterações de rotina ou continuam desfavoráveis. Para a rede, o resultado também depende de quando e como o consumo é transferido.

Investigo esse tema sistematicamente desde 2018. A pesquisa começou com aplicações em unidades comerciais e passou a incorporar geração distribuída, baterias, tipologias de redes e diferentes formas de resposta da demanda.

## Evolução da pesquisa

| Período | Trabalho | Escopo |
| --- | --- | --- |
| **2018** | Início dos estudos sistemáticos | Curvas de carga e otimização tarifária de consumidores de baixa tensão. |
| **2020** | [TCC de Engenharia Elétrica, PUCRS](https://hdl.handle.net/10923/27902) | 12 unidades comerciais de seis ramos, atendidas por pelo menos seis distribuidoras. Quatro unidades apresentaram resultado favorável à Tarifa Branca. |
| **Mar. 2026** | [Contribuição à CP 46/2025 da ANEEL](./consultation-cp46-2025.pt-BR.md) | Propostas sobre aderência tarifária, proteção na transição, três ciclos informativos e resposta efetiva do consumidor. |
| **Nov. 2026** | [NT Conjunta nº 14/2026 da ANEEL](./regulatory-record.pt-BR.md) | Referências nominais à contribuição nos itens 127, 146 e 203, antes das duas notas independentes. |
| **Nov. 2026** | [*Tarifa Hora Certa e flexibilidade na baixa tensão* · Nota Técnica I (22/11)](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) | 12 perfis comerciais B3 da Energisa Minas Rio. Escolha tarifária, deslocamento de consumo, GD, baterias e efeitos em um circuito ilustrativo. |
| **Dez. 2026** | [*Hora Certa e participação da baixa tensão* · Nota Técnica II, rev. 3](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf) | 499 perfis em 12 concessões e 99 redes-tipo. Simulações de faturamento e sensibilidade das máximas à reposição de energia. |
| **Em revisão** | *Policy note* sobre tarifação horária na baixa tensão | Consolidação das Notas Técnicas I e II e do contexto técnico-regulatório, em trabalho desenvolvido com participação do Prof. Dr. Géremi Gilson Dranka. |

[TCC na PUCRS](https://hdl.handle.net/10923/27902) · [Contribuição à CP 46/2025](./consultation-cp46-2025.pt-BR.md) · [Referências](./CITATION.md)

## O que mostram as simulações de 2026

Na Nota II, refaturei **499 perfis de consumidores** na Convencional e na Branca, primeiro mantendo o horário original de consumo e depois deslocando parte da energia utilizada na ponta. O consumo anual de cada perfil foi mantido.

![Número de perfis com custo anual de TE e TUSD igual ou inferior ao da Convencional após deslocar 0%, 5%, 10%, 15% ou 20% da energia de ponta dos dias úteis.](./figures/tariff-scenarios-pt.svg)

| Energia da ponta deslocada | Perfis com custo igual ou inferior à Convencional |
| --- | ---: |
| 0% | 291 de 499 |
| 5% | 321 de 499 |
| 10% | 359 de 499 |
| 15% | 387 de 499 |
| 20% | 419 de 499 |

Com a rotina original, **291 perfis** apresentaram custo de TE e TUSD igual ou inferior ao da Convencional. Com deslocamento de 15% da energia da ponta, passaram a ser **387**. São perfis representativos com pesos iguais, sob preços da Tarifa Branca, sem geração própria no cenário principal e antes de tributos e bandeiras.

### Economia na conta e efeito sobre a rede

O mesmo deslocamento de energia pode produzir resultados diferentes na rede. No ensaio com **99 redes-tipo**, transferir 20% da energia da ponta para uma janela de duas horas levou **37 curvas** a superar sua máxima original quando a reposição ocorreu entre 12h e 14h. No início do fora de ponta noturno, foram **67**.

Ao concentrar essa energia em apenas 30 minutos, as contagens passaram a **93** e **91**, respectivamente. A duração da reposição altera tanto quanto o horário escolhido.

![Redes-tipo acima da máxima original após deslocar 20% da energia da ponta, conforme janelas de reposição de duas horas, uma hora e 30 minutos. Nota Técnica II (2026).](./figures/network-peak-sensitivity-pt.svg)

A Nota I apresenta um exemplo mais direto. Uma bomba deslocada da ponta para o meio-dia ou para a noite gera a mesma economia de R$ 11,37 por dia útil, mas a máxima do circuito ilustrativo fica em **33 kW ao meio-dia** e **38 kW à noite**, ante **35 kW** na operação original.

### Conexão com a pesquisa sobre o SIN

A [Nota Técnica I (páginas 11 e 14)](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) inclui um gráfico elaborado com dados do ONS sobre a evolução da carga residual do SIN entre 15h e 19h. O próprio documento registra a ligação dessa análise com um manuscrito acadêmico em desenvolvimento. É uma conexão já publicada entre a tarifação horária na baixa tensão e o estudo da operação do sistema.

[Pesquisa em andamento sobre operação e flexibilidade do SIN](https://github.com/engineer-insight/engineer-insight/blob/main/research/sin-operational-regimes/README.pt-BR.md).

## Pesquisa e contribuição regulatória

A contribuição à [CP 46/2025](./consultation-cp46-2025.pt-BR.md), apresentada em março de 2026, antecipou a discussão sobre adequação econômica por perfil de consumo, informação individual e medição de resposta. Em novembro, a ANEEL registrou a participação nos itens **127, 146 e 203** da sua Nota Técnica Conjunta nº 14/2026. O item 203 reproduz parte da proposta de diagnóstico individual. A decisão de dezembro incorporou contas informativas por pelo menos três ciclos, entre outros mecanismos da transição.

[Consultar o registro documental e os trechos da ANEEL](./regulatory-record.pt-BR.md)

## Aplicações

Os resultados reforçam a importância de comparar tarifas usando o perfil real de consumo e de testar quais cargas podem mudar de horário sem afetar a operação. Para as distribuidoras, a análise precisa considerar simultaneidade, duração e condições locais da rede. Na modernização tarifária, informações individualizadas e medição da resposta permitem acompanhar esses efeitos.

As Notas I e II foram concluídas antes da aprovação da Tarifa Hora Certa em **11 de dezembro de 2026**. Suas simulações utilizam os preços da Branca e as hipóteses regulatórias examinadas em cada data, servindo como referência para análise, não como recálculo das regras finais.

## Continuidade da pesquisa

Uma *policy note* está em desenvolvimento e revisão com participação do **Prof. Dr. Géremi Gilson Dranka**. O documento consolida as análises das Notas Técnicas I e II e seu contexto técnico-regulatório em uma publicação integrada, em preparação para envio. As notas originais permanecem disponíveis como registro das etapas anteriores. A *policy note* ainda não foi submetida nem publicada; a definição formal de autoria e a versão final serão registradas quando concluídas.

## Trabalhos completos

- [TCC de Engenharia Elétrica, PUCRS (2020)](https://hdl.handle.net/10923/27902)
- [Contribuição técnica à CP 46/2025, março de 2026](./publications/2026-03-08_CP46-2025_Contribuicao_Tecnica.pdf)
- [Nota Técnica I, versão de 22 de novembro de 2026](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf)
- [Nota Técnica II, revisão 3, 9 de dezembro de 2026](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf)

[Publicações e versões](./publications/README.md) · [Como citar](./CITATION.md)

## Material de pesquisa

[Metodologia e premissas](./methodology.pt-BR.md) · [Bases e datas de referência](./sources.md) · [Participação regulatória](./regulatory-record.pt-BR.md) · [Como citar](./CITATION.md)
