# SOCCER ORACLE v7.0 ve 12 victorias locales

Hay datos de xG (goles esperados) de la temporada 2026-27 de al menos uno de los dos equipos en los 22 partidos de Premier League, LaLiga y Serie A que este análisis cubre el sábado 12 y el domingo 13 de diciembre de 2026, pero su calidad varía mucho. **La Premier tiene xG y xGA (goles esperados en contra) para los 18 equipos** según la tabla Opta de Squawka, que cubre 14 jornadas. **La Serie A tiene xG a 14 jornadas para casi todos**, pero falta el xGA de varios equipos, y **LaLiga solo tiene xG de 8 de los 14 equipos** a través de una única fuente sin verificar. Al pasar estos datos por SOCCER ORACLE v7.0 salen **12 victorias locales, 3 victorias visitantes, 1 partido parejo con ligera ventaja visitante y 6 empates**. El único pronóstico de confianza alta es **Málaga 0-2 Barcelona (70,4 % para el Barça)**. Le siguen, con confianza media, Inter 2-0 Torino (65,3 %), Real Madrid 2-0 Osasuna (60,6 %), Villarreal 2-1 Rayo (57,7 %), Real Sociedad 1-0 Getafe (55,4 %) y Manchester City 1-0 Chelsea (53,6 %). Usar xG en vez de goles cambia la lectura de varios partidos: el modelo da como favorita a la Roma en el derbi aunque la Lazio es líder, ve parejo el Napoli–Milan aunque el Milan saca 14 puntos al Napoli, y da ventaja al City sobre un Chelsea que marca mucho más de lo que genera. Hay dos salvedades importantes. Primera: **todas las cifras salen de fragmentos de buscador**, porque las webs de estadísticas estaban bloqueadas por la red. Segunda: **12 de los 22 pronósticos tienen confianza baja**. Cagliari–Venezia y Levante–Alavés quedan fuera porque ya habían empezado cuando se ejecutó el modelo.

**Cómo leer las tablas.** *Grado B* = hay xG y xGA de los dos equipos. *Grado C+* = el xG es parcial y el modelo usó goles para lo que faltaba. Las probabilidades se dan en el orden local / empate / visitante. Hora ET = UTC−5. Los pronósticos salen del registro del modelo (`/home/user/restai-hub/registro/2026-12-12_13_xg_v7.csv`).

## Sábado 12: el Barça es el único favorito claro del día

| Hora ET / UTC | Liga | Partido | Resultado | Marcador | Prob. 1 / X / 2 | Confianza | Grado |
|---|---|---|---|---|---|---|---|
| 10:00 / 15:00 | PL | Liverpool – Leeds | Empate | 1-1 | 36,5 / 29,6 / 33,8 % | Baja | B |
| 10:00 / 15:00 | PL | Fulham – Brentford | Gana Fulham | 2-1 | 41,5 / 27,8 / 30,8 % | Baja | B |
| 10:00 / 15:00 | PL | Ipswich – Newcastle | Empate | 1-1 | 35,4 / 29,0 / 35,7 % | Baja | B |
| 10:15 / 15:15 | LaLiga | Villarreal – Rayo Vallecano | Gana Villarreal | 2-1 | 57,7 / 23,0 / 19,3 % | Media | C+ |
| 12:00 / 17:00 | Serie A | Lecce – Sassuolo | Gana Lecce | 2-1 | 48,3 / 26,0 / 25,7 % | Media | C+ |
| 12:30 / 17:30 | PL | Manchester City – Chelsea | Gana Manchester City | 1-0 | 53,6 / 25,6 / 20,8 % | Media | B |
| 12:30 / 17:30 | LaLiga | Málaga – Barcelona | Gana Barcelona | 0-2 | 10,8 / 18,8 / 70,4 % | **Alta** | B |
| 14:45 / 19:45 | Serie A | Como – Bologna | Gana Como | 1-0 | 39,0 / 28,4 / 32,6 % | Baja | B |
| 15:00 / 20:00 | LaLiga | Real Betis – Racing de Santander | Gana Betis | 2-1 | 52,3 / 23,7 / 24,0 % | Media | C+ |

**Excluidos el sábado:** Cagliari – Venezia (Serie A, 09:00 ET / 14:00 UTC) y Levante – Alavés (LaLiga). Los dos ya estaban en juego cuando se ejecutó el modelo, así que no tienen pronóstico.

## Domingo 13: el xG inclina el derbi de Roma hacia la Roma

| Hora ET / UTC | Liga | Partido | Resultado | Marcador | Prob. 1 / X / 2 | Confianza | Grado |
|---|---|---|---|---|---|---|---|
| 06:30 / 11:30 | Serie A | Lazio – Roma | Gana Roma | 1-2 | 32,6 / 26,1 / 41,4 % | Baja | B |
| 08:00 / 13:00 | LaLiga | Atlético de Madrid – Valencia | Gana Atlético de Madrid | 1-0 | 47,0 / 28,3 / 24,6 % | Media | C+ |
| 09:00 / 14:00 | PL | Arsenal – Bournemouth | Gana Arsenal | 1-0 | 42,1 / 29,5 / 28,4 % | Baja | B |
| 09:00 / 14:00 | PL | Brighton – Everton | Gana Brighton | 2-1 | 48,7 / 25,9 / 25,4 % | Media | B |
| 09:00 / 14:00 | PL | Sunderland – Nottingham Forest | Empate | 1-1 | 31,9 / 30,2 / 38,0 % | Baja | B |
| 09:00 / 14:00 | Serie A | Inter – Torino | Gana Inter | 2-0 | 65,3 / 20,7 / 14,0 % | Media | C+ |
| 10:15 / 15:15 | LaLiga | Deportivo – Athletic Club | Empate | 1-1 | 36,1 / 28,7 / 35,2 % | Baja | C+ |
| 11:30 / 16:30 | PL | Coventry – Aston Villa | Empate | 1-1 | 35,3 / 28,5 / 36,2 % | Baja | B |
| 12:00 / 17:00 | Serie A | Parma – Fiorentina | Gana Fiorentina | 1-2 | 31,9 / 27,2 / 40,9 % | Baja | C+ |
| 12:30 / 17:30 | LaLiga | Real Sociedad – Getafe | Gana Real Sociedad | 1-0 | 55,4 / 28,3 / 16,3 % | Media | C+ |
| 14:00 / 19:00 | PL | Crystal Palace – Manchester United | Partido parejo, ligera ventaja del Manchester United | 1-2 | 34,3 / 26,5 / 39,2 % | Baja | B |
| 14:45 / 19:45 | Serie A | Napoli – Milan | Empate | 1-1 | 37,1 / 27,7 / 35,2 % | Baja | C+ |
| 15:00 / 20:00 | LaLiga | Real Madrid – Osasuna | Gana Real Madrid | 2-0 | 60,6 / 22,3 / 17,1 % | Media | C+ |

**Qué significa "Empate" en este modelo.** En los seis empates pronosticados, el empate no siempre es el resultado individual más probable. En Sunderland–Forest, por ejemplo, Forest tiene un 38,0 % y el empate un 30,2 %. Lo que el modelo dice en realidad es que **no hay un favorito claro**: los goles esperados de los dos equipos (λ) están casi igualados, y el 1-1 es el marcador más probable. En este archivo, el modelo elige un ganador cuando la diferencia de λ entre los dos equipos es de 0,16 o más (Como–Bologna: 1,41 frente a 1,25). Con diferencias de 0,12 o menos pronostica empate o "partido parejo". Crystal Palace–United es el caso límite (1,44 frente a 1,54). Comprobación propia: con las λ del archivo, una distribución de Poisson reproduce las tres probabilidades de cada partido con 1 a 3 puntos de diferencia, y la diferencia va siempre hacia más empates. Eso apunta a un pequeño ajuste del empate dentro del modelo, aunque no está documentado.

## Notas breves por partido

### Sábado

**Liverpool – Leeds (1-1, empate).** Los dos equipos tienen números de fondo casi iguales en Squawka/Opta. Liverpool suma 23,48 xG y 18,25 xGA; Leeds, 20,59 y 14,88, con el segundo mejor diferencial de xG de los ocho equipos del sábado (+5,71) ([Squawka](https://www.squawka.com/en/features/premier-league-xg-table/)). Leeds compensa con defensa lo que Liverpool pone en ataque (λ 1,28 frente a 1,21).

**Fulham – Brentford (2-1, gana Fulham).** En la clasificación, Brentford va 6º y Fulham 16º. Aun así, el xG favorece al Fulham: Brentford ha marcado 26 goles con solo 20,84 xG (+5,16) y concede 21,98 xGA, la cifra más alta de su partido ([Squawka](https://www.squawka.com/en/features/premier-league-xg-table/)).

**Ipswich – Newcastle (1-1, empate).** Ipswich tiene el peor diferencial de xG de los equipos analizados (−10,21). Newcastle tampoco va bien (−4,34). Las λ salen idénticas (1,29 cada uno), así que el partido queda sin favorito ([Squawka](https://www.squawka.com/en/features/premier-league-xg-table/)).

**Villarreal – Rayo (2-1, gana Villarreal).** Es un partido de grado C+. El Villarreal tiene xG, pero con dos valores que se contradicen (26,78 y 18,98). El Rayo no tiene xG de la temporada en ninguna fuente encontrada ([oddalerts](https://www.oddalerts.com/xg/la-liga)). La confianza media se apoya en buena parte en goles.

**Lecce – Sassuolo (2-1, gana Lecce).** Grado C+: hay xG pero no xGA. El Sassuolo ha encajado 33 goles en 14 jornadas, la peor defensa de los 14 equipos de Serie A analizados. El Lecce llega tras ganar 0-1 en Nápoles ([DAZN](https://www.dazn.com/it-IT/news/calcio/classifica-serie-a-aggiornata/1ae86cqx9wpxe1ltiy5kwpuxtd); [Bloooog](https://www.bloooog.it/2026/12/04/serie-a-2026-27-14a-giornata-risultati-classifica-tabellini/)).

**Manchester City – Chelsea (1-0, gana City).** City y Chelsea llevan los mismos goles (27 cada uno), pero el City los genera con 23,56 xG y +7,37 de diferencial. El Chelsea los saca de 19,51 xG, con −1,31 de diferencial ([Squawka](https://www.squawka.com/en/features/premier-league-xg-table/)). El modelo cree en el proceso del City y no en la puntería del Chelsea.

**Málaga – Barcelona (0-2, gana Barcelona, confianza alta).** Es el desajuste más grande del fin de semana. El Barça suma 47,47 xG y 13,83 xGA en 16 partidos (unos 2,97 y 0,86 por partido). El Málaga, colista sin victorias, se queda en 14,94 xG y 27,95 xGA ([oddalerts](https://www.oddalerts.com/xg/la-liga); [El Debate](https://www.eldebate.com/deportes/futbol/la-liga/20261206/asi-queda-clasificacion-laliga-jornada-15-barca-aun-lider_489251.html)). Hay un factor que el modelo probablemente no recoge: el Barça tiene seis bajas, entre ellas Pedri y Lamine Yamal ([Infobae/EFE](https://www.infobae.com/america/agencias/2026/12/11/previa-del-malaga-cf-fc-barcelona/)).

**Como – Bologna (1-0, gana Como).** El partido está muy ajustado (39,0 % frente a 32,6 %). El Como encaja mucho menos de lo que concede en ocasiones: 12 goles con 17,9 xGA. El Bologna, en cambio, marca por debajo de su xG ([statz.ai](https://statz.ai/competitions/serie-a/stats)).

**Betis – Racing (2-1, gana Betis).** Grado C+. El Betis tiene 22,84 xG pero no xGA. El Racing no tiene xG, aunque sí un dato de goles revelador: ha encajado 35 en 15 jornadas ([oddalerts](https://www.oddalerts.com/xg/la-liga); [Lagrada](https://lagrada.org/laliga-26-27-jornada-15-resultados-clasificacion-cronica-resumen-partidos-alaves-espanyol-domingo/)).

### Domingo

**Lazio – Roma (1-2, gana Roma).** Es el partido donde más pesa el xG. La Lazio lidera con 36 puntos y está invicta, pero sus 32 goles salen de solo 20,7 xG (+11,3) y sus puntos esperados son 21,3. La Roma genera 33,4–35,7 xG ([statz.ai](https://statz.ai/competitions/serie-a/xg); [Bloooog](https://www.bloooog.it/2026/12/04/serie-a-2026-27-14a-giornata-risultati-classifica-tabellini/)). El modelo apuesta por la Roma, aunque con confianza baja.

**Atlético – Valencia (1-0, gana Atlético).** Grado C+. El Atlético tiene 28,76 xG y 19,46 xGA. Del Valencia no hay ningún dato de xG ([oddalerts](https://www.oddalerts.com/xg/la-liga)).

**Arsenal – Bournemouth (1-0, gana Arsenal).** El Arsenal tiene la mejor defensa de la Premier por xGA en los dos modelos consultados: 14,45 en Squawka y 15,31 en OddAlerts. El Bournemouth también genera mucho (23,03 xG), y por eso el pronóstico queda con confianza baja ([Squawka](https://www.squawka.com/en/features/premier-league-xg-table/); [OddAlerts](https://www.oddalerts.com/xg/premier-league)).

**Brighton – Everton (2-1, gana Brighton).** El Brighton lidera la Premier en xG (25,33). El Everton concede 21,06 xGA y no gana desde hace cuatro jornadas ([Squawka](https://www.squawka.com/en/features/premier-league-xg-table/); [ReadEverton](https://readeverton.com/darren-england-to-referee-evertons-trip-to-brighton-on-sunday)).

**Sunderland – Forest (1-1, empate).** Se enfrentan los dos equipos que peor convierten de la liga. El Sunderland lleva 10 goles con 17,82 xG y el Forest 13 con 20,88, el mayor déficit de la Premier ([Squawka](https://www.squawka.com/en/features/premier-league-xg-table/)). Con xG, el partido se ve mucho más abierto de lo que sugieren los marcadores de ambos.

**Inter – Torino (2-0, gana Inter).** El Inter es el que más xG genera en la Serie A (36,1–37,1). El Torino tiene 14,9 xG y no hay dato de su xGA ([statz.ai](https://statz.ai/team/napoli/expected-goals)).

**Deportivo – Athletic (1-1, empate).** Grado C+. El Athletic tiene 24,51 xG en 14 partidos, sin xGA. Del Deportivo no hay xG ([oddalerts](https://www.oddalerts.com/xg/la-liga)).

**Coventry – Aston Villa (1-1, empate).** El Coventry tiene el ataque más flojo de los equipos de Premier que juegan el domingo (15,23 xG) y concede más de lo esperado: 27 goles con 22,49 xGA ([Squawka](https://www.squawka.com/en/features/premier-league-xg-table/); [FBref](https://fbref.com/en/squads/f7e3dfe9/Coventry-City-Stats)). El Villa concede bastante (22,16 xGA) y llega tras jugar Champions entre semana (1-1 contra el PSG) ([FootballWhispers](https://footballwhispers.com/blog/coventry-city-vs-aston-villa-prediction-13-12-2026/)).

**Parma – Fiorentina (1-2, gana Fiorentina).** La Fiorentina tiene 21,2 puntos esperados pero solo 12 puntos reales, la mayor "mala suerte" entre los equipos analizados. El Parma es colista y genera solo 11,9 xG ([statz.ai](https://statz.ai/competitions/serie-a/xg)).

**Real Sociedad – Getafe (1-0, gana Real Sociedad).** Grado C+. El Getafe no tiene xG, pero solo ha marcado 8 goles, la cifra más baja entre los equipos de LaLiga de los que hay goles. De ahí sale la λ visitante más baja del fin de semana (0,70) ([Lagrada](https://lagrada.org/laliga-26-27-jornada-15-resultados-clasificacion-cronica-resumen-partidos-alaves-espanyol-domingo/)).

**Crystal Palace – Manchester United (1-2, partido parejo con ligera ventaja del United).** Juegan los dos últimos de la tabla. El Palace tiene el peor xGA de la liga (27,33). El United genera bastante (22,88 xG) pero solo ha marcado 18 goles, y en las últimas seis jornadas ha concedido 15,7 xGA, la peor cifra de la liga en ese tramo ([Squawka](https://www.squawka.com/en/features/premier-league-xg-table/); [OddAlerts](https://www.oddalerts.com/form-guide/premier-league)).

**Napoli – Milan (1-1, empate).** El Milan va 14 puntos por delante, pero el xG lo iguala. El Napoli tiene 26,2 puntos esperados frente a sus 19 reales. El Milan tiene 22,3 esperados frente a 33 reales, unos 10,7 puntos "de más" ([statz.ai](https://statz.ai/competitions/serie-a/xg)). Grado C+ porque falta el xG del Milan a 14 jornadas.

**Real Madrid – Osasuna (2-0, gana Real Madrid).** El Madrid suma 35,08 xG y concede solo 14 goles con 17,8 xGA. Del Osasuna no hay xG ([oddalerts](https://www.oddalerts.com/xg/la-liga)).

## Siete equipos cuyos goles engañan

El xG mide la calidad de las ocasiones que crea (y concede) un equipo, así que separa el juego del acierto de cara a gol. Cuando un equipo marca mucho más que su xG (*sobrerrendimiento*), suele bajar con el tiempo. Cuando marca mucho menos (*infrarrendimiento*), suele mejorar. Un modelo alimentado con goles premiaría las rachas, y con xG las corrige. La tabla muestra los casos que más mueven los pronósticos de este fin de semana. G − xG es una resta propia sobre los datos citados.

| Equipo | Goles | xG | G − xG | Cómo cambia la lectura |
|---|---|---|---|---|
| Chelsea | 27 | 19,51 | **+7,49** | Por goles parece tan fuerte como el City. Por xG es 12º en ataque, y por eso el City sale favorito ([Squawka](https://www.squawka.com/en/features/premier-league-xg-table/)) |
| Brentford | 26 | 20,84 | **+5,16** | Va 6º en la tabla, pero por xG el Fulham es ligero favorito |
| Lazio | 32 | 20,7 | **+11,3** | Es líder, pero su xG es de equipo de mitad de tabla. El modelo da favorita a la Roma ([statz.ai](https://statz.ai/team/napoli/expected-goals)) |
| Nottingham Forest | 13 | 20,88 | **−7,88** | El mayor déficit de la Premier. Por xG es un equipo bastante más peligroso de lo que dicen sus goles |
| Sunderland | 10 | 17,82 | **−7,82** | El ataque con menos goles de la liga, pero no tan estéril según el xG. Contra el Forest sale 1-1 |
| Venezia | 10 | 21,8 | **−11,8** | El caso más extremo de las tres ligas. No influye este fin de semana porque su partido quedó excluido |
| Napoli | 19 | 25,6 | **−6,6** | Tiene 7 puntos menos de los que "merece" según el xG. Por eso el Napoli–Milan sale parejo |

Hay otros ajustes menores en la misma dirección. El Barcelona (+14,5) y el Atlético (+6,2) también marcan por encima de su xG, pero su ventaja sobre los rivales es tan grande que el pronóstico no cambia. El Manchester United (−4,9) está en el caso contrario: por xG sale mejor de lo que dicen sus goles, y eso explica la ligera ventaja que le da el modelo en Selhurst Park ([oddalerts](https://www.oddalerts.com/xg/la-liga); [Squawka](https://www.squawka.com/en/features/premier-league-xg-table/)).

## Datos de xG por liga: fuentes y contradicciones

### Premier League: completa, a 14 jornadas, con un solo proveedor

La fuente principal es la tabla de Squawka, con datos Opta actualizados tras la jornada 14 (hacia el 7 de diciembre). Es la única que da xG y xGA de los 18 equipos ([Squawka](https://www.squawka.com/en/features/premier-league-xg-table/)). OddAlerts, con otro modelo y también a 14 partidos, da cifras entre 0,5 y 3,4 xG más altas para la mayoría de equipos, aunque ordena a los equipos de forma parecida ([OddAlerts](https://www.oddalerts.com/xg/premier-league)). Las columnas "/p" (por partido) son cálculos propios: total ÷ 14.

| Equipo | xG | xG/p | xGA | xGA/p | GF | Contradicciones |
|---|---|---|---|---|---|---|
| Liverpool | 23,48 | 1,68 | 18,25 | 1,30 | 23 | OddAlerts: 27,16 xG / 19,94 xGA. FPL Dave: 25,2 xG y 21 goles |
| Leeds | 20,59 | 1,47 | 14,88 | 1,06 | 19 | Otro fragmento de Squawka da 21 goles |
| Fulham | 18,75 | 1,34 | 19,81 | 1,42 | 15 | OddAlerts: 21,08 xG |
| Brentford | 20,84 | 1,49 | 21,98 | 1,57 | 26 | Otro fragmento da 22 goles. OddAlerts: 23,75 xG |
| Ipswich | 14,68 | 1,05 | 24,89 | 1,78 | N/D | — |
| Newcastle | 17,34 | 1,24 | 21,68 | 1,55 | 18 | — |
| Manchester City | 23,56 | 1,68 | 16,19 (deducido del diferencial) | 1,16 | 27 | Statz.ai: 25,8 xG / 17,7 xGA ([Statz.ai](https://statz.ai/news/premier-league-xg-arsenal-city-level-man-united-biggest-gap-december-2026)) |
| Chelsea | 19,51 | 1,39 | 20,82 | 1,49 | 27 | OddAlerts: 20,4 xG |
| Arsenal | 22,39 | 1,60 | 14,45 | 1,03 | 24 o 21 | OddAlerts: 25,79 / 15,31 |
| Bournemouth | 23,03 | 1,64 | 15,75 | 1,13 | 22 | OddAlerts: 23,74 / 17,04 |
| Brighton | 25,33 | 1,81 | 18,73 | 1,34 | 25 | OddAlerts: 27,04 / 20,36 |
| Everton | 19,77 | 1,41 | 21,06 | 1,50 | N/D | OddAlerts: 19,33 / 23,15 |
| Sunderland | 17,82 | 1,27 | 20,50 | 1,46 | 10 | OddAlerts: 18,98 / 21,07 |
| Nottingham Forest | 20,88 | 1,49 | 17,35 | 1,24 | 13 | Un fragmento da 21 goles. OddAlerts: 21,79 / 18,85 |
| Coventry | 15,23 | 1,09 | 22,49 | 1,61 | 16 | OddAlerts: 15,83 / 24,15 |
| Aston Villa | 20,39 | 1,46 | 22,16 | 1,58 | 19 | OddAlerts: 20,18 / 23,69 |
| Crystal Palace | 18,04 | 1,29 | 27,33 | 1,95 | N/D | OddAlerts: 17,11 / 30,62 |
| Manchester United | 22,88 | 1,63 | 24,17 | 1,73 | 18 | OddAlerts: 24,47 / 24,31 |

Los goles en contra de Arsenal, Bournemouth, Brighton, Forest y Villa también vienen de Squawka. Los del Coventry (27) son de [FBref](https://fbref.com/en/squads/f7e3dfe9/Coventry-City-Stats), y el dato del Sunderland como ataque menos goleador de la liga, de [MyFootballFacts](https://www.myfootballfacts.com/match/english-premier-league-2026-2027-sunderland-vs-nottingham-forest-2026-12-12/).

### LaLiga: el punto débil, con 6 equipos sin xG

La única fuente de xG y xGA acumulados es oddalerts, que no dice de qué proveedor saca los datos. Además, el propio buscador advirtió de que su página tiene filas duplicadas o contradictorias ([oddalerts](https://www.oddalerts.com/xg/la-liga)). Los puntos son de [El Debate](https://www.eldebate.com/deportes/futbol/la-liga/20261206/asi-queda-clasificacion-laliga-jornada-15-barca-aun-lider_489251.html) tras la jornada 15. Los goles son de [Lagrada](https://lagrada.org/laliga-26-27-jornada-15-resultados-clasificacion-cronica-resumen-partidos-alaves-espanyol-domingo/).

| Equipo | PJ | Pts | GF–GC | xG | xGA | Nota |
|---|---|---|---|---|---|---|
| Barcelona | 16 | 45 | 62–18 | 47,47 | 13,83 | Un partido más que la mayoría |
| Real Madrid | ~15 | 37 | 39–14 | 35,08 | 17,8 | — |
| Atlético de Madrid | ~15 | 34 | 35–20 | 28,76 | 19,46 | — |
| Real Betis | 15 | 30 | 27–22 | 22,84 | N/D | — |
| Real Sociedad | 16 | 22 | N/D | 22,89 | En conflicto (27,83 en otra fila) | — |
| Villarreal | 15 | 21 | N/D | 26,78 o 18,98 | N/D | Filas contradictorias |
| Athletic Club | 14 | 20 | N/D | 24,51 | N/D | — |
| Málaga | 15 | 5 | 13–34 | 14,94 | 27,95 | Sin victorias |
| Racing de Santander | N/D | 20 | 24–35 | N/D | N/D | — |
| Osasuna | N/D | 19 | N/D | N/D | N/D | — |
| Deportivo | N/D | 18 | N/D | N/D | N/D | — |
| Rayo Vallecano | N/D | 18 | N/D | N/D | N/D | Puntos de [estadisticaslaliga.es](https://www.estadisticaslaliga.es/jornada.php?jornada=15) |
| Valencia | N/D | 16 | N/D | N/D | N/D | — |
| Getafe | N/D | 13 | 8–24 | N/D | N/D | — |

### Serie A: xG casi completo, xGA a medias y statz.ai contradiciéndose

Todos los datos son de statz.ai a 14 jornadas, pero sus distintas páginas no coinciden entre sí en la Roma, el Inter, el Bologna y el xGA de la Lazio ([statz.ai tabla xG](https://statz.ai/competitions/serie-a/xg); [statz.ai estadísticas](https://statz.ai/competitions/serie-a/stats); [statz.ai página Napoli](https://statz.ai/team/napoli/expected-goals)). La clasificación es de [DAZN](https://www.dazn.com/it-IT/news/calcio/classifica-serie-a-aggiornata/1ae86cqx9wpxe1ltiy5kwpuxtd) y [Bloooog](https://www.bloooog.it/2026/12/04/serie-a-2026-27-14a-giornata-risultati-classifica-tabellini/).

| Equipo | Pts | GF–GC | xG | xGA | xPts | Contradicción |
|---|---|---|---|---|---|---|
| Lazio | 36 | 32–12 | 20,7 | 17,0 o 16,1 | 21,3 | xGA distinto según la página |
| Roma | 33 | 40–12 | 35,7 o 33,4 | 17,6 o 17,5 | 28,8 | xG distinto según la página |
| Inter | 33 | 40–21 | 36,1 o 37,1 | 16,5 o 15,6 | 30,1 | Ambos valores en conflicto |
| Milan | 33 | 30 (o 29)–14 | **N/D** | 14,3 | 22,3 | Goles a favor en conflicto |
| Como | 29 | 23–12 | 21,8 | 17,9 | 22,1 | — |
| Bologna | 22 | 18–15 | 22,7 o 20,6 | 18,7 | 19,9 | xG distinto según la página |
| Napoli | 19 | 19–15 | 25,6–25,7 | 17,7 | 26,2 | — |
| Torino | 15 | 18–22 | 14,9 | N/D | N/D | — |
| Lecce | 13 | 14–27 | 16,7 | N/D | N/D | — |
| Fiorentina | 12 | 20–30 | 20,8 | N/D | 21,2 | — |
| Sassuolo | 9 | 17–33 | 16,1 | N/D | N/D | — |
| Parma | 8 | 10–26 | 11,9 | N/D | N/D | — |
| *Cagliari (excluido)* | 16 | 11–21 | 13,5 | N/D | N/D | — |
| *Venezia (excluido)* | 10 | 10–26 | 21,8 | N/D | N/D | — |

## Árbitros designados

**Premier League.** Sábado: Liverpool–Leeds, Stuart Attwell (VAR Paul Howard). Fulham–Brentford, Chris Kavanagh (VAR John Brooks). Ipswich–Newcastle, Peter Bankes (VAR Jarred Gillett); EADT y Dongqiudi nombran a Kavanagh, pero no puede pitar dos partidos a la vez a las 15:00, y la web del Newcastle confirma a Bankes. Manchester City–Chelsea, Sam Barrott (VAR Paul Tierney). Domingo: Arsenal–Bournemouth, Andy Madley (VAR Michael Salisbury). Brighton–Everton, Darren England (VAR John Brooks). Sunderland–Forest, Rob Jones (VAR Tony Harrington). Coventry–Villa, Jarred Gillett (VAR Matt Donohue). Palace–United, Simon Hooper (VAR Paul Howard). Fuentes: [Newcastle United](https://newcastleunited.com/en/news/match-officials-confirmed-for-ipswich-trip), [City Xtra](https://cityxtra.co.uk/match-coverage/match-officials-sam-barrott-to-referee-manchester-city-vs-chelsea-premier-league), [Dongqiudi](https://m.dongqiudi.com/en/article/100079925), [The Referees' Association](https://www.the-ra.org/appointments/premier-league-match-official-appointments-matchweek-15-143d2995-f5d1-4876-b059-929fd75632da) y [twentyclubs](https://twentyclubs.com/referees).

**LaLiga.** Villarreal–Rayo, Javier Alberola Rojas (VAR Jorge Figueroa). Málaga–Barcelona, Miguel Sesma Espinosa (VAR Valentín Pizarro). Betis–Racing, Miguel Ángel Ortiz Arias (VAR Carlos del Cerro) ([iusport](https://iusport.com/art/144830/sesma-espinosa-arbitro-del-malaga-barcelona-y-mateo-busquets-del-levante-alaves)). El titular de esa misma nota asigna a Mateo Busquets el Levante–Alavés, que quedó excluido. No se encontraron los árbitros de los partidos del domingo.

**Serie A.** Lecce–Sassuolo, Mariani, y Como–Bologna, Guida: los dos salen de una sola fuente ([Virgilio](https://www.virgilio.it/sport/serie-a-gli-arbitri-della-quindicesima-giornata-982704)). Lazio–Roma, Fabio Maresca (VAR Di Paolo), su segundo derbi seguido. Inter–Torino, Luca Zufferli (VAR Marini), aunque Virgilio titula "Chiffi all'Inter". Parma–Fiorentina, Massa. Napoli–Milan, Matteo Marcenaro (VAR Gariglio). Fuentes: [TMW](https://www.tuttomercatoweb.com/serie-a/serie-a-arbitri-15a-giornata-maresca-derby-roma-marcenaro-napoli-milan-2302323), [Il Mattino](https://www.ilmattino.it/sport/calcio/serie_a_designazioni_arbitrali_15_giornata_napoli_milan_marcenaro-9942990.html). En el excluido Cagliari–Venezia arbitraba Ermanno Feliciani ([CagliariNews24](https://www.cagliarinews24.com/arbitro-cagliari-venezia-sfida-15a-giornata-serie-a/)). No hay estadísticas de tarjetas, faltas ni penaltis por árbitro de esta temporada en ninguna de las tres ligas.

## Limitaciones: por qué ningún pronóstico pasa de "orientativo"

La limitación principal está en cómo se obtuvieron los datos. **La red de esta sesión bloqueó todas las webs de estadísticas que se probaron**: Squawka, OddAlerts, statz.ai, FBref, Understat, FootyStats, xgstat, FPL Dave y Wikipedia, entre otras. Por eso **todas las cifras de xG salen de fragmentos de buscador** y ninguna se comprobó en su página de origen. Los fragmentos a veces mezclan fechas de actualización distintas (en la Serie A aparecieron tablas de 5, 10, 11, 12, 13 y 14 jornadas) y se contradicen dentro de una misma fuente: dos valores para el Villarreal, para la Roma, para el Inter, para el Bologna, para los goles del Arsenal o del Brentford. **No se sabe qué valor eligió el modelo** cuando había dos posibles.

**Las tres ligas usan proveedores de xG distintos**: Opta vía Squawka en la Premier, un proveedor sin identificar vía oddalerts en LaLiga y statz.ai en la Serie A. Por eso las λ no son del todo comparables entre ligas. **Falta xGA** en la Serie A para Torino, Parma, Fiorentina, Lecce y Sassuolo, y en LaLiga para Betis, Villarreal, Athletic y Real Sociedad. **Falta todo el xG** de Rayo, Racing, Valencia, Deportivo, Getafe y Osasuna, y el xG del Milan a 14 jornadas. Además, las notas de investigación no incluyen ni siquiera los goles a favor y en contra de Rayo, Valencia, Deportivo y Osasuna. Para esos equipos, los datos que usó el modelo en los partidos C+ no se pueden rastrear desde la investigación.

Tampoco se encontraron **datos separados de local y visitante**, ni de **forma reciente en xG** (últimos 5 partidos), salvo indicios sueltos sobre el United, el Villa o el Coventry. Tampoco se encontró **xG sin penaltis** de ningún equipo. Las bajas (como las del Barça) y el cansancio por partidos europeos (el del Villa, por ejemplo) no aparecen en las entradas del modelo. La hora del Palace–United también aparece de forma distinta según la fuente (11:00, 14:00 y 19:00 UTC). Aquí se usa la del registro del modelo, 19:00 UTC.

## Conclusión

El patrón más útil de este fin de semana no es quién gana, sino dónde el xG contradice a la clasificación. Lazio–Roma, Napoli–Milan, Fulham–Brentford y Manchester City–Chelsea son partidos en los que un modelo basado solo en goles daría el resultado contrario o un favorito más claro. Ahí está el valor de añadir xG, y ahí se verá si las rachas de Lazio, Chelsea o Brentford son sostenibles o si regresan hacia sus números de fondo. Con solo un pronóstico de confianza alta y 12 de 22 con confianza baja, el modelo describe sobre todo un fin de semana muy igualado.

La segunda conclusión es práctica. La fiabilidad de los pronósticos depende más del acceso a los datos que del modelo. Los 12 partidos de grado B se apoyan en datos completos, aunque sin verificar. Los 10 de grado C+, concentrados en LaLiga, descansan en parte en goles y en cifras que no se pueden rastrear. Permitir el acceso de la red a FBref, Understat o Squawka y volver a ejecutar el modelo con xG y xGA verificados es lo que más mejoraría la próxima tanda, sobre todo en LaLiga.
