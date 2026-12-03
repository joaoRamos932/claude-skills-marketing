---
name: clientes
description: Monta en tu ordenador un agente de Claude cuyo único trabajo es conseguirte clientes (Harvey, open source, MIT) ya en español y para España. Hace 4 preguntas (qué vendes, cliente ideal, zona, tono), lo instala, lo configura, busca negocios de tu zona, lee sus webs y escribe a cada uno un email con un detalle real. Ningún email sale sin tu aprobación. Úsala cuando digan /clientes, «comenta CLIENTES», «el agente que consigue clientes», «Harvey» o «quiero que Claude me busque clientes».
---

# /clientes: un agente de Claude que te consigue clientes

Por debajo usa **Harvey** (github.com/ethanplusai/harvey, licencia MIT, de Ethan Rogers): busca negocios, lee sus webs,
escribe emails con algo real que ha visto, contesta las respuestas hasta la reunión y lo enseña todo en un panel
(`localhost:5555`). Funciona con el plan de Claude que ya pagas (Pro o Max), sin API aparte.
Esta skill añade lo nuestro: todo en español de España, las 4 preguntas, la configuración hecha y la seguridad (nada se
envía sin tu OK).

Rutas: Harvey → `~/Agentes/harvey` · perfil → `~/.claude/clientes/perfil.json` (plantilla `ref/perfil.json`) ·
configurador → `motor/configurar.py` · capa de idioma → `ref/espanol.md`.

Reglas que no se saltan nunca:
- `require_approval: true` siempre. No aprobar emails por el usuario, no `--approve-all`, no `harvey run` sin que lo pida.
- No inventar casos, cifras ni enlaces en el perfil: lo que no dé queda vacío.
- LinkedIn desactivado (automatizarlo incumple sus términos y pueden cerrarte la cuenta).
- Antes de enviar el primer email, enseñar el aviso legal del paso 06.

## 00 · Comprobar el equipo (silencioso)
- `python3 --version` y buscar un Python ≥ 3.11 (`python3.14`…`python3.11`, también en `/opt/homebrew/bin/`).
  En Mac, si solo hay 3.9: proponer `brew install python@3.13` (si no hay Homebrew, explicar cómo instalarlo y esperar).
- `git --version` y que `claude` esté logueado (lo está si te está leyendo esto desde Claude Code).
- Si ya existe `~/Agentes/harvey/.venv` y `~/.claude/clientes/perfil.json`: enseñar un resumen de 3 líneas y preguntar si
  quiere cambiar algo o seguir donde lo dejó (saltar a 04).

## 01 · Las 4 preguntas
AskUserQuestion en una tanda (opciones sacadas de lo que ya haya contado; siempre cabe «Otro»):
1. **Qué vendes**: el servicio o producto, el precio aproximado y el resultado que consigue (ej. «webs para restaurantes, 1.200 €, más reservas»).
2. **Cliente ideal**: tipo de negocio (restaurantes, clínicas, peluquerías, talleres, inmobiliarias, gimnasios…) y tamaño.
3. **Zona**: ciudad o ciudades (ej. «Madrid; Alcalá de Henares»). Harvey busca negocios de ahí en OpenStreetMap (gratis).
4. **Tono**: tú o usted, cercano o serio, y cómo firmas (tu nombre y tu empresa).
Después, en texto libre y opcional: tu web (para que Harvey aprenda tu producto), tu enlace de calendario (Calendly, Cal…)
y el objetivo (llamada de 15 min por defecto).

## 02 · Guardar el perfil
Escribir `~/.claude/clientes/perfil.json` siguiendo `ref/perfil.json`, con sus palabras literales.

## 03 · Instalar Harvey
```bash
mkdir -p ~/Agentes && git clone https://github.com/ethanplusai/harvey.git ~/Agentes/harvey   # si no existe
cd ~/Agentes/harvey && <python3.11+> -m venv .venv && .venv/bin/pip install -q -e .
cp -n .env.example .env
.venv/bin/python ~/.claude/skills/clientes/motor/configurar.py ~/Agentes/harvey ~/.claude/clientes/perfil.json
```
`configurar.py` rellena `harvey.yaml` (persona, producto, cliente ideal, zona España, horario Europe/Madrid, aprobación
obligatoria, LinkedIn apagado), añade a los prompts de Harvey la capa `ref/espanol.md` (escribir en español de España,
palabras que mandan a spam en español, línea de baja) y enseña a la búsqueda gratis los negocios en español
(restaurantes, bares, peluquerías, clínicas, fisios, gimnasios, talleres, inmobiliarias…: tabla `OSM_ES`). Es idempotente: se puede volver a lanzar al cambiar el perfil.
Si falla, enseñar el error y arreglarlo antes de seguir.

## 04 · Que aprenda tu negocio y busque negocios
```bash
cd ~/Agentes/harvey && source .venv/bin/activate
harvey train <su web>                 # solo si tiene web; si no, el perfil ya basta
harvey signals                        # enseñar las señales en lenguaje llano
harvey signals --confirm free         # las gratuitas (web lenta, sin reservas online, sin web móvil…)
harvey discover --city "<ciudad>, España" --estimate   # enseñar lo que costaría (0 € con OpenStreetMap)
harvey discover --city "<ciudad>, España"              # busca y lee las webs (gratis)
```
Contar el resultado en una frase: «He encontrado 41 negocios en Madrid y he leído sus webs; 12 encajan con tu cliente ideal».
Si OpenStreetMap trae pocos negocios de ese sector en esa ciudad, decirlo y proponer otra ciudad cercana o
`harvey discover --providers` (fuentes de pago, céntimos por cada mil). Si sale «has no category for…», ese tipo de
negocio no está en `OSM_ES`: añadirlo en `motor/configurar.py` con su etiqueta de OpenStreetMap y relanzar el configurador.
Si sale «502 Bad Gateway» o «429», es el servidor gratuito saturado: esperar un minuto y repetir (no es que no haya negocios).

## 05 · El panel
`harvey dashboard` en segundo plano y abrir `http://localhost:5555`. Explicar: «Today» (lo que espera tu OK), las señales,
los negocios y la «Outbox» (emails escritos esperando tu aprobación, uno a uno).

## 06 · El correo (cuando quiera enviar)
Sin buzón Harvey ya busca, puntúa y escribe; para ENVIAR y leer respuestas necesita uno. Guiar paso a paso:
- Un buzón en un **dominio secundario** (ej. `tuempresa-equipo.com`, nunca el principal), con SPF, DKIM y DMARC.
- **Calentarlo 2–4 semanas** antes de enviar en frío y empezar con pocos al día (`max_daily_sends` bajo).
- Gmail/Workspace: crear el cliente OAuth (lo explica `.env.example`) y `harvey gmail auth`. Microsoft 365: `docs/microsoft365.md`.
- Un verificador de emails (Reoon tiene plan gratis) en `.env`: sin él, Harvey marca las direcciones como «guess» y no envía.
**Aviso legal (enseñarlo tal cual):** en España la LSSI pide consentimiento previo para enviar comunicaciones comerciales
por email, también a empresas, y el RGPD aplica a los datos de contacto de personas. Escribe solo a direcciones
profesionales publicadas por el propio negocio, identifícate siempre y ofrece la baja en cada email (la capa en español ya
la añade). Si vas a hacerlo a escala, consúltalo con tu asesor.

## 07 · Arrancar
Solo cuando él lo pida: `harvey run` (un ciclo cada 15 min, respeta horas de silencio 22:00–07:00 de Madrid).
Botón de pánico: `harvey sending pause`. Dejarle apuntados los comandos de uso diario:
`harvey dashboard` (panel) · `harvey outbox` (aprobar) · `harvey status` · `harvey sending pause|resume`.

## 08 · Cierre
Resumen en 4 líneas: dónde está Harvey, cuántos negocios ha encontrado, cuántos emails esperan su OK y qué le falta
(buzón, verificador o calentamiento). Recordarle que **ningún email sale sin que lo apruebe**.
