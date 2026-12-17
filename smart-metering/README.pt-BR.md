[![Medição inteligente na baixa tensão. Do perfil de consumo a novos produtos. Felipe Figueiró, CP ANEEL 01/2026.](./brief-pt.png)](../publications/CP01-2026_Medicao_Inteligente_BT.pdf)

**[Ler o PDF de 8 páginas](../publications/CP01-2026_Medicao_Inteligente_BT.pdf)** | [Minhas contribuições](./evidence.pt-BR.md) | [Avaliação da ANEEL](./rac.pt-BR.md) | [Tarifas horárias](../README.pt-BR.md) | [English](./README.md)

## Quando vale a pena mudar de tarifa?

Dois clientes consomem **300 kWh por mês**. Na simulação com preços fictícios, ambos pagam R$ 270 na tarifa uniforme. Com preços por horário, um economiza **R$ 36** e o outro paga **R$ 58,50 a mais**. Entre 18h e meia-noite, o primeiro usa 20% da energia do mês e o segundo, 55%.

Na [CP 46/2025](../regulatory-record.pt-BR.md), propus mostrar ao consumidor quanto ele teria pago em outra tarifa mantendo a própria rotina. Na CP 01/2026, defendi que o consumidor pudesse identificar os horários de consumo e baixar esses dados para comparar ofertas.

![Custo mensal em relação à tarifa uniforme. O perfil A consome 60 kWh no período caro e paga R$ 234. O perfil B consome 165 kWh nesse período e paga R$ 328,50. O equilíbrio ocorre em 100 kWh.](./price-window-pt.svg)

No perfil B, transferir 40 kWh para o período barato reduz o gasto em R$ 36. O consumidor ainda pagaria R$ 22,50 a mais do que na tarifa uniforme. Para empatar, teria de deslocar **65 kWh por mês**. Antes de recomendar uma oferta, eu verificaria quais equipamentos podem de fato mudar de horário.

### Quando 5 kWh mudam a recomendação

Agora considere uma terceira unidade. O total mensal também fecha em 300 kWh, mas só 295 kWh têm horário conhecido. Desses, 98 kWh estão no período caro. Dependendo de quando ocorreram os 5 kWh restantes, o resultado varia de **R$ 1,80 de economia a R$ 2,70 de acréscimo**. Nessa situação, eu pediria os registros faltantes antes de indicar a troca.

*Exemplo didático. Preços fictícios de R$ 0,90/kWh na tarifa uniforme, R$ 1,50/kWh das 18h às 24h e R$ 0,60/kWh nas demais horas. O cálculo considera apenas o consumo de energia, sem geração própria, encargos adicionais ou tributos. As duas faixas não reproduzem a Tarifa Branca nem a Tarifa Hora Certa.* [Reproduzir as contas](./example.py)

## Minhas contribuições à CP 01/2026

**[1ª fase, 12 páginas](../publications/CP01-2026_Fase-1_Felipe_Figueiro.pdf)** | **[2ª fase, 13 páginas](../publications/CP01-2026_Fase-2_Felipe_Figueiro.pdf)** | [Nove propostas e seis alterações prioritárias](./evidence.pt-BR.md)

A [seção VII da primeira contribuição, p. 6](../publications/CP01-2026_Fase-1_Felipe_Figueiro.pdf#page=6) relaciona a medição à abertura da baixa tensão. Na segunda fase, propus que o consumidor pudesse baixar a série, identificar a origem das leituras e autorizar o uso dos dados por um prestador de sua escolha.

Para avaliar uma oferta de recarga de veículos, a comercializadora precisa estimar quanto do consumo o cliente consegue deslocar até o horário de saída. Para a distribuidora, interessa saber o que acontece no circuito se muitos clientes começarem a carregar ao mesmo tempo.

### O que a ANEEL analisou

A REN 1.189/2026 estabeleceu requisitos mínimos para sistemas inteligentes do grupo B cujos processos de aquisição ou contratação começaram a partir de 14/12/2026. O sistema deve permitir pelo menos quatro postos tarifários programáveis. A área técnica explicou que o faturamento pode calcular estruturas mais detalhadas a partir dos registros por intervalo. Essa capacidade, sozinha, não cria uma tarifa.

| Tema | Minha participação | Desfecho |
| --- | --- | --- |
| Geração distribuída | Defendi a medição em quatro quadrantes. TYR e CEMIG também apoiaram a proposta. | A NT 2, §§ 76 e 83, registra a convergência e explica a necessidade de contabilizar os dois sentidos do fluxo. O item 16.9.a.i–ii exige medir e registrar energia ativa e reativa consumida e injetada. |
| Dados de consumo | Propus indicar horário, sentido do fluxo e qualidade da leitura. | A ANEEL manteve o prazo de 24 horas após coleta e registro para os dados previstos no item 16.10. Os campos adicionais ficaram fora da redação. |
| Histórico | Propus preservar as informações necessárias ao faturamento quando um componente for substituído. | A área técnica considerou a proposta pertinente. A REN não incorporou essa obrigação expressa. |
| Corte e religamento | Pedi que a minuta explicitasse uma ressalva técnica já prevista pelo MME. | Acolhimento parcial. A redação final considera as características da unidade. A ANEEL entendeu que a distribuidora já devia justificar exceções. |
| Pré-pagamento | Defendi que os requisitos exclusivos da modalidade ficassem restritos às unidades aderentes. | As linhas 334, 359 e 389 registram concordância com essa abordagem. As salvaguardas que propus para quem adere exigem disciplina própria. |

[Da proposta à norma, com as oito menções nas notas técnicas](./evidence.pt-BR.md) / [Avaliação das 14 linhas do RAC](./rac.pt-BR.md)

### Como conferir uma fatura depois da troca de plataforma

Se o cliente questionar uma cobrança, qual programação valia naquele dia? Na [segunda contribuição, pp. 5–6 e 8–9](../publications/CP01-2026_Fase-2_Felipe_Figueiro.pdf#page=5), propus registrar a origem e a vigência de cada alteração e preservar as informações necessárias para conferir a conta, mesmo depois de uma troca de fornecedor.

O item 16.13.3 da resolução atribui à distribuidora a gestão do risco de dependência tecnológica. Na proposta que enviei, esse mesmo número identificava uma exigência diferente, a de documentar interfaces e demonstrar interoperabilidade. O RAC avaliou essa sugestão junto com a preservação do histórico nas linhas 276 e 553. Nenhuma das duas entrou com esse detalhamento.

## Como essa discussão entra nos estudos de tarifas

Na [Nota Técnica II, p. 4](../publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf#page=4), testei 499 perfis em 12 concessões. Em 291 deles, a Tarifa Branca custava o mesmo ou menos que a Convencional. Ao deslocar 15% da energia da ponta dos dias úteis para fora de ponta, o total passou a 387. Cada perfil tem o mesmo peso. O resultado mede a sensibilidade do conjunto simulado, sem estimar a adesão dos consumidores brasileiros.

Para a distribuidora, importa também o horário em que a carga volta. Na [Nota Técnica I, p. 11](../publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf#page=11), acionar uma bomba ao meio-dia ou às 22h produziu a mesma economia de R$ 11,37 por dia útil. Nas janelas simuladas, a máxima do circuito passou de 35 kW para 33 kW no primeiro caso e 38 kW no segundo. [Sensibilidades em 99 redes-tipo](../publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf#page=6)

As duas notas são pesquisas independentes anteriores à decisão de 11/12/2026 sobre a Tarifa Hora Certa. [Método, bases e limites](../methodology.pt-BR.md) / [Pesquisa sobre tarifas](../README.pt-BR.md)

## Quanto custa exigir a mesma função em todas as concessões?

Na [primeira contribuição, pp. 7–11](../publications/CP01-2026_Fase-1_Felipe_Figueiro.pdf#page=7), pedi que a análise de custo-benefício mostrasse quanto cada exigência acrescenta ao custo do sistema, incluindo comunicação, integração, segurança e operação. Para funções de combate à fraude, propus calibrar a exigência pelo nível de perdas não técnicas da concessão. O item 16.9.d.vi manteve mecanismos de combate a perdas, inclusive alarme antifraude, entre os requisitos mínimos.

Na mesma análise, comparei a baixa tensão brasileira com Chile, Itália e Califórnia. A escala da base brasileira me levou a investigar quanto pequenas mudanças de consumo poderiam representar em conjunto. Para estimar esse potencial, é preciso saber quantos clientes aderem, quando conseguem responder e em que parte da rede estão. [Recorte dos dados e limites da comparação](./evidence.pt-BR.md)

## O que avaliar na implantação

Na [terceira fase da CP 01/2026](https://www.gov.br/aneel/pt-br/assuntos/noticias/2026/regras-para-medidores-inteligentes-de-energia-eletrica-vao-a-terceira-fase-da-consulta-publica), com prazo anunciado até 12/02/2027, a ANEEL discute a análise de custo-benefício, os planos de implantação e a fatura digital. Minha pergunta para essa etapa é como separar a economia do cliente dos custos que a distribuidora efetivamente evita em cada circuito. As contribuições documentadas aqui abrangem as duas primeiras fases.

[Fontes e documentos](./evidence.pt-BR.md) / [Como citar](../CITATION.md) / [Direitos autorais](../COPYRIGHT.md)
