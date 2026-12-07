# Exemplo de um ciclo completo — clínica de fisioterapia (EXEMPLO FICTÍCIO)

> **Tudo neste arquivo é um exemplo fictício**, montado para mostrar como o desafio fica preenchido do dia 1 ao dia 30. Não existe a clínica, não existem as pessoas e **os números de tempo, de respostas e de salário foram inventados para o exemplo**. Não são dados de mercado nem resultado prometido. Ainda não há um cliente real feito com este kit; quando houver, ele entra num arquivo separado, com data e permissão.
>
> **O que é real aqui:** as duas contas de preço foram feitas pela calculadora do kit Quanto Cobrar (`calcula.py`), rodada em 07/12/2026 com as entradas fictícias abaixo; as saídas estão em [`saida-calculadora-1-so-piloto.txt`](saida-calculadora-1-so-piloto.txt) e [`saida-calculadora-2-escopo-ampliado.txt`](saida-calculadora-2-escopo-ampliado.txt). O placar do fim foi gerado por `ferramentas/placar.py` a partir de [`acompanhamento-exemplo.csv`](acompanhamento-exemplo.csv), e a saída está em [`saida-placar-exemplo.txt`](saida-placar-exemplo.txt).

**Quem faz o desafio (fictício):** Lia, aprendeu automação com IA, nunca teve cliente. Tem uma prima fisioterapeuta e trabalhou dois anos na recepção de um consultório.

**Nicho:** clínica (linha 1 do [`../mapa/automacoes-por-nicho.md`](../mapa/automacoes-por-nicho.md)). **Automação do piloto:** respostas prontas às perguntas repetidas no WhatsApp.

---

## Semana 1 — nicho e 20 contatos

**Notas dos nichos (de 1 a 3 em cada pergunta):**

| Nicho | Tem dinheiro? | Fala com quem decide? | Resolve algo real hoje? | Soma |
|---|---|---|---|---|
| Clínica | 2 | 3 | 3 | **8** |
| Restaurante | 2 | 2 | 2 | 6 |
| Loja | 2 | 2 | 2 | 6 |

**Frase:** "Eu ajudo clínicas pequenas a parar de perder paciente por demora no WhatsApp."

**Os 20 contatos:** 4 donos de clínica, 5 recepcionistas ou ex-colegas de recepção, 11 pessoas que conhecem donos (a prima, um professor, uma contadora, amigos). Todos conhecidos dela; nenhum número tirado de site ou grupo.

**Convites:** 7 no dia 5, 7 no dia 6, 6 no dia 7. Responderam 11 de 20 até o dia 7; 7 conversas marcadas. Segundo toque: no dia 8 para os 5 sem resposta dos dias 5 e 6 (1 respondeu) e no dia 10 para os 4 do dia 7 (1 respondeu).

## Semana 2 — 7 conversas e 1 problema

A meta era 8; ela fez 7. Seguiu em frente.

| Dia | Negócio | Nível | A dor em uma frase |
|---|---|---|---|
| 9 | Fisioterapia 1 | 3 | "A recepção não dá conta do WhatsApp de manhã e paciente novo desiste." |
| 10 | Odontologia 1 | 2 | "É chato responder convênio toda hora, mas faz parte." |
| 10 | Estética | 1 | "Aqui funciona bem." |
| 11 | Fisioterapia 2 | 3 | "Perco avaliação porque demoro para responder o preço." |
| 12 | Psicologia | 2 | "Respondo tudo à noite, cansa." |
| 12 | Fonoaudiologia | 4 | "Já usei um sistema de agenda, mas ninguém configurou direito." |
| 13 | Odontologia 2 | 3 | "As faltas de segunda me matam." Indicou uma colega. |

**Dor que mais se repetiu:** perguntas repetidas no WhatsApp (4 das 7 conversas).

**Teste do dia 14 para a Fisioterapia 1:** acontece toda semana (sim), dá para contar (sim), cabe em uma semana (sim), a dona decide sozinha (sim), nível 3 ou acima (sim). Convite aceito: piloto gratuito.

## Semana 3 — o piloto

**Escopo (dia 15):**
- Dentro: respostas prontas para as 8 perguntas mais repetidas; a frase para passar para a recepção; um passo a passo de uma página.
- Fora: agenda online, cobrança, mudar de sistema.
- Datas: entrega no dia 18, uso até o dia 23, conversa de resultado no dia 24. Preço: zero. Em troca: opinião sincera e, se funcionar, um depoimento.
- Autorização: "de acordo" por escrito da dona, para ler o histórico do WhatsApp da clínica, sem guardar cópia. Tudo montado na conta da clínica.

**Linha de base (dia 16), números fictícios:**

| Indicador | Como foi contado | Antes |
|---|---|---|
| Minutos por dia da recepção nas respostas repetidas | cronômetro da recepcionista, 2 dias | 95 min |
| Tempo até a primeira resposta a um contato novo | 20 conversas do histórico dos últimos 7 dias, a do meio da lista (mediana) | 42 min |

**Dias 17 a 21:** montou as respostas, testou com perguntas difíceis, entregou com uma gravação de 3 minutos. No dia 19 a resposta sobre convênios estava desatualizada e foi corrigida no mesmo dia. No dia 20 a recepção pediu uma resposta para o preparo da avaliação, que ficou para a lista "depois do piloto".

## Semana 4 — caso, depoimento, indicação e proposta

**Acompanhamento (dia 22):** a terceira pergunta ("o que está incomodando?") trouxe o próximo problema: faltas sem aviso nas segundas.

**Depois (dia 23), mesmo jeito de contar, só nos dias de uso (19 a 23), números fictícios:** cronômetro da recepcionista nos dias 21 e 22; as 20 conversas novas que chegaram entre os dias 19 e 23.

| Indicador | Antes (dia 16) | Depois (dia 23) |
|---|---|---|
| Minutos por dia nas respostas repetidas | 95 min | 40 min |
| Tempo até a primeira resposta | 42 min | 9 min |

**O que não funcionou:** as perguntas sobre valores de pacotes continuaram com a recepção, porque os preços mudam toda semana.

**Depoimento (dia 24), fictício:** "Antes a recepção passava a manhã respondendo a mesma coisa. Agora as perguntas de sempre saem prontas e a gente responde paciente novo bem mais rápido. Indicaria para outra clínica pequena." Permissão: **só anonimizado**.

**Estudo de caso (dia 25):** "Recepção de uma clínica de fisioterapia: tempo nas respostas repetidas caiu de 95 para 40 minutos por dia em uma semana de piloto" (anonimizado, uma página, no modelo de [`../modelos/estudo-de-caso.md`](../modelos/estudo-de-caso.md)).

**A conta da proposta (dias 26 e 27), com a calculadora do kit Quanto Cobrar e entradas fictícias:**

1. **Só o piloto, cobrado** (1 pessoa, 8 h por semana na tarefa, automação tira 55%, ferramenta R$ 120/mês, 16 h dela a R$ 70). As 16 h são a estimativa dela para fazer o mesmo trabalho como serviço pago: no piloto ela gastou umas 8 h espalhadas entre os dias 15 e 24, e num serviço pago entram também documentação, ajustes pedidos e um mês de suporte: economia líquida de **R$ 189,40 por mês**, e as três faixas ficaram **abaixo do piso** dela (piso de R$ 1.723,08). Lição: um ajuste pequeno para uma pessoa só não paga o trabalho de quem implanta.
2. **Escopo ampliado** (as duas recepcionistas, respostas + confirmação de consultas para atacar as faltas do dia 22, 12 h por semana cada, automação tira 50%, ferramenta R$ 150/mês, 20 h dela a R$ 70): economia líquida de **R$ 693,82 por mês**; piso de **R$ 2.153,85**; faixa provável com implantação de **R$ 2.775,27** + mensalidade de **R$ 104,07**, com margem de 49,6% para ela.

**Proposta (dias 28 e 29):** uma página com 3 opções (só respostas; respostas + confirmação de consultas; as duas com acompanhamento mensal), a do meio na faixa provável. Apresentada numa conversa de 15 minutos. **Resposta: a dona pediu uma semana para pensar.** No mesmo dia, indicou duas colegas.

**Pedido de indicação:** feito à dona da Fisioterapia 1 e à da Odontologia 2. Resultado: 2 nomes novos, além da colega indicada no dia 13.

## Dia 30 — placar

Saída real de `python3 ferramentas/placar.py exemplo/acompanhamento-exemplo.csv` (dados fictícios): 30 de 30 dias feitos, 20 de 20 convites, **7 de 8 conversas**, os 8 marcos feitos. Ver [`saida-placar-exemplo.txt`](saida-placar-exemplo.txt).

**Próximos 30 dias (fictício):** voltar à Fisioterapia 1 no dia combinado, conversar com as 3 indicações e com a clínica de fonoaudiologia (nível 4).

---

**O que este exemplo mostra:** o desafio terminou com uma proposta enviada e sem resposta ainda. É um fim normal. O que o desafio entrega é o caminho feito e a prova para mostrar; o "sim" depende do cliente.
