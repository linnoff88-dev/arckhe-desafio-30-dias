# Desafío 30 Días: el primer cliente de automatización

[![Desafío 30 Días: el primer cliente de automatización](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/es/)

**¿Aprendiste IA y automatización y todavía no tienes ningún cliente ni un caso para mostrar? Este desafío te da una tarea de 30 a 60 minutos para cada uno de los 30 días, con un camino claro: conversar con quienes ya conoces, hacer un piloto medido antes y después, convertirlo en un caso de estudio y enviar tu primera propuesta pagada.** Kit gratuito de ARCKHÉ AI: 4 semanas con una meta por semana, guion de conversación, plantillas de mensajes, mapa de automatizaciones por nicho, hoja de cálculo y un marcador que te muestra dónde estás.

🎬 Video: https://www.youtube.com/watch?v=ob_0g8zgtcU

📖 Guía: https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/es/

[🇧🇷 Português](README.md) · [🇺🇸 English](README.en.md) · 🇪🇸 Español

Los archivos del kit están en portugués; el README también está en inglés y español.

## Para quién es

Para quien ya sabe armar una automatización o usar un asistente de IA, pero nunca ha vendido: estudiantes, freelancers que están empezando, personas que quieren cambiar de área. No necesitas ser programador ni tener una empresa constituida. Necesitas de 30 a 60 minutos al día y 20 personas conocidas con quienes conversar.

## Las 4 semanas

| Semana | Días | Meta | Archivo |
|---|---|---|---|
| 1 | 1 a 7 | elegir 1 nicho, mapear 20 contactos de tu red cercana y enviar 20 invitaciones | [`plano/semana-1.md`](plano/semana-1.md) |
| 2 | 8 a 14 | tener 8 conversaciones de descubrimiento y elegir 1 problema | [`plano/semana-2.md`](plano/semana-2.md) |
| 3 | 15 a 21 | hacer un piloto gratuito o económico, con alcance cerrado y plazo, midiendo el antes | [`plano/semana-3.md`](plano/semana-3.md) |
| 4 | 22 a 30 | medir el después, escribir el caso de estudio, pedir testimonio y recomendación y enviar la 1.ª propuesta pagada | [`plano/semana-4.md`](plano/semana-4.md) |

Cada día tiene una tarea de 30 a 60 minutos, con casillas para marcar. Las metas (20 contactos, 8 conversaciones) son del desafío, no una estadística: sirven para que tengas un número que perseguir.

## Qué incluye el kit

| Archivo | Para qué sirve |
|---|---|
| [`plano/semana-1.md`](plano/semana-1.md) a [`semana-4.md`](plano/semana-4.md) | los 30 días, uno por uno, con tarea, tiempo y "listo cuando" |
| [`roteiros/conversa-de-descoberta.md`](roteiros/conversa-de-descoberta.md) | las 5 preguntas (cómo funciona hoy, cuánto tiempo toma, quién lo hace, qué pasa si no se hace, qué ya intentó), los 5 niveles de cuánto entiende la persona su propio problema y qué decir en cada uno, y la ficha de la conversación |
| [`modelos/mensagem-primeiro-contato.md`](modelos/mensagem-primeiro-contato.md) | invitaciones por WhatsApp y correo electrónico para tu red cercana, segundo contacto y respuesta al "no", sin spam |
| [`modelos/estudo-de-caso.md`](modelos/estudo-de-caso.md) | el caso en una página: problema, cómo se midió, antes y después, lo que no funcionó, testimonio |
| [`modelos/pedido-de-indicacao.md`](modelos/pedido-de-indicacao.md) | solicitud de testimonio específico, permiso para publicar y solicitud de recomendación |
| [`mapa/automacoes-por-nicho.md`](mapa/automacoes-por-nicho.md) | 8 nichos × 3 automatizaciones simples, con el dolor, la pregunta de descubrimiento y qué medir |
| [`planilha/acompanhamento.csv`](planilha/acompanhamento.csv) | los 30 días: día, tarea, hecho, contactos, conversaciones, observaciones |
| [`ferramentas/placar.py`](ferramentas/placar.py) | lee la hoja de cálculo y muestra los días completados por semana, invitaciones, conversaciones y el próximo hito; `--teste` verifica el script |
| [`exemplo/ciclo-completo.md`](exemplo/ciclo-completo.md) | **ejemplo ficticio** de un ciclo completo en una clínica, del nicho a la propuesta, con los cálculos reales de la calculadora del kit Cuánto Cobrar |

## Cómo usarlo en 5 pasos

1. **Descarga el kit.** Botón verde "Code" → "Download ZIP" en GitHub, o `git clone https://github.com/linnoff88-dev/arckhe-desafio-30-dias`.
2. **Lee el ejemplo.** [`exemplo/ciclo-completo.md`](exemplo/ciclo-completo.md) muestra los 30 días completados (es ficticio).
3. **Marca el día 1 en tu agenda** y abre [`plano/semana-1.md`](plano/semana-1.md).
4. **Anota todos los días** en [`planilha/acompanhamento.csv`](planilha/acompanhamento.csv): "sim" en `feito`, cuántas invitaciones en `contatos`, cuántas conversaciones en `conversas`.
5. **Ejecuta el marcador al final de cada semana:** `python3 ferramentas/placar.py planilha/acompanhamento.csv`.

### Cómo abrir la hoja de cálculo

Ábrela mediante la importación para que las columnas no se junten en una sola:

- **Google Sheets:** Archivo → Importar → Subir → separador "Coma".
- **Excel en español:** Datos → Obtener datos → Desde el texto/CSV → delimitador "Coma".
- **LibreOffice:** Archivo → Abrir → marca "Coma".

Para que el marcador pueda leerla, guárdala de nuevo como CSV con las mismas 6 columnas. El marcador acepta coma o punto y coma como separador y la marca invisible que Excel a veces graba al inicio del archivo: **probado el 07/12/2026** con archivos armados en esos dos formatos (`--teste`). La ida y vuelta real por Excel y Google Sheets no se probó aquí; si el marcador rechaza el archivo, te dice cuál es el problema (encabezado, día faltante o número inválido). ¿Prefieres papel? Imprime los 4 archivos del plan y marca las casillas a mano; el marcador es opcional.

## El proceso, de principio a fin

🧠 = lo haces tú · ⚙️ = lo hace el script · 🤖 = el asistente de IA ayuda (opcional)

| # | Paso | Comando o dónde | Quién |
|---|---|---|---|
| 1 | Descargar el kit y verificar el marcador | `git clone https://github.com/linnoff88-dev/arckhe-desafio-30-dias` · `python3 ferramentas/placar.py --teste` | 🧠 ⚙️ |
| 2 | Elegir el nicho con las 3 preguntas y escribir la frase | `plano/semana-1.md` día 1 · `mapa/automacoes-por-nicho.md` | 🧠 |
| 3 | Hacer una lista de 20 contactos de tu red cercana | `plano/semana-1.md` días 2 y 3 | 🧠 |
| 4 | Enviar 20 invitaciones, una por persona | `modelos/mensagem-primeiro-contato.md` | 🧠 |
| 5 | Tener las conversaciones de descubrimiento y llenar la ficha | `roteiros/conversa-de-descoberta.md` | 🧠 |
| 6 | Elegir 1 problema e invitar al piloto | `plano/semana-2.md` día 14 | 🧠 |
| 7 | Escribir el alcance y obtener la autorización por escrito | `plano/semana-3.md` día 15 | 🧠 |
| 8 | Medir el antes | `plano/semana-3.md` día 16 | 🧠 |
| 9 | Armar, probar y entregar la solución pequeña | la herramienta que ya sabes usar | 🧠 🤖 |
| 10 | Medir el después, pedir testimonio y permiso | `plano/semana-4.md` días 23 y 24 · `modelos/pedido-de-indicacao.md` | 🧠 |
| 11 | Escribir el caso de estudio | `modelos/estudo-de-caso.md` | 🧠 🤖 |
| 12 | Hacer el cálculo y la propuesta de una página | [kit Cuánto Cobrar](https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/) | 🧠 ⚙️ |
| 13 | Enviar la propuesta y pedir recomendación | `plano/semana-4.md` día 29 | 🧠 |
| 14 | Revisar el marcador y planear los próximos 30 días | `python3 ferramentas/placar.py planilha/acompanhamento.csv` | ⚙️ 🧠 |

## Lo que el desafío no hace

**El desafío no garantiza un cliente.** Garantiza un método y constancia: 30 días con una tarea clara por día. Las conversaciones, el piloto y la propuesta son a donde te lleva el plan, pero dependen de que alguien diga que sí en el camino; el "sí" a la propuesta depende del cliente, de su momento y de tu precio. El ejemplo del kit es **ficticio** y termina con la propuesta enviada y todavía sin respuesta, porque ese es un final normal. Ningún número del kit es un dato de mercado: los números que valen son los que **tú** cuentes con tu cliente.

No uses el kit para envíos masivos, listas compradas ni contactos sacados de sitios web o grupos. Está hecho para tu red cercana, una persona a la vez.

## Cursos y kits relacionados

Para profundizar, gratis, en ARCKHÉ AI:

- **Ventas con IA 4 · De Cero al Primer Cliente:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/
  - clase "Olas, confianza y nicho" (semana 1): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/nicho/
  - clase "La auditoría de IA en 4 pasos" (alcance y autorización, semana 3): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/auditoria/
  - clase "El precio es una prueba" (semana 4): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/preco/
  - clase "Entregar, dar seguimiento y el plan de 30 días" (semanas 3 y 4): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-primeiro-cliente-v72/aulas/entrega/
- **Ventas con IA 2 · Playbook de Consultoría:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-consultoria-v72/
  - clase "La llamada de descubrimiento" (semana 2): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-consultoria-v72/aulas/call-descoberta/
  - clase "Solución y precio que escala" (línea base y piloto, semana 3): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/formacao-vendas-ia-consultoria-v72/aulas/solucao-preco/
- **Videos "Primer cliente con IA":** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/primeiro-cliente-com-ia/videos/
- **Kit Cuánto Cobrar** (semana 4): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
- **Kit Aparece en Google y en ChatGPT:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
- **Kit Prompt Fotógrafo:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
- **Kit Sin Aparecer:** https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/
- **Atiende Leads** (ejemplo de automatización para estudiar y adaptar): https://linnoff88-dev.github.io/arckhe-desafio-30-dias/guia/

Todo abierto y gratuito en [arckhe](https://linnoff88-dev.github.io/arckhe-desafio-30-dias).

## Licencia

MIT, © 2026 ARCKHÉ AI. Úsalo, adáptalo y compártelo libremente. Consulta [LICENSE](LICENSE).
