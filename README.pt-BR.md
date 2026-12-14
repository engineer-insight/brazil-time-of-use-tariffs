# Tarifas horárias, flexibilidade do consumo e redes de distribuição

**Felipe Figueiró** · Pesquisa aplicada em engenharia elétrica · 2018–presente

[English](./README.md) · [Documentos completos](./publications/README.md) · [Metodologia](./methodology.pt-BR.md) · [Fontes](./sources.md) · [Perfil](https://github.com/engineer-insight)

Como a estrutura tarifária altera a conta dos consumidores e em que condições a mudança dos horários de consumo também beneficia a rede? Essa questão orienta meus estudos sobre curvas de carga e tarifas desde 2018.

A pesquisa reúne aplicações comerciais, avaliação de perfis representativos da baixa tensão, simulações de flexibilidade e participação no processo de modernização tarifária da ANEEL.

## Publicações e evolução da pesquisa

| Período | Documento | Escopo |
| --- | --- | --- |
| **2020** | [TCC de Engenharia Elétrica, PUCRS](https://hdl.handle.net/10923/27902) | Otimização tarifária em 12 unidades comerciais multisite; quatro apresentaram resultado favorável à Tarifa Branca. |
| **Mar. 2026** | [Contribuição à CP 46/2025 da ANEEL](./publications/2026-03-08_CP46-2025_Contribuicao_Tecnica.pdf) | Aderência das curvas, comunicação, acompanhamento da resposta do consumo e transição tarifária. |
| **Nov. 2026** | [Nota Técnica I — Tarifa Hora Certa e flexibilidade na baixa tensão](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) | 12 perfis B3, cenários com armazenamento e deslocamento de carga, efeitos em circuito ilustrativo. |
| **Dez. 2026** | [Nota Técnica II — Hora Certa e participação da baixa tensão, revisão 3](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf) | 499 perfis em 12 concessões e 99 redes-tipo, com cenários tarifários e de reposição da energia. |
| **Em revisão** | *Policy note* | Integração das Notas I e II e de seu contexto técnico-regulatório em trabalho com participação do Prof. Dr. Géremi Gilson Dranka. |

Os PDFs das três contribuições técnicas de 2026 estão disponíveis na pasta [publications](./publications/README.md). A Nota I aqui disponibilizada é a edição de **22/11/2026**; existe revisão posterior datada de **25/11/2026**, não anexada a este repositório.

## Resultados dos estudos de 2026

### Escolha tarifária e perfil de consumo

Na Nota II, comparei **499 perfis representativos**, com pesos iguais, considerando custos anuais de TE e TUSD sob as modalidades Convencional e Branca. Sem mudança de horário, **291 perfis** apresentaram custo igual ou inferior ao da Convencional. Ao simular o deslocamento de **15% da energia da ponta dos dias úteis**, esse total passou a **387**.

![Quantidade de perfis com custo anual de TE e TUSD igual ou inferior à Convencional, conforme cenários de deslocamento de 0% a 20% da energia da ponta.](./figures/tariff-scenarios-pt.svg)

A comparação considera as tipologias selecionadas, sem geração própria no cenário principal e antes de tributos e bandeiras. Os resultados não representam a proporção observada de consumidores de toda a baixa tensão.

### Efeito do deslocamento sobre a rede

O horário de reposição da energia e a duração dessa reposição alteram as máximas simuladas. Entre as **99 redes-tipo**, o deslocamento de 20% da energia da ponta para uma janela de duas horas produziu máximas acima da original em **37 curvas** com reposição entre 12h e 14h e em **67 curvas** na primeira janela noturna fora de ponta.

Concentrando a reposição em 30 minutos, as contagens passaram a **93 e 91 curvas**, respectivamente.

![Contagem de redes-tipo acima da máxima original em diferentes horários e durações de reposição de energia.](./figures/network-peak-sensitivity-pt.svg)

São resultados de sensibilidade das curvas representativas, não constatações de sobrecarga em alimentadores reais. A [Nota Técnica I](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) também apresenta um exemplo com bomba: a mesma economia tarifária simulada pode acompanhar máximas diferentes conforme o horário escolhido.

## Participação regulatória

Em março de 2026, apresentei [contribuição individual à CP 46/2025](./consultation-cp46-2025.pt-BR.md). A **NT Conjunta nº 14/2026 da ANEEL** registra essa contribuição nos itens **127, 146 e 203**, relacionados à resposta da demanda, comunicação e informações individualizadas ao consumidor.

A aprovação da Tarifa Hora Certa ocorreu em **11/12/2026**, depois da conclusão das duas notas independentes. As simulações publicadas usam os parâmetros tarifários e as premissas correspondentes aos seus cortes de análise, e não um recálculo das regras finais.

[Registro da participação e referências da ANEEL](./regulatory-record.pt-BR.md)

## Continuidade da investigação

As Notas I e II estão sendo integradas em uma **policy note em revisão**, com participação do **Prof. Dr. Géremi Gilson Dranka**. O trabalho organiza as análises anteriores e seu contexto técnico-regulatório para envio. **Ainda não foi submetido ou publicado**, e a definição formal de autoria será registrada na versão final.

A pesquisa tarifária também se conecta aos estudos sobre a operação do SIN. A [Nota I, páginas 11 e 14](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf), inclui um gráfico da evolução da carga residual baseado em dados do ONS e referência a trabalho acadêmico em desenvolvimento. O manuscrito relacionado permanece reservado.

[Pesquisa em andamento sobre o SIN](https://github.com/engineer-insight/engineer-insight/blob/main/research/sin-operational-regimes/README.pt-BR.md)

## Documentação

[Publicações e versões](./publications/README.md) · [Metodologia e premissas](./methodology.pt-BR.md) · [Bases e datas de referência](./sources.md) · [Como citar](./CITATION.md)

---

## Direitos autorais e condições de uso

**Copyright © 2026 Felipe Figueiró. Todos os direitos reservados.**

O acesso público a este repositório não concede autorização para reproduzir, redistribuir, adaptar ou explorar comercialmente os materiais originais cujos direitos pertençam a Felipe Figueiró sem autorização prévia e por escrito, ressalvados os usos permitidos pela legislação aplicável, pelos Termos de Serviço do GitHub ou por licença expressa aplicável a determinada obra. Citações acadêmicas com a devida atribuição são bem-vindas. Materiais de terceiros, dados públicos e obras em coautoria permanecem sujeitos aos respectivos direitos e condições.

[Aviso completo de direitos autorais (português e inglês)](./COPYRIGHT.md)
