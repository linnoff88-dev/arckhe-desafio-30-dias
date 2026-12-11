# Desafio 30 Dias: o primeiro cliente de automação

[![Desafio 30 Dias: o primeiro cliente de automação](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/)

**Você aprendeu IA e automação e ainda não tem nenhum cliente nem um caso para mostrar? Este desafio te dá uma tarefa de 30 a 60 minutos para cada um dos 30 dias, com um caminho claro: conversar com quem você já conhece, fazer um piloto medido antes e depois, transformar em estudo de caso e enviar a sua primeira proposta paga.** Kit grátis do ARCKHÉ AI: 4 semanas com uma meta por semana, roteiro de conversa, modelos de mensagem, mapa de automações por nicho, planilha e um placar que mostra onde você está.

🎬 Vídeo: https://www.youtube.com/watch?v=ob_0g8zgtcU

📖 Guia: https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/

🇧🇷 Português · [🇺🇸 English](README.en.md) · [🇪🇸 Español](README.es.md)

Os arquivos do kit estão em português; o README também está em inglês e espanhol.

## Para quem é

Para quem já sabe montar uma automação ou usar um assistente de IA, mas nunca vendeu: estudante, freelancer começando, quem quer mudar de área. Não precisa ser programador nem ter empresa aberta. Precisa de 30 a 60 minutos por dia e de 20 pessoas conhecidas para conversar.

## As 4 semanas

| Semana | Dias | Meta | Arquivo |
|---|---|---|---|
| 1 | 1 a 7 | escolher 1 nicho, mapear 20 contatos da sua rede próxima e enviar 20 convites | [`plano/semana-1.md`](plano/semana-1.md) |
| 2 | 8 a 14 | fazer 8 conversas de descoberta e escolher 1 problema | [`plano/semana-2.md`](plano/semana-2.md) |
| 3 | 15 a 21 | fazer um piloto gratuito ou barato, com escopo fechado e prazo, medindo o antes | [`plano/semana-3.md`](plano/semana-3.md) |
| 4 | 22 a 30 | medir o depois, escrever o estudo de caso, pedir depoimento e indicação e enviar a 1ª proposta paga | [`plano/semana-4.md`](plano/semana-4.md) |

Cada dia tem uma tarefa de 30 a 60 minutos, com caixas para marcar. As metas (20 contatos, 8 conversas) são do desafio, não uma estatística: servem para você ter um número a perseguir.

## O que tem no kit

| Arquivo | Para que serve |
|---|---|
| [`plano/semana-1.md`](plano/semana-1.md) a [`semana-4.md`](plano/semana-4.md) | os 30 dias, um por um, com tarefa, tempo e "pronto quando" |
| [`roteiros/conversa-de-descoberta.md`](roteiros/conversa-de-descoberta.md) | as 5 perguntas (como funciona hoje, quanto tempo leva, quem faz, o que acontece se não fizer, o que já tentou), os 5 níveis do quanto a pessoa entende do próprio problema e o que dizer em cada um, e a ficha da conversa |
| [`modelos/mensagem-primeiro-contato.md`](modelos/mensagem-primeiro-contato.md) | convites por WhatsApp e e-mail para a rede próxima, segundo toque e resposta ao "não", sem spam |
| [`modelos/estudo-de-caso.md`](modelos/estudo-de-caso.md) | o caso em uma página: problema, como mediu, antes e depois, o que não funcionou, depoimento |
| [`modelos/pedido-de-indicacao.md`](modelos/pedido-de-indicacao.md) | pedido de depoimento específico, permissão para publicar e pedido de indicação |
| [`mapa/automacoes-por-nicho.md`](mapa/automacoes-por-nicho.md) | 8 nichos × 3 automações simples, com a dor, a pergunta da descoberta e o que medir |
| [`planilha/acompanhamento.csv`](planilha/acompanhamento.csv) | os 30 dias: dia, tarefa, feito, contatos, conversas, observações |
| [`ferramentas/placar.py`](ferramentas/placar.py) | lê a planilha e mostra dias feitos por semana, convites, conversas e o próximo marco; `--teste` confere o script |
| [`exemplo/ciclo-completo.md`](exemplo/ciclo-completo.md) | **exemplo fictício** de um ciclo inteiro numa clínica, do nicho à proposta, com as contas reais da calculadora do kit Quanto Cobrar |

## Como usar em 5 passos

1. **Baixe o kit.** Botão verde "Code" → "Download ZIP" no GitHub, ou `git clone https://github.com/linnoff88-dev/arckhe-desafio-30-dias`.
2. **Leia o exemplo.** [`exemplo/ciclo-completo.md`](exemplo/ciclo-completo.md) mostra os 30 dias preenchidos (é fictício).
3. **Marque o dia 1 na agenda** e abra [`plano/semana-1.md`](plano/semana-1.md).
4. **Anote todo dia** em [`planilha/acompanhamento.csv`](planilha/acompanhamento.csv): "sim" em `feito`, quantos convites em `contatos`, quantas conversas em `conversas`.
5. **Rode o placar no fim de cada semana:** `python3 ferramentas/placar.py planilha/acompanhamento.csv`.

### Como abrir a planilha

Abra pela importação para as colunas não virarem uma só:

- **Google Sheets:** Arquivo → Importar → Upload → separador "Vírgula".
- **Excel em português:** Dados → Obter Dados → De Texto/CSV → delimitador "Vírgula".
- **LibreOffice:** Arquivo → Abrir → marque "Vírgula".

Para o placar ler, salve de novo como CSV com as mesmas 6 colunas. O placar aceita vírgula ou ponto e vírgula como separador e a marca invisível que o Excel às vezes grava no início do arquivo: **testado em 07/12/2026** com arquivos montados nesses dois formatos (`--teste`). A ida e volta real pelo Excel e pelo Google Sheets não foi testada aqui; se o placar recusar o arquivo, ele diz qual é o problema (cabeçalho, dia faltando ou número inválido). Prefere papel? Imprima os 4 arquivos do plano e marque as caixas à mão; o placar é opcional.

## O processo, do início ao fim

🧠 = você faz · ⚙️ = o script faz · 🤖 = o assistente de IA ajuda (opcional)

| # | Passo | Comando ou onde | Quem |
|---|---|---|---|
| 1 | Baixar o kit e conferir o placar | `git clone https://github.com/linnoff88-dev/arckhe-desafio-30-dias` · `python3 ferramentas/placar.py --teste` | 🧠 ⚙️ |
| 2 | Escolher o nicho pelas 3 perguntas e escrever a frase | `plano/semana-1.md` dia 1 · `mapa/automacoes-por-nicho.md` | 🧠 |
| 3 | Listar 20 contatos da rede próxima | `plano/semana-1.md` dias 2 e 3 | 🧠 |
| 4 | Enviar 20 convites, um por pessoa | `modelos/mensagem-primeiro-contato.md` | 🧠 |
| 5 | Fazer as conversas de descoberta e preencher a ficha | `roteiros/conversa-de-descoberta.md` | 🧠 |
| 6 | Escolher 1 problema e convidar para o piloto | `plano/semana-2.md` dia 14 | 🧠 |
| 7 | Escrever o escopo e pegar a autorização por escrito | `plano/semana-3.md` dia 15 | 🧠 |
| 8 | Medir o antes | `plano/semana-3.md` dia 16 | 🧠 |
| 9 | Montar, testar e entregar a solução pequena | a ferramenta que você já sabe usar | 🧠 🤖 |
| 10 | Medir o depois, pedir depoimento e permissão | `plano/semana-4.md` dias 23 e 24 · `modelos/pedido-de-indicacao.md` | 🧠 |
| 11 | Escrever o estudo de caso | `modelos/estudo-de-caso.md` | 🧠 🤖 |
| 12 | Fazer a conta e a proposta de uma página | [kit Quanto Cobrar](https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/) | 🧠 ⚙️ |
| 13 | Enviar a proposta e pedir indicação | `plano/semana-4.md` dia 29 | 🧠 |
| 14 | Ver o placar e planejar os próximos 30 dias | `python3 ferramentas/placar.py planilha/acompanhamento.csv` | ⚙️ 🧠 |

## O que o desafio não faz

**O desafio não garante cliente.** Ele garante um método e constância: 30 dias com uma tarefa clara por dia. As conversas, o piloto e a proposta são aonde o plano leva, mas dependem de alguém dizer sim no caminho; o "sim" à proposta depende do cliente, do momento dele e do seu preço. O exemplo do kit é **fictício** e termina com a proposta enviada e sem resposta ainda, porque esse é um fim normal. Nenhum número do kit é dado de mercado: os números que valem são os que **você** contar com o seu cliente.

Não use o kit para disparo em massa, lista comprada ou contatos tirados de sites e grupos. Ele foi feito para a sua rede próxima, uma pessoa por vez.

## Cursos e kits relacionados

Para aprofundar, de graça, no ARCKHÉ AI:

- **Vendas com IA 4 · Do Zero ao Primeiro Cliente:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/
  - aula "Ondas, confiança e nicho" (semana 1): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/nicho/
  - aula "A auditoria de IA em 4 passos" (escopo e autorização, semana 3): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/auditoria/
  - aula "Preço é teste" (semana 4): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/preco/
  - aula "Entregar, acompanhar e o plano de 30 dias" (semanas 3 e 4): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/entrega/
- **Vendas com IA 2 · Playbook de Consultoria:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-consultoria-v72/
  - aula "A call de descoberta" (semana 2): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-consultoria-v72/aulas/call-descoberta/
  - aula "Solução e preço que escala" (linha de base e piloto, semana 3): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-consultoria-v72/aulas/solucao-preco/
- **Vídeos "Primeiro cliente com IA":** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/primeiro-cliente-com-ia/videos/
- **Kit Quanto Cobrar** (semana 4): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
- **Kit Apareça no Google e no ChatGPT:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
- **Kit Prompt Fotógrafo:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
- **Kit Sem Aparecer:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
- **Atende Leads** (exemplo de automação para estudar e adaptar): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/

Tudo aberto e gratuito em [arckhe](https://linnoff88-dev.github.io/arckhe-desafio-30-dias).

## Licença

MIT, © 2026 ARCKHÉ AI. Use, adapte e compartilhe à vontade. Veja [LICENSE](LICENSE).
