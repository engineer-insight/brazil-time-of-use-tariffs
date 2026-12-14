# Tarifas horárias, flexibilidade e redes de distribuição

**Felipe Figueiró · Engenheiro eletricista e consultor em energia · Setor elétrico desde 2014 · Pesquisa tarifária desde 2018** · [ORCID](https://orcid.org/0009-0004-5838-2555)

**Português** · [English](./README.md)

[Publicações](./publications/README.md) · [Metodologia](./methodology.pt-BR.md) · [Participação regulatória](./regulatory-record.pt-BR.md) · [Fontes](./sources.md) · [Como citar](./CITATION.md)

![Pesquisa de 2026: 499 perfis de consumo em 12 concessões e 99 redes-tipo.](./figures/research-overview-pt.svg)

Como a estrutura tarifária altera a conta de energia e em que condições a mudança dos horários de consumo também beneficia a rede? Essa questão orienta meus estudos desde 2018. A pesquisa conecta engenharia elétrica, economia da energia e regulação, com aplicações em gestão de consumo, flexibilidade e novos serviços na baixa tensão.

## Contexto profissional e consultoria

Atuo no setor elétrico desde junho de 2014 (cerca de 13 anos de experiência em dezembro de 2026), com mais de uma década na **GV Energy / ENGIE Soluções (2014–2025)** e consultoria independente pela **AXIONN desde 2025**.

Esta linha de estudos, desenvolvida desde 2018, tem origem na prática da consultoria em energia: avaliação de consumo e aderência tarifária, otimização contratual e de custos, medição, telemetria e faturamento de grandes consumidores e carteiras multiunidades. A pesquisa pública amplia essa perspectiva para consumidores de baixa tensão, geração distribuída, armazenamento e efeitos técnicos e econômicos sobre as redes de distribuição.

As aplicações incluem comparação de faturas, gestão do consumo, análise de viabilidade de recursos atrás do medidor e avaliação regulatória. As simulações publicadas são estudos independentes, não documentos de clientes ou trabalhos institucionais de antigos empregadores.

[Trajetória profissional](https://github.com/engineer-insight/engineer-insight/blob/main/README.pt-BR.md#trajetória-profissional-e-entregas) · [Consultoria AXIONN](https://axionnenergia.com/sobre)

## Tarifa Hora Certa | Decisão de 11 de dezembro de 2026

A Diretoria da ANEEL aprovou a ampliação da aplicação da tarifa horária na baixa tensão. Pelo critério de consumo, o público-alvo estimado é de **5,8 milhões de unidades consumidoras até 2031**. A denominação regulatória Tarifa Branca permanece, enquanto Hora Certa é o nome utilizado na comunicação ao consumidor.

| Etapa | Consumo médio mensal de referência |
| :--- | ---: |
| Abril de 2028 | ≥ 1.800 kWh |
| Abril de 2029 | ≥ 1.000 kWh |
| Abril de 2031 | ≥ 500 kWh |

A mudança inclui notificação individualizada e pelo menos três ciclos de faturamento informativo, sem efeito financeiro, para as unidades alcançadas por essas etapas. No Ciclo 2, as distribuidoras deverão apresentar propostas de adequação da estrutura tarifária em 120 dias da entrada em vigor da resolução.

[**Consultar a decisão da ANEEL**](https://www.gov.br/aneel/pt-br/assuntos/noticias/2026/entenda-o-que-muda-na-sua-conta-de-energia-com-a-aprovacao-da-tarifa-hora-certa) · [Voto da relatora](https://www2.aneel.gov.br/aplicacoes/noticias_area/arquivos/6rpe2026-item01-48500.034060-2025-88.pdf) · [Registro da participação](./regulatory-record.pt-BR.md)

*Fonte: voto de 11/12/2026, §§ 323 e 352–354 e dispositivo IV. O quadro resume o enquadramento por consumo; outras regras, exceções e transições devem ser consultadas na documentação oficial.*

---

## Resultados da pesquisa independente

As simulações abaixo foram concluídas em **9 de dezembro de 2026**, antes da deliberação da ANEEL. Avaliam parâmetros da Tarifa Branca e cenários de flexibilidade; não estimam os efeitos da decisão aprovada.

### 01 | O perfil de consumo determina a aderência econômica

Na Nota Técnica II, **58,3% dos 499 perfis analisados** apresentaram custo anual de TE + TUSD igual ou inferior ao da Convencional, sem alteração dos horários. Com deslocamento simulado de 15% da energia da ponta dos dias úteis para o fora de ponta, o resultado passou para **77,6%**.

![Cenários de 0%, 5%, 10%, 15% e 20% da energia de ponta deslocada: respectivamente 291, 321, 359, 387 e 419 dos 499 perfis com custo igual ou menor que na Convencional.](./figures/tariff-scenarios-pt.svg)

*Escopo:* perfis CTR com pesos iguais, consumo total constante, sem MMGD, antes de tributos, bandeiras e iluminação pública. Os percentuais descrevem os perfis simulados, não a população brasileira de consumidores.

**Implicação prática:** o consumo mensal é um critério de enquadramento, mas conhecer a curva de carga e as restrições de cada consumidor é essencial para avaliar a conveniência da tarifa e a flexibilidade disponível.

[Nota Técnica II — metodologia e resultados completos](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf)

### 02 | A duração da reposição também importa para a rede

Em 99 redes-tipo, a transferência de 20% da energia de ponta para uma janela de duas horas elevou a máxima original em 37 curvas com reposição a partir de 12h e em 67 no início do fora de ponta noturno. Quando a reposição se concentrou em 30 minutos, as contagens passaram a 93 e 91.

![Redes-tipo acima da máxima original, em 99 curvas: em duas horas, 37 ao meio-dia e 67 no início noturno; em uma hora, 62 e 76; em 30 minutos, 93 e 91.](./figures/network-peak-sensitivity-pt.svg)

São resultados de sensibilidade de curvas representativas, não constatações de sobrecarga em alimentadores reais. A [Nota Técnica I](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) apresenta também um exemplo ilustrativo com uma bomba, no qual a mesma economia tarifária acompanha máximas diferentes.

**Implicação prática:** programar recarga de veículos, armazenamento e outras cargas flexíveis exige avaliar simultaneamente os preços, a carga líquida local, os limites dos ativos e a concentração da retomada. Essa é uma questão relevante para o redesenho tarifário no Ciclo 2.

[Metodologia, premissas e limitações](./methodology.pt-BR.md)

---

## Publicações | Evolução da pesquisa

| Data | Documento | Escopo |
| :--- | :--- | :--- |
| **2020** | [TCC de Engenharia Elétrica · PUCRS](https://hdl.handle.net/10923/27902) | 12 unidades comerciais multisite; quatro com viabilidade econômica na Tarifa Branca. |
| **08 mar 2026** | [Contribuição à CP ANEEL 46/2025](./publications/2026-03-08_CP46-2025_Contribuicao_Tecnica.pdf) | Aderência tarifária, informação, transição e monitoramento da resposta. |
| **22 nov 2026** | [Nota Técnica I](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf) | 12 perfis B3, deslocamento de carga, geração distribuída e armazenamento. |
| **09 dez 2026** | [Nota Técnica II · revisão 3](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf) | 499 perfis, 12 concessões e 99 redes-tipo. |
| **Em revisão** | Policy note | Integração das Notas I e II e de seu contexto técnico-regulatório. |

Os documentos estão em português. A Nota Técnica I é datada de **22/11/2026**.

[**Acessar a biblioteca de publicações**](./publications/README.md)

## Participação regulatória | CP 46/2025

Em março de 2026, apresentei contribuição individual à consulta pública da ANEEL, abrangendo os sete temas. O relatório de análise das contribuições (RAC, IDs 546–555) classificou cinco registros como aceitos e cinco como parcialmente aceitos.

A **NT Conjunta nº 14/2026**, no § 203, destaca a contribuição sobre comunicação individualizada; o § 204 utiliza essa fundamentação para orientar as mensagens conforme o perfil. A diretriz aparece no § 308, VII e VIII, do voto da relatora.

O acolhimento é contabilizado por registro, não por recomendação individual. A decisão resulta do trabalho das equipes técnicas, da Diretoria e do processo participativo.

[**Consultar o registro documental e as referências**](./regulatory-record.pt-BR.md) · [Contribuição original em PDF](./publications/2026-03-08_CP46-2025_Contribuicao_Tecnica.pdf)

## Continuidade da pesquisa

A agenda de investigação inclui a resposta efetiva da demanda, a calibragem dos postos tarifários, a integração de recursos energéticos distribuídos e as oportunidades de flexibilidade na abertura da baixa tensão.

As Notas I e II estão sendo integradas em uma **policy note em revisão**, com participação do **Prof. Dr. Géremi Gilson Dranka**. O trabalho ainda não foi submetido ou publicado; a autoria formal será registrada na versão final.

A pesquisa tarifária conecta-se também à [investigação sobre a operação e a flexibilidade do SIN](https://github.com/engineer-insight/brazil-power-system-flexibility/blob/main/README.pt-BR.md). A Nota I, pp. 11 e 14, contém gráfico da carga residual baseado em dados do ONS e referência ao trabalho em desenvolvimento. O manuscrito permanece reservado.

A [linha de pesquisa sobre mercado livre e comercialização varejista](https://github.com/engineer-insight/brazil-electricity-market/blob/main/README.pt-BR.md) investiga questões complementares de abertura, comercialização e decisões do consumidor. As três linhas relacionam sinais de preço, restrições do consumidor e da rede, flexibilidade do sistema e organização do mercado.

[Portfólio integrado de pesquisa](https://github.com/engineer-insight/engineer-insight/blob/main/research/README.pt-BR.md)

[Metodologia](./methodology.pt-BR.md) · [Bases e datas de referência](./sources.md) · [Como citar](./CITATION.md) · [Perfil de Felipe Figueiró](https://github.com/engineer-insight)

---

## Direitos autorais e condições de uso

**Copyright © 2026 Felipe Figueiró. Todos os direitos reservados.**

O acesso público a este repositório não concede autorização para reproduzir, redistribuir, adaptar ou explorar comercialmente os materiais originais cujos direitos pertençam a Felipe Figueiró sem autorização prévia e por escrito, ressalvados os usos permitidos pela legislação aplicável, pelos Termos de Serviço do GitHub ou por licença expressa aplicável a determinada obra. Citações acadêmicas com a devida atribuição são bem-vindas. Materiais de terceiros, dados públicos e obras em coautoria permanecem sujeitos aos respectivos direitos e condições.

[Aviso completo de direitos autorais (português e inglês)](./COPYRIGHT.md)
