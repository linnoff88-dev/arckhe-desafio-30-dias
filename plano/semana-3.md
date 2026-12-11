# Semana 3 (dias 15 a 21) — O piloto: escopo fechado, prazo e antes/depois

**Meta da semana:** o piloto entregue e em uso real, com a **linha de base medida antes** de você mexer em qualquer coisa.

**O que é o piloto:** um trabalho pequeno, gratuito ou barato, que o dono aprova sozinho, com escopo fechado e data para acabar. Não é "vou fazer um robô para você". É: entender a tarefa, medir como ela está, fazer uma correção pequena e acompanhar. A automação é só uma peça disso; o que você entrega de verdade é confiança.

**Um piloto curto, de propósito:** aqui são uns 5 dias de uso real, para caber no mês. Um piloto completo dura de 30 a 60 dias (aula "Solução e preço que escala", no fim). O resultado destes 5 dias é um **primeiro sinal**, não a prova final: diga isso ao cliente e no estudo de caso.

---

## Dia 15 — Escopo de uma página e autorização por escrito (50 min)

- [ ] Escreva em uma página (pode ser uma mensagem longa):
  - **o problema**, em uma frase, com as palavras do cliente;
  - **o que está incluso** (até 3 itens) e **o que não está** (sempre escreva pelo menos 2 itens fora);
  - **as datas**: entrega no dia 18, uso real até o dia 23, conversa de resultado no dia 24;
  - **a medida combinada** (as 2 coisas que vocês vão contar antes e depois);
  - **o preço** do piloto: zero ou um valor simbólico, por escrito;
  - **o que você pede em troca**: opinião sincera e, se funcionar, um depoimento.
- [ ] Peça **autorização por escrito** (um "de acordo" na mensagem serve) para acessar o que precisar: conversas, planilhas, agenda. Diga que você só usa os dados do piloto e não guarda cópia depois.
- [ ] Se for usar dados de clientes do cliente (nomes, telefones), combine que tudo fica **nas contas dele**, não nas suas.

Pronto quando: o escopo de uma página com os 6 itens enviado ao cliente e o pedido de autorização por escrito feito na mesma mensagem.

Modelos de escopo: [kit Quanto Cobrar, `proposta/escopo.md`](https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/).

## Dia 16 — Medir o antes (linha de base) (45 min)

- [ ] Com o cliente, escolha **2 números** que vocês conseguem contar sem sistema novo. Exemplos: minutos por dia numa tarefa, mensagens repetidas por semana, tempo até a primeira resposta, erros por semana, faltas por semana.
- [ ] Conte usando o que já existe: o histórico do WhatsApp dos últimos 7 dias, a agenda da semana passada, a planilha do mês. Se não existir registro, cronometre a tarefa hoje e amanhã.
- [ ] Escreva os números com a **data** e **como foram contados**. Sem isso, o "depois" não prova nada.

Pronto quando: 2 números escritos, cada um com a data e o jeito de contar (se for cronometrar, o primeiro dia contado e o segundo marcado para amanhã).

## Dia 17 — Montar a solução pequena (60 min)

- [ ] Monte só o que está no escopo. Comece pelo que você já sabe usar.
- [ ] Se for um assistente que responde pessoas, escreva também **o que ele nunca faz** (prometer prazo, dar preço fora da tabela, inventar o que não está nos dados) e **a frase exata** para passar a uma pessoa da equipe.
- [ ] Sempre que possível, monte **nas contas do cliente**.

Pronto quando: cada item do escopo montado e, se for um assistente que responde pessoas, a lista do que ele nunca faz e a frase de passagem escritas.

## Dia 18 — Testar e entregar (60 min)

- [ ] Teste como um cliente apressado e irritado: perguntas fora do assunto, pedidos de desconto, mensagens confusas. Se a solução inventar, corrija antes de mostrar.
- [ ] Entregue com uma **gravação curta de tela** mostrando funcionando e um passo a passo de uma página para quem vai usar.
- [ ] Combine com o cliente quem anota o quê durante a semana de uso.

Pronto quando: o teste do cliente apressado feito sem resposta inventada, a gravação de tela e o passo a passo de uma página entregues e quem anota o quê combinado.

## Dia 19 — Primeiro dia de uso real (30 min)

- [ ] Leia o que aconteceu: respostas, erros, dúvidas da equipe.
- [ ] Corrija o que der errado **antes** de o cliente reclamar.

Pronto quando: o registro do primeiro dia lido e cada erro encontrado corrigido.

## Dia 20 — Ajuste e conversa curta (30 min)

- [ ] Mensagem ou conversa de 10 minutos: "O que apareceu? O que ajustar? O que está incomodando?".
- [ ] Ajuste só o que está no escopo. Pedido novo vai para uma lista "depois do piloto".

Pronto quando: as 3 perguntas feitas ao cliente, os ajustes do escopo feitos e cada pedido novo anotado na lista "depois do piloto".

## Dia 21 — Revisão da semana (35 min)

- [ ] Anote na planilha o que foi feito e o que você aprendeu.
- [ ] Comece o rascunho do estudo de caso com o que você já tem: o problema, o antes e o que foi feito ([`../modelos/estudo-de-caso.md`](../modelos/estudo-de-caso.md)).
- [ ] Rode o placar: `python3 ferramentas/placar.py planilha/acompanhamento.csv`.

Pronto quando: a linha do dia 21 preenchida na planilha, o rascunho do estudo de caso com o problema, o antes e o que foi feito, e o placar rodado.

**Fecha a semana quando:** a linha de base está escrita com data e método, a solução está em uso e o cliente sabe quando será a conversa de resultado.

---

Para aprofundar (grátis no ARCKHÉ AI):
- Vendas com IA 2, aula "Solução e preço que escala" (levantar, medir a linha de base, pilotar): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-consultoria-v72/aulas/solucao-preco/
- Vendas com IA 4, aula "A auditoria de IA em 4 passos" (autorização por escrito e escopo): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/auditoria/
- Vendas com IA 4, aula "Entregar, acompanhar e o plano de 30 dias": https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/entrega/
- Exemplo de automação que você pode estudar e adaptar: Atende Leads, https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
