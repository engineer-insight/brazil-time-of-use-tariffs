# Metodologia

[Pesquisa](./README.pt-BR.md) · [English](./methodology.md) · [Fontes](./sources.md)

As análises de 2020 e 2026 tratam de um mesmo problema, mas empregam bases e objetivos distintos. Esta página reúne os parâmetros utilizados nas duas notas técnicas de 2026.

## Bases e unidades de análise

**TCC, PUCRS (2020).** Avaliação tarifária de 12 unidades comerciais de seis ramos de atividade, localizadas nas regiões Sul e Sudeste e atendidas por pelo menos seis distribuidoras. O trabalho original está no [repositório institucional](https://hdl.handle.net/10923/27902).

**[Nota I, versão de 22/11/2026](./publications/2026-11-22_Nota_Tecnica_I_Tarifa_Hora_Certa.pdf).** Doze curvas comerciais B3 da Energisa Minas Rio, normalizadas para **12.000 kWh/ano**. Foram utilizadas tarifas de aplicação do ciclo **22/06/2026 a 21/06/2027**, com simulação do deslocamento de **15% da energia da ponta dos dias úteis** para 12h–15h. A nota inclui cenários de GD, armazenamento e um circuito ilustrativo.

**[Nota II (09/12/2026, revisão 3)](./publications/2026-12-09_Nota_Tecnica_II_Rev3.pdf).** O estudo principal reúne **499 perfis CTR**, distribuídos entre **103 B1, 100 B2 e 296 B3**, de 12 concessões. Os perfis B1 e B2 foram normalizados para **600 kWh/mês**, e os B3 para **1.000 kWh/mês**. Cada perfil recebe o mesmo peso na contagem.

## Comparação tarifária

O ano sintético segue o calendário de 2026, com **250 dias úteis, 52 sábados e 63 domingos ou equivalentes**. As curvas têm 96 intervalos de 15 minutos por tipo de dia.

O custo de TE e TUSD é calculado pela energia consumida em cada posto tarifário, multiplicada pelos preços aplicáveis. A comparação mantém o consumo anual e desloca **0%, 5%, 10%, 15% ou 20% da energia da ponta útil** para o fora de ponta.

A análise principal considera as modalidades **Convencional e Branca**, sem MMGD, tributos, bandeiras e iluminação pública. A opção de tarifa plana temporária é tratada separadamente em outros cenários.

## Sensibilidade das redes

Para estudar o efeito sobre a potência, a Nota II utiliza **99 curvas CTR de redes-tipo A4 para B**, referentes a processos tarifários entre 2022 e 2026. Retira-se de 5% a 20% da energia na ponta e a mesma energia é reposta uniformemente em janelas de duas horas, uma hora e 30 minutos. A referência é a máxima original em intervalos de 15 minutos.

Ao deslocar 20% da energia da ponta, a reposição em duas horas supera a máxima original em **37 curvas ao meio-dia** e **67 no início da noite**. Com reposição de 30 minutos, são **93** e **91** curvas.

Há outros recortes na Nota II, incluindo registros comerciais da BDGD (posição de **31/12/2025**), geração solar, baterias e séries de carga residual do ONS (**janeiro a outubro de 2026**). Cada resultado deve ser lido no contexto do cenário correspondente.

## Limites da análise

As curvas-tipo representam formas de consumo ou de rede, não uma amostra probabilística de unidades consumidoras e alimentadores. As mudanças de horário são simuladas; o comportamento real, as restrições dos equipamentos e os efeitos em circuitos específicos exigem medições e estudos locais. O código e as matrizes intermediárias permanecem fora deste repositório; as fontes e hipóteses estão documentadas para consulta e análise independente.
