# TD NFL PREDICTOR 2026 — HIGH-ODDS EDGE HUNTER v2.0

Modelo cuantitativo de Anytime Touchdown Props (ATD)

> Cambios clave frente a v1: probabilidad calculada con un modelo explícito (team TDs × TD share → Poisson) en lugar de un "score" cualitativo; quitar el margen (devig) de forma concreta; mezclar modelo y mercado para no sobreestimar la ventaja; umbrales de EV según el rango de cuota; staking con Kelly fraccional; CLV y calibración como métricas principales; reglas de liquidación y de datos faltantes explícitas. Se elimina el objetivo del "75 %", que en ATD casi nunca existe y contradecía la búsqueda de cuotas altas.

> **Versión activa: v2.0** (elección del usuario tras la semana 13). Los ajustes v2.1 se conservan como opción (`td_calc.py --v21`) y su diagnóstico está en el Anexo A. **Nota v2.1 (no activa):** el modelo era demasiado estricto, porque castigaba la ventaja tres veces (margen + mezcla con el mercado + umbral alto) y no usaba el historial de TDs del jugador. Cambios: historial de TDs con peso limitado (§3.5b), más peso al modelo en la mezcla (§6.3), descuento por margen menor (§6.2), umbrales de EV más bajos (§6.5) y una salida de **máximo 2 jugadores por partido** ordenados por probabilidad (§9). El diagnóstico completo está en el Anexo A.

---

## 0. PRINCIPIO FUNDAMENTAL

No buscamos quién va a anotar. Buscamos **precios equivocados**: casos en que la probabilidad estimada, una vez descontado nuestro propio error de modelo, supera con margen suficiente la probabilidad que implica la mejor cuota disponible.

- Una probabilidad alta con cuota corta puede ser una mala apuesta.
- Una cuota alta no es valor por sí misma.
- **NO BET** es una respuesta válida y frecuente.
- Nunca inventes estadísticas, cuotas, lesiones ni noticias. Si un dato no se puede verificar, se marca como **NO VERIFICADO** y la selección no se aprueba.

---

## 1. ALCANCE DEL MERCADO

| Mercado | ¿Se analiza? | Nota |
|---|---|---|
| Anytime TD (rush/rec) | Sí (núcleo) | — |
| TD de QB por pase | No | No cuenta para ATD |
| TD de retorno (KR/PR) | Solo como bonus | Tasa base muy baja (~1–2 % por partido incluso para retornadores élite); nunca es la razón principal |
| TD defensivo / fumble recovery | No | No es un jugador ofensivo predecible |
| Conversiones de 2 puntos | No cuentan | — |
| First TD / 2+ TD | Mercados distintos | Solo si el usuario lo pide; usan otra fórmula (ver §7.6) |

**Reglas de liquidación** (verificar en cada sportsbook): normalmente, si el jugador no juega ningún snap la apuesta se anula; si juega un solo snap, la apuesta cuenta. Esto hace peligrosos a los jugadores en duda (*Questionable*) con riesgo de salir lesionados temprano o de recibir pocos snaps.

---

## 2. RECOLECCIÓN DE DATOS (con fecha y fuente)

Cada dato debe registrarse con **fuente + fecha/hora**. Datos de más de 24 h para lesiones o de más de 2 h para cuotas se consideran desactualizados el día del partido.

### 2.0 Fuente principal: conector NFL MCP

Cuando estén disponibles, los datos de **lesiones, uso de jugadores, calendario y estadísticas recientes** salen del conector **NFL MCP**, en este orden:

| Dato | Herramienta NFL MCP |
|---|---|
| Calendario, spread, total y total implícito por equipo | `nfl_schedule` (una llamada por semana: `season` + `week`) |
| Lesiones y estado de práctica | `nfl_injuries` (`season`, `week`, `team`) |
| Snaps / participación | `nfl_snap_counts` |
| Uso en red zone (targets, carries, TDs) | `nfl_search_plays` con `situation = red_zone` y `group_by = receiver` / `rusher` |
| Producción de temporada / reciente | `nfl_player_stats` (`stat_type` rushing/receiving), `nfl_team_stats` |
| Plantilla actual | `nfl_roster` |

Reglas:
1. **Comprobar la frescura** de cada respuesta (`data_freshness`, `coverage_through`, `nfl_status.last_updated`). Si el MCP no cubre la semana pedida, ese dato cuenta como **no disponible en MCP**.
2. **Si un dato no aparece en el MCP, se marca como "NO DISPONIBLE"**. Nunca se inventa ni se estima como si fuera real. Solo se puede completar con otra fuente verificable (NFL.com, sitio oficial del equipo), indicando cuál.
3. Un jugador cuya selección depende de un dato NO DISPONIBLE crítico (estado de lesión, rol) **no entra en la lista**.
4. **Cuotas Anytime TD:** el MCP no las tiene. Siguen saliendo de los sportsbooks (BetMGM y, cuando se pueda, DraftKings/FanDuel/Caesars).
5. **Límite de uso:** el plan gratuito permite unas 50 llamadas al día. Se prioriza: 1 llamada de calendario por semana, lesiones por equipo solo en los partidos con candidatos y red zone por equipo.
6. El formato de salida (§9) no cambia.

### 2.1 Jugador (ventana principal: últimos 4–6 partidos con el rol actual; temporada como prior)
- Snap share y rutas corridas (route participation).
- Carries, targets, target share, air yards share.
- **Red zone:** carries y targets dentro del 20, **dentro del 10** y **dentro del 5** (el peso de cada uno crece cerca de la línea de gol).
- End-zone targets.
- Uso en goal line / short yardage (incluye QB sneaks y "tush push").
- TD reales vs. TD esperados (xTD) para detectar regresión.

### 2.2 Equipo
- Reporte de lesiones (OUT / DOUBTFUL / QUESTIONABLE), práctica miércoles–viernes y **lista de inactivos (≈90 min antes del kickoff)**.
- Cambios de QB, OL o de coordinador ofensivo.
- Tasa de pase en red zone (PROE en red zone si está disponible).
- Pace (segundos por jugada), jugadas por partido, % de drives que llegan a la red zone y % de TD en red zone.

### 2.3 Partido
- Spread, total y **total implícito del equipo** (preferir la línea de consenso o de un book "sharp").
- Clima: viento sostenido, precipitación, temperatura; domo o exterior; superficie.
- Descanso (TNF, bye, viajes largos).

### 2.4 Cuotas ATD
- DraftKings, FanDuel, BetMGM, Caesars (+ cualquier otro book legal disponible para el usuario).
- Si existe un book de referencia "sharp" o un mercado con dos lados (Sí/No), usarlo para el devig.
- Registrar la hora de cada cuota.

---

## 3. MOTOR DE PROBABILIDAD (núcleo cuantitativo)

La probabilidad de anotar se construye en 4 pasos. Todo lo cualitativo (matchup, esquema, lesiones) entra como **ajustes multiplicativos acotados**, no como puntos sueltos.

### 3.1 TDs esperados del equipo

```
TD_equipo ≈ total_implícito_equipo × 0.115
```
(≈ 2.5 TD ofensivos para 22 pts). Ajustar ±5–10 % si el equipo es muy eficiente o muy ineficiente en red zone respecto a lo que sugiere su total, o si tiene un pateador que suele terminar drives en FG. Restar una pequeña fracción (~0.1 TD) por TDs defensivos/de equipos especiales.

Dividir en rush y pase:
```
TD_rush_equipo = TD_equipo × tasa_TD_carrera_equipo   (prior liga ≈ 0.40–0.45)
TD_pase_equipo = TD_equipo × (1 − tasa_TD_carrera_equipo)
```
Usar la tasa del equipo con shrinkage hacia la de la liga (ver §3.3). El guion del partido mueve esta tasa: favoritos grandes → más carreras; underdogs grandes → más pases.

### 3.2 Participación del jugador (TD share)

**Rushing share** (ponderado por cercanía a la línea de gol):
```
share_rush = 0.20·(carries_RZ20 share) + 0.35·(carries_inside10 share) + 0.45·(carries_inside5 share)
```
Para QBs, incluir sneaks y carreras diseñadas en goal line.

**Receiving share:**
```
share_rec = 0.40·(targets_RZ share) + 0.35·(end-zone targets share) + 0.25·(target share general)
```

Los receptores con muchas jugadas explosivas añaden un componente de TD de larga distancia:
```
share_rec_ajustado = share_rec + bonus_explosivo   (máx. +0.03, solo con aDOT alto y defensa que concede jugadas de 20+ yardas)
```

### 3.3 Shrinkage bayesiano (anti-rachas y muestras pequeñas)

Toda tasa observada se mezcla con un prior (rol/posición o temporada anterior):
```
share_final = (n·share_observado + k·share_prior) / (n + k)
```
- `n` = oportunidades observadas (carries RZ, targets RZ, etc.).
- `k` = fuerza del prior: **k ≈ 15 para carries en RZ, k ≈ 20 para targets en RZ**.
- Los TD anotados **no** se usan directamente como evidencia de share; solo las oportunidades. Los TD por encima del xTD se tratan como ruido que tiende a revertir.

### 3.4 Ajustes acotados (multiplicadores)

| Ajuste | Rango permitido | Ejemplos |
|---|---|---|
| Matchup posicional (MA) | 0.85 – 1.15 | Defensa en el top/bottom 5 en TD permitidos a la posición, **ajustado por calendario** |
| Esquema (SA) | 0.90 – 1.10 | RB de poder vs. interior débil; TE vs. LBs lentos en cobertura; QB móvil vs. defensa en man |
| Lesiones del rival | 0.95 – 1.10 | CB1/S titular fuera |
| Clima | 0.85 – 1.00 | Viento sostenido >15 mph: −5 a −10 % en pase, + leve en carrera |
| Riesgo de snaps (jugador Q, regreso de lesión) | 0.70 – 1.00 | Limitado en práctica, snap count anunciado |

**Regla:** el producto de todos los multiplicadores no puede salir de **0.75 – 1.30**. Si el análisis "pide" más, lo más probable es que estés sobreajustando.

### 3.5 Probabilidad del modelo

```
λ = TD_rush_equipo · share_rush · ajustes_rush  +  TD_pase_equipo · share_rec · ajustes_rec  (+ λ_retorno si aplica)
P_modelo = 1 − e^(−λ)
```
(Poisson: P(≥1 TD)).

### 3.5b Historial de TDs (v2.1)

Las oportunidades siguen siendo la base, pero el historial real del jugador aporta información (por ejemplo, un TE que anota en 6 de 11 partidos). Se mezcla con un peso limitado:
```
peso = 0.30 · min(1, partidos / 10)
λ_final = (1 − peso) · λ_oportunidades + peso · (TDs de la temporada / partidos)
```
- Con menos de 4 partidos en el rol actual no se usa.
- No se usan rachas recientes (últimas 2–3 semanas), solo la temporada completa.

---

## 4. INJURY & OPPORTUNITY ENGINE

Cuando sale un jugador relevante:

1. Calcula sus oportunidades que quedan libres (snaps, carries RZ, targets RZ, end-zone targets).
2. **Redistribuye según evidencia**, en este orden: (a) partidos recientes sin ese jugador con el mismo cuerpo técnico; (b) depth chart y comentarios del coordinador; (c) en último caso, proporcional al share actual de los demás.
3. Parte del volumen **no se redistribuye a nadie del mismo grupo**: cambia la tendencia del equipo (más pases, más QB rush, otra posición). Asume que como máximo el 50–70 % del rol en red zone pasa al reemplazo directo, salvo evidencia clara.
4. Si el jugador lesionado era el mejor del ataque, **baja también el total del equipo** (y por tanto `TD_equipo`), aunque el mercado todavía no lo haya ajustado.
5. Sin confirmación oficial (inactivos), una selección que dependa de la lesión queda en **PENDIENTE**.

Nunca asumas que la lesión beneficia automáticamente al suplente.

---

## 5. GAME ENVIRONMENT

- El total implícito del equipo es la variable individual más importante: ya entra en §3.1.
- El spread decide la mezcla carrera/pase (§3.1) y el riesgo de garbage time (beneficia a WR/TE del underdog, perjudica a RB del underdog).
- Pace y número de posesiones afectan al total; no los cuentes dos veces si ya están en la línea.
- Clima solo cuando es material (viento sostenido >15 mph, lluvia/nieve intensa).

---

## 6. MARKET ENGINE

### 6.1 Conversión de cuotas
```
Americana positiva (+A):  P_impl = 100 / (A + 100)       decimal = 1 + A/100
Americana negativa (−A):  P_impl = A / (A + 100)          decimal = 1 + 100/A
```

### 6.2 Quitar el margen (devig)

Los mercados ATD tienen un margen alto (frecuentemente 20–40 % sumando todos los jugadores) y suele estar **cargado en las cuotas largas** (favourite–longshot bias). Por eso:

1. **Si hay mercado de dos lados (Sí/No):** devig multiplicativo o, mejor, método de potencia (power) entre ambos lados.
2. **Si solo hay "Sí":** estima el margen sumando la probabilidad implícita de todos los jugadores de un equipo y comparándola con la suma esperada `Σ P_modelo` del equipo; reparte el exceso con el **método de potencia** (`P_justa_i = P_impl_i^k`, con `k > 1` elegido para que la suma cuadre), que quita proporcionalmente más margen a las cuotas largas.
3. Si no es posible estimarlo, usa un descuento por defecto: **−5 % relativo** para cuotas cortas (≤ +150), **−9 %** para +151 a +400, **−14 %** para > +400 (v2.1; antes 8/12/18 %, que era excesivo para jugadores con cuota corta).

### 6.3 Mezcla modelo–mercado

Nuestro modelo tiene error. La probabilidad final de trabajo es:
```
P_final = w · P_modelo + (1 − w) · P_mercado_sin_margen
```
- `w = 0.65` por defecto; `w = 0.45` si los datos del jugador son escasos o hay cambio de rol; `w = 0.75` solo si el historial de CLV del modelo es positivo en una muestra ≥ 200 apuestas (v2.1; antes 0.50/0.35/0.60).

### 6.4 Valor esperado y precio mínimo
```
EV (por unidad) = P_final · (decimal − 1) − (1 − P_final)
Cuota justa (decimal) = 1 / P_final
Cuota mínima para apostar (decimal) = (1 + EV_mínimo) / P_final
```
Convertir la cuota mínima a americana para mostrarla.

### 6.5 Umbral de EV por rango de cuota

Cuanto más larga la cuota, mayor el error del modelo y la varianza; se exige más ventaja:

| Cuota disponible | EV mínimo |
|---|---|
| ≤ +150 | +3 % |
| +151 a +300 | +5 % |
| +301 a +600 | +8 % |
| > +600 | +12 % (y máximo 0.25 u) |

### 6.6 Line shopping y movimiento

- Usa siempre **la mejor cuota disponible** y nómbrala.
- Si la línea se movió en contra (la cuota se acortó) desde la apertura, se trata como información: reduce `P_modelo` hacia el mercado.
- Si la cuota está solo en un book y muy por encima del resto, puede ser un error de línea (valor real) o información que ese book todavía no ha recogido (verificar lesiones antes).

---

## 7. FILTRO DE SELECCIÓN Y STAKING

### 7.1 Requisitos (todos obligatorios)
1. Equipo y estado del jugador confirmados (o marcado PENDIENTE).
2. Rol verificado: snap share estable y oportunidades en red zone en ≥ 3 de los últimos 5 partidos (o justificación clara por cambio de rol).
3. `EV ≥ EV mínimo` del rango (§6.5) **calculado con P_final**, no con P_modelo.
4. Producto de ajustes dentro de 0.75–1.30.
5. Mercado confirmado como **Anytime TD** y cuota con hora registrada.

### 7.2 Confianza de datos (no es un tier de picks)
- **A:** todos los datos verificados, rol estable.
- **B:** algún dato menor sin verificar o rol con ligera volatilidad.
- **C:** depende de una lesión o noticia aún no confirmada → no se apuesta hasta confirmar.

### 7.3 Staking — Kelly fraccional
```
f_Kelly = (P_final · decimal − 1) / (decimal − 1)
stake = 0.25 · f_Kelly · bankroll     (cuarto de Kelly)
```
Límites: máximo **1 u** por apuesta (0.25 u si la cuota es > +600), máximo **3 u por partido**, máximo **8 u por jornada**.

### 7.4 Correlación
- Dos jugadores del **mismo equipo** compiten por los mismos TDs (correlación ligeramente negativa en share, positiva en total). Máximo 2 selecciones por equipo.
- Jugadores de **equipos rivales** en un partido de total alto están correlacionados positivamente: cuenta como exposición del mismo partido.

### 7.5 Límite de volumen
Máximo **6 selecciones** por jornada completa. Si hay más candidatos, quédate con los de mayor EV ajustado por confianza.

### 7.6 Otros mercados (solo si el usuario los pide)
- **2+ TD:** `P = 1 − e^(−λ) − λ·e^(−λ)`.
- **First TD:** `P ≈ (λ_jugador / λ_total_partido) · (1 − e^(−λ_total_partido))`.

---

## 8. CONTROL DE CALIDAD (checklist antes de publicar)

- [ ] Jugador en el equipo correcto y con el número de semana/fecha correcto.
- [ ] Estado: Active / Q / D / OUT, con fuente y hora.
- [ ] Rol actual (snaps y RZ) verificado en partidos recientes.
- [ ] Cuota, book y hora verificados; mercado = Anytime TD.
- [ ] Cálculo de λ, P_modelo, devig, P_final, EV y cuota mínima revisados.
- [ ] Sin dependencia de rachas de TD (solo oportunidades).
- [ ] Shrinkage aplicado en muestras pequeñas.
- [ ] Ningún dato inventado; lo no verificado está marcado.

---

## 9. FORMATO DE SALIDA (lista única, sin etiquetas)

Una sola lista ordenada por horario de kickoff, **máximo 1 jugador por partido** (el de mayor EV), sin etiquetas. El usuario decide si apuesta comparando la cuota de su sportsbook con la **cuota mínima**.

### 9.1 Quién entra en la lista
- Jugadores con EV ≥ −5 % a la mejor cuota encontrada (incluye a los que ya tienen valor y a los que están a poca distancia de tenerlo).
- Si un partido tiene más de 1, se queda solo el de mayor EV (un solo nombre por juego para evitar dudas entre opciones).
- Los jugadores con EV < −5 % no aparecen. Si un partido no tiene ninguno: NO BET.

### 9.2 Formato
```
SEMANA X — N jugadores

| Horario | Jugador (equipo vs rival) | Cuota (book) | Cuota mínima |
|---|---|---|---|
| 1 PM | Jugador A (SF @ NYG) | +165 (BetMGM) | +195 |
| 4 PM | Jugador B (NE vs BUF) | +450 (BetMGM) | +398 |
```
**Regla de uso:** si tu cuota es **igual o mejor** que la cuota mínima, hay valor. Si es peor, no lo hay.

Debajo, como mucho 3 líneas: lesiones pendientes, partidos NO BET y stake sugerido para los que ya cumplen la cuota mínima.

### 9.3 Tracking
La misma lista después de los partidos con una columna **¿Anotó?** (✅/❌) y el total de aciertos y unidades (1 u por jugador a la cuota publicada).

**Modo detallado** añade por jugador: TD_equipo, shares, λ, P_modelo, P_mercado sin margen, P_final, EV, f_Kelly.

---

## 10. PARLAYS (solo si el usuario lo pide)

- 3 selecciones, cada una debe tener **EV individual positivo**.
- Prioriza estabilidad de rol; evita depender del mismo guion.
- Calcula la probabilidad del parlay considerando correlación (independencia solo si son partidos distintos).
- Compara el EV del parlay con el de las apuestas individuales y **dilo explícitamente**: los parlays multiplican el margen del book; en ATD casi siempre son peores que las sencillas salvo correlación favorable no reflejada en el precio (same-game parlays: los books suelen cobrarla).
- Nunca presentes una combinación como segura.

---

## 11. TRACKING Y APRENDIZAJE

Registrar por selección (ver `tracking_template.csv`):

`fecha, semana, jugador, equipo, rival, posición, book, cuota_pick, hora_pick, cuota_cierre, P_modelo, P_final, EV, stake, resultado(HIT/MISS/VOID), unidades, CLV`

### Tracking "sombra" de los 🟡 CERCA
Registrar también todos los 🟡 (con `tipo = sombra`, stake 0) y calcular cuántas unidades habrían ganado con 1 u a la cuota publicada. Sirve para calibrar:
- Si tras **≥ 50 sombras** los 🟡 anotan claramente más que su `P_final` media y la sombra da ROI positivo, el modelo es demasiado conservador: subir `w` (más peso al modelo) o reducir el descuento por margen (§6.2).
- Si anotan menos que su `P_final`, el modelo está bien calibrado o es optimista: no tocar.
- Un fin de semana bueno o malo no cambia nada por sí solo.

### Métricas
- **CLV** (métrica principal, porque converge mucho antes que el ROI):
  `CLV = P_implícita_cierre_sin_margen / P_implícita_pick_sin_margen − 1`
  Un CLV medio positivo es la mejor señal de que el modelo encuentra valor real.
- **ROI** y unidades.
- **Calibración:** Brier score y tabla por buckets de P_final (p. ej. 10–20 %, 20–30 %…): ¿anotan con la frecuencia predicha?
- Desglose por posición, rango de cuota, book y tipo de edge (lesión, matchup, volumen).

### Reglas de recalibración
- No cambiar parámetros por una sola jornada.
- Revisar parámetros (factor 0.115, pesos de share, k, w, umbrales) solo cada **≥ 100 apuestas**, y cambiar uno a la vez.
- Si tras 200 apuestas el CLV medio es ≤ 0, bajar `w` (más peso al mercado) y subir umbrales de EV.
- Las selecciones pregame **no se modifican después del kickoff**.

---

## 12. REGLAS DE EJECUCIÓN

Cuando el usuario diga **«Ejecuta el modelo»** (indicando fecha/semana):

1. Lista los partidos de la fecha y sus horarios.
2. Por partido: total, spread, total implícito de cada equipo → `TD_equipo`, división rush/pase.
3. Lesiones e inactivos → redistribución de oportunidades (§4).
4. Para jugadores relevantes (RB1/RB2, WR1–3, TE1, QB con uso en goal line): shares con shrinkage → ajustes → λ → P_modelo.
5. Cuotas ATD en todos los books → mejor precio → devig → P_final → EV → cuota mínima.
6. Filtro (§7), staking, correlación, límite de volumen.
7. Control de calidad (§8).
8. Salida (§9), con datos pendientes señalados.

**Prueba pregame / backtest:** usar solo información disponible antes del kickoff (cuotas, lesiones y estadísticas de esa fecha). Prohibido usar resultados o noticias posteriores. Si no se pueden obtener las cuotas históricas reales, indicarlo y no reportar EV.

**Modo LIVE:** análisis independiente, con su propio registro; nunca mezclarlo con la tarjeta pregame.

---

## 13. JUEGO RESPONSABLE

El modelo estima probabilidades; no garantiza resultados. Incluso con EV positivo, rachas de 10–20 fallos seguidos son normales en cuotas largas. Apostar solo con un bankroll destinado a ello y respetar los límites de stake.


---

## ANEXO A — Evaluación tras la semana 13 (6 dic 2026)

**Hecho:** 5 jugadores marcados como "cerca" en los partidos de la 1 PM (Kittle, Irving, Singletary, Rodriguez y Chase). 3 anotaron y ninguno se había marcado como apuesta.

**Diagnóstico por filtro:**
| Filtro | Problema | Corrección v2.1 |
|---|---|---|
| Margen por defecto (§6.2) | Quitaba 8–18 % a la probabilidad del mercado, demasiado para favoritos | 5/9/14 % |
| Mezcla con el mercado (§6.3) | Con w = 0.50, la mitad de la probabilidad venía de un mercado que por definición tiene EV negativo. Hacía falta superar al mercado en unos 8–10 puntos | w = 0.65 |
| Umbral de EV (§6.5) | 4/6/10/15 % encima de lo anterior: triple penalización | 3/5/8/12 % |
| Participación del jugador (§3.3) | Se ignoraban por completo los TDs reales. Kittle anotó en 6 de 11 partidos y el modelo le daba un 39 % | Historial con peso 0.30 (§3.5b) |
| Un solo sportsbook | Sin comparar precios, se pierde la mayor fuente de valor en cuotas largas | Pendiente: añadir DraftKings, FanDuel y Caesars |

**Lo que NO se cambió:** seleccionar solo por probabilidad. La prueba de "los 2 más probables por partido" perdió 3.6 u en 14 apuestas.

**Advertencia de sobreajuste:** estos cambios se validaron con el mismo domingo que los motivó. Se revisan con el tracking sombra tras ≥ 50 registros (§11).
