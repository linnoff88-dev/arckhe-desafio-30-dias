# 30-Day Challenge: your first automation client

[![30-Day Challenge: your first automation client](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/en/)

**You've learned AI and automation, but you still don't have a single client or a case to show? This challenge gives you a 30-to-60-minute task for each of the 30 days, with a clear path: talk to people you already know, run a pilot measured before and after, turn it into a case study, and send your first paid proposal.** A free kit from ARCKHÉ AI: 4 weeks with one goal per week, a conversation script, message templates, a map of automations by niche, a spreadsheet, and a scoreboard that shows where you stand.

🎬 Video: https://www.youtube.com/watch?v=ob_0g8zgtcU

📖 Guide: https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/en/

[🇧🇷 Português](README.md) · 🇺🇸 English · [🇪🇸 Español](README.es.md)

The kit files are in Portuguese; this README is also available in English and Spanish.

## Who it's for

For people who already know how to build an automation or use an AI assistant but have never sold one: students, freelancers just starting out, people looking to switch careers. You don't need to be a programmer or have a registered business. You need 30 to 60 minutes a day and 20 people you know to talk to.

## The 4 weeks

| Week | Days | Goal | File |
|---|---|---|---|
| 1 | 1 to 7 | pick 1 niche, map 20 contacts from your close network, and send 20 invitations | [`plano/semana-1.md`](plano/semana-1.md) |
| 2 | 8 to 14 | hold 8 discovery conversations and pick 1 problem | [`plano/semana-2.md`](plano/semana-2.md) |
| 3 | 15 to 21 | run a free or low-cost pilot, with a fixed scope and deadline, measuring the "before" | [`plano/semana-3.md`](plano/semana-3.md) |
| 4 | 22 to 30 | measure the "after," write the case study, ask for a testimonial and a referral, and send your 1st paid proposal | [`plano/semana-4.md`](plano/semana-4.md) |

Each day has a 30-to-60-minute task, with boxes to check. The goals (20 contacts, 8 conversations) are the challenge's targets, not statistics: they're there so you have a number to chase.

## What's in the kit

| File | What it's for |
|---|---|
| [`plano/semana-1.md`](plano/semana-1.md) to [`semana-4.md`](plano/semana-4.md) | the 30 days, one by one, with task, time, and "done when" |
| [`roteiros/conversa-de-descoberta.md`](roteiros/conversa-de-descoberta.md) | the 5 questions (how it works today, how long it takes, who does it, what happens if it doesn't get done, what they've already tried), the 5 levels of how well the person understands their own problem and what to say at each one, and the conversation sheet |
| [`modelos/mensagem-primeiro-contato.md`](modelos/mensagem-primeiro-contato.md) | WhatsApp and email invitations for your close network, a follow-up, and a reply to a "no," with no spam |
| [`modelos/estudo-de-caso.md`](modelos/estudo-de-caso.md) | the case on one page: problem, how you measured, before and after, what didn't work, testimonial |
| [`modelos/pedido-de-indicacao.md`](modelos/pedido-de-indicacao.md) | asking for a specific testimonial, permission to publish, and a referral |
| [`mapa/automacoes-por-nicho.md`](mapa/automacoes-por-nicho.md) | 8 niches × 3 simple automations, with the pain point, the discovery question, and what to measure |
| [`planilha/acompanhamento.csv`](planilha/acompanhamento.csv) | the 30 days: day, task, done, contacts, conversations, notes |
| [`ferramentas/placar.py`](ferramentas/placar.py) | reads the spreadsheet and shows days done per week, invitations, conversations, and the next milestone; `--teste` checks the script |
| [`exemplo/ciclo-completo.md`](exemplo/ciclo-completo.md) | a **fictional example** of a full cycle at a clinic, from niche to proposal, with real numbers from the How Much to Charge kit's calculator |

## How to use it in 5 steps

1. **Download the kit.** Green "Code" button → "Download ZIP" on GitHub, or `git clone https://github.com/linnoff88-dev/arckhe-desafio-30-dias`.
2. **Read the example.** [`exemplo/ciclo-completo.md`](exemplo/ciclo-completo.md) shows all 30 days filled in (it's fictional).
3. **Put day 1 on your calendar** and open [`plano/semana-1.md`](plano/semana-1.md).
4. **Log every day** in [`planilha/acompanhamento.csv`](planilha/acompanhamento.csv): "sim" (yes) in `feito`, the number of invitations in `contatos`, the number of conversations in `conversas`.
5. **Run the scoreboard at the end of each week:** `python3 ferramentas/placar.py planilha/acompanhamento.csv`.

### How to open the spreadsheet

Open it through the import option so the columns don't get merged into one:

- **Google Sheets:** File → Import → Upload → separator "Comma".
- **Excel:** Data → Get Data → From Text/CSV → delimiter "Comma".
- **LibreOffice:** File → Open → check "Comma".

For the scoreboard to read it, save it again as CSV with the same 6 columns. The scoreboard accepts either commas or semicolons as the separator, plus the invisible mark Excel sometimes writes at the start of the file: **tested on December 7, 2026** with files built in both formats (`--teste`). A real round trip through Excel and Google Sheets was not tested here; if the scoreboard rejects the file, it tells you what the problem is (header, missing day, or invalid number). Prefer paper? Print the 4 plan files and check the boxes by hand; the scoreboard is optional.

## The process, start to finish

🧠 = you do it · ⚙️ = the script does it · 🤖 = the AI assistant helps (optional)

| # | Step | Command or where | Who |
|---|---|---|---|
| 1 | Download the kit and check the scoreboard | `git clone https://github.com/linnoff88-dev/arckhe-desafio-30-dias` · `python3 ferramentas/placar.py --teste` | 🧠 ⚙️ |
| 2 | Pick your niche using the 3 questions and write your one-liner | `plano/semana-1.md` day 1 · `mapa/automacoes-por-nicho.md` | 🧠 |
| 3 | List 20 contacts from your close network | `plano/semana-1.md` days 2 and 3 | 🧠 |
| 4 | Send 20 invitations, one person at a time | `modelos/mensagem-primeiro-contato.md` | 🧠 |
| 5 | Hold the discovery conversations and fill in the sheet | `roteiros/conversa-de-descoberta.md` | 🧠 |
| 6 | Pick 1 problem and invite them to the pilot | `plano/semana-2.md` day 14 | 🧠 |
| 7 | Write the scope and get written authorization | `plano/semana-3.md` day 15 | 🧠 |
| 8 | Measure the "before" | `plano/semana-3.md` day 16 | 🧠 |
| 9 | Build, test, and deliver the small solution | the tool you already know how to use | 🧠 🤖 |
| 10 | Measure the "after," ask for a testimonial and permission | `plano/semana-4.md` days 23 and 24 · `modelos/pedido-de-indicacao.md` | 🧠 |
| 11 | Write the case study | `modelos/estudo-de-caso.md` | 🧠 🤖 |
| 12 | Run the numbers and write a one-page proposal | [How Much to Charge kit](https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/) | 🧠 ⚙️ |
| 13 | Send the proposal and ask for a referral | `plano/semana-4.md` day 29 | 🧠 |
| 14 | Check the scoreboard and plan the next 30 days | `python3 ferramentas/placar.py planilha/acompanhamento.csv` | ⚙️ 🧠 |

## What the challenge doesn't do

**The challenge doesn't guarantee you a client.** It guarantees a method and consistency: 30 days with one clear task per day. The conversations, the pilot, and the proposal are where the plan leads, but they depend on someone saying yes along the way; a "yes" to the proposal depends on the client, their timing, and your price. The kit's example is **fictional** and ends with the proposal sent and no answer yet, because that's a normal ending. None of the numbers in the kit are market data: the numbers that matter are the ones **you** count with your own client.

Don't use the kit for mass messaging, purchased lists, or contacts scraped from websites and groups. It was made for your close network, one person at a time.

## Related courses and kits

To go deeper, for free, at ARCKHÉ AI:

- **AI Sales 4 · From Zero to Your First Client:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/
  - lesson "Waves, trust, and niche" (week 1): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/nicho/
  - lesson "The AI audit in 4 steps" (scope and authorization, week 3): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/auditoria/
  - lesson "Price is a test" (week 4): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/preco/
  - lesson "Delivering, following up, and the 30-day plan" (weeks 3 and 4): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/entrega/
- **AI Sales 2 · Consulting Playbook:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-consultoria-v72/
  - lesson "The discovery call" (week 2): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-consultoria-v72/aulas/call-descoberta/
  - lesson "Solutions and pricing that scale" (baseline and pilot, week 3): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-consultoria-v72/aulas/solucao-preco/
- **"First Client with AI" videos:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/primeiro-cliente-com-ia/videos/
- **How Much to Charge kit** (week 4): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
- **Show Up on Google and ChatGPT kit:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
- **Photographer Prompt kit:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
- **Faceless Content kit:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
- **Lead Responder** (an example automation to study and adapt): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/

Everything is open and free at [arckhe](https://linnoff88-dev.github.io/arckhe-desafio-30-dias).

## License

MIT, © 2026 ARCKHÉ AI. Use, adapt, and share freely. See [LICENSE](LICENSE).
