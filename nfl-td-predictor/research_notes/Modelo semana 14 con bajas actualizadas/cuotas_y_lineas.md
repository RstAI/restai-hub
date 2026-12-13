# Cuotas BetMGM anytime TD y líneas de juego actualizadas: NFL 2026, semana 14 (13 y 14 de diciembre)

**Fecha de los datos:** descargados el 2026-12-13 02:49 UTC (21:49 ET del sábado 12/12). Son los últimos disponibles a esa hora.
**Fuente de las cuotas de jugador:** JSON embebido en la página de player props de RotoWire, campo `mgm_anytd` (BetMGM) — [RotoWire anytime TD](https://www.rotowire.com/betting/nfl/player-props.php?prop=anytime-td)
**Fuente de spreads y totales:** endpoint JSON de RotoWire con líneas por casa, campos `mgm_spread` y `mgm_ou` — [RotoWire NFL odds wk14](https://www.rotowire.com/betting/nfl/tables/nfl-games-by-market.php?week=14); verificado contra el widget en vivo de FanDuel — [FanDuel Research wk14](https://www.fanduel.com/research/nfl-odds-week-14-schedule-betting-odds-for-every-game)
**Archivo generado:** `odds_betmgm_actualizadas.tsv` (338 filas, solo BetMGM, mismo formato que `data_w14/odds_betmgm_rotowire.tsv`, ordenado por equipo y luego por cuota). El snapshot anterior tenía 322 filas.

## 1. Cuotas BetMGM anytime TD actuales para los 14 partidos

### Takeaway
RotoWire tiene cuotas BetMGM anytime TD para 338 jugadores de los 14 partidos: entre 9 (DET, GB) y 14 (HOU, LV, SF) por equipo. Nota: el snapshot anterior **sí** incluía NO@CAR, LAC@LV y LAR@SF (CAR 13, NO 10, LAC 13, LV 12, LAR 13, SF 14 filas), al contrario de lo que decía el encargo. Esos tres partidos siguen en el archivo nuevo.

### Cited Findings
- Hay 338 jugadores con `mgm_anytd` no nulo. El array de anytime TD tiene 390 jugadores en total entre todas las casas; los otros 52 no tienen cuota en BetMGM — [RotoWire](https://www.rotowire.com/betting/nfl/player-props.php?prop=anytime-td)
- Filas por equipo en el archivo nuevo: ATL 11, BAL 12, BUF 13, CAR 13, CHI 12, CIN 12, CLE 13, DEN 12, DET 9, GB 9, HOU 14, IND 12, JAX 12, KC 12, LAC 12, LAR 13, LV 14, MIA 12, NO 10, NYG 12, NYJ 11, PHI 12, PIT 13, SEA 12, SF 14, TB 13, TEN 11, WAS 13 — [RotoWire](https://www.rotowire.com/betting/nfl/player-props.php?prop=anytime-td)
- Cuotas BetMGM actuales de los jugadores que pediste revisar (snapshot del 12/12 → ahora):

| Jugador | Equipo | Antes (12/12) | Ahora | Rango en otras casas ahora |
|---|---|---|---|---|
| Alvin Kamara | NO @CAR | +575 | +575 | +400 a +600 |
| Mike Gesicki | CIN vs KC | +475 | +475 | +330 a +450 |
| Cam Ward | TEN @DET | +400 | +400 | +310 a +480 |
| Kyren Williams | LAR @SF | +190 | +190 | +175 a +189 |
| Emanuel Wilson | SEA vs NYG | +360 | +360 | +235 a +550 (la mayoría +450/+550) |
| Pat Freiermuth | PIT @JAX | +500 | +500 | +460 a +575 |
| Tre Tucker | LV vs LAC | +325 | +320 | +270 a +320 |
| Justice Hill | BAL vs TB | +310 | +310 | +265 a +310 |
| Xavier Hutchinson | HOU @WAS | +280 | +280 | +270 a +290 |
| Jerry Jeudy | CLE vs ATL | +650 | **+750** | +420 a +800 |
| Kalif Raymond | CHI @MIA | +380 | +390 | +366 a +450 |
| Seth McGowan | IND @PHI | +450 | **NO DISPONIBLE (mercado retirado en todas las casas)** | ninguna casa |
| James Cook | BUF @GB | -150 | -150 | -165 a -145 |
| Baker Mayfield | TB @BAL | +650 | +650 | +525 a +700 |
| Dalton Schultz | HOU @WAS | +350 | +360 | +310 a +420 |
| Bo Nix | DEN @NYJ | +525 | +525 | +400 a +550 |
| D'Andre Swift | CHI @MIA | -135 | -135 | -154 a -110 |
| Will Shipley | PHI vs IND | +600 | +600 | +360 a +900 (la mayoría +750/+900) |

(Todos los valores salen del JSON de RotoWire: [RotoWire](https://www.rotowire.com/betting/nfl/player-props.php?prop=anytime-td))

### Inferences
- De los 18 jugadores vigilados, 17 siguen con mercado abierto en BetMGM, y en ninguno de ellos se ve una retirada que sugiera baja. El único retirado es Seth McGowan.
- En BetMGM, Will Shipley (+600) y Emanuel Wilson (+360) están bastante más cortos que en el resto del mercado (+750/+900 y +450/+550), y Swift (-135) también es más corto que la mayoría (-110/-125). Puede que BetMGM esté ajustando a la baja, o puede que RotoWire muestre un valor de BetMGM sin refrescar. Muchas cuotas BetMGM son idénticas al snapshot del 12/12, así que no se puede descartar que una parte del feed no se haya actualizado.

### Gaps
- No pude contrastar las cuotas directamente en BetMGM. El blog sports.betmgm.com/en/blog/nfl/ devolvió 404 en el índice y en 4 URLs de artículos "first/anytime TD odds picks week 14" que probé. RotoWire es la única fuente de las cuotas BetMGM.
- RotoWire no da una marca de tiempo por cuota o por casa. La única hora fiable es la de la descarga.

## 2. Mercados retirados y movimientos de 50+ centavos frente al snapshot del 12/12

### Takeaway
Hay 8 jugadores del snapshot que ya no tienen cuota en BetMGM. **Cinco de ellos no tienen cuota en ninguna casa**: Seth McGowan (IND), Parker Washington (JAX), Malik Willis (MIA), Brandon Aiyuk (WAS) y Theo Wease (LAC). Es la señal más fuerte de baja. Los otros tres (DeAndre Carter, Drew Ogletree, Jaleel McLaughlin) solo faltan en BetMGM y siguen en otras casas, así que la señal es débil. Hay 66 jugadores con movimientos de 50+ centavos y 23 jugadores nuevos.

### Cited Findings
**Mercados retirados (estaban en el snapshot, ahora no hay cuota BetMGM → NO DISPONIBLE)** — [RotoWire](https://www.rotowire.com/betting/nfl/player-props.php?prop=anytime-td)

| Equipo | Rival | Jugador | Cuota 12/12 | Ahora BetMGM | ¿Cuota en otras casas ahora? |
|---|---|---|---|---|---|
| IND | @PHI | Seth McGowan | +450 | NO DISPONIBLE | **No, en ninguna** |
| JAX | PIT | Parker Washington | +145 | NO DISPONIBLE | **No, en ninguna** |
| MIA | CHI | Malik Willis (QB) | +375 | NO DISPONIBLE | **No, en ninguna** |
| WAS | HOU | Brandon Aiyuk | +525 | NO DISPONIBLE | **No, en ninguna** |
| LAC | @LV | Theo Wease | +2000 | NO DISPONIBLE | **No, en ninguna** |
| DET | TEN | DeAndre Carter | +3000 | NO DISPONIBLE | Sí (DK +1500, FD +1600, CZR +1400) |
| IND | @PHI | Drew Ogletree | +1400 | NO DISPONIBLE | Sí (DK +1900, FD +1600, CZR +1600) |
| LAC | @LV | Jaleel McLaughlin | +1650 | NO DISPONIBLE | Sí (DK +4000, FD +2500, CZR +2800) |

**Jugadores nuevos en BetMGM (no estaban en el snapshot)** — [RotoWire](https://www.rotowire.com/betting/nfl/player-props.php?prop=anytime-td)
- BAL: Elijah Sarratt +1550 · CHI: Qadir Ismail +1700 · CLE: Hassan Haskins +3000
- HOU: Jawhar Jordan +340, Josh Kelly +3000
- IND: DJ Giddens +950, Harrison Bryant +2000, Davon Booth +2500
- JAX: Ameer Abdullah +175, Chris Rodriguez +225, J.K. Dobbins +250
- LAC: Derius Davis +1900 · LV: Deven Thompkins +1650, Dareke Young +3000
- MIA: Kyle McCord (QB) +1050, Justin Joly +3500
- PHI: Tank Bigsby +650, Zach Ertz +900
- PIT: Riley Nowakowski +3000, Travis Homer +3300, Lew Nichols +4000
- TEN: Julius Chestnut +2800 · WAS: Jaden Bradley +3000

**Movimientos de 50+ centavos en BetMGM.** Los centavos se miden en escala americana y tienen en cuenta el cruce de +100 a -100. Un número positivo quiere decir que la cuota se alargó, es decir, el jugador se ve menos probable — [RotoWire](https://www.rotowire.com/betting/nfl/player-props.php?prop=anytime-td)

| Equipo | Jugador | 12/12 | Ahora | Δ centavos | Prob. implícita |
|---|---|---|---|---|---|
| ATL | Andy Dalton | +1350 | +1550 | +200 | 6.9%->6.1% |
| ATL | Chris Blair | +1550 | +2500 | +950 | 6.1%->3.8% |
| ATL | Jahan Dotson | +575 | +525 | -50 | 14.8%->16.0% |
| ATL | Jam Miller | +1400 | +1350 | -50 | 6.7%->6.9% |
| ATL | Khalil Herbert | +1150 | +1850 | +700 | 8.0%->5.1% |
| ATL | Zachariah Branch | +1000 | +900 | -100 | 9.1%->10.0% |
| BAL | Gage Larvadain | +1700 | +2200 | +500 | 5.6%->4.3% |
| BAL | Josh Cuevas | +650 | +700 | +50 | 13.3%->12.5% |
| CAR | Bryce Young | +600 | +650 | +50 | 14.3%->13.3% |
| CHI | Jahdae Walker | +1600 | +1500 | -100 | 5.9%->6.2% |
| CHI | Salvon Ahmed | +700 | +650 | -50 | 12.5%->13.3% |
| CLE | Isaiah Bond | +2500 | +2200 | -300 | 3.8%->4.3% |
| CLE | Jerry Jeudy | +650 | +750 | +100 | 13.3%->11.8% |
| CLE | Tylan Wallace | +2000 | +1400 | -600 | 4.8%->6.7% |
| DEN | Adam Prentice | +1150 | +1050 | -100 | 8.0%->8.7% |
| DEN | Marvin Mims | +525 | +775 | +250 | 16.0%->11.4% |
| DEN | Nate Adkins | +1150 | +1050 | -100 | 8.0%->8.7% |
| DEN | RJ Harvey | +250 | +300 | +50 | 28.6%->25.0% |
| DET | Jared Goff | +1000 | +950 | -50 | 9.1%->9.5% |
| DET | Tay Martin | +1750 | +1800 | +50 | 5.4%->5.3% |
| HOU | Cade Stover | +1500 | +1550 | +50 | 6.2%->6.1% |
| HOU | Emari Demercado | +650 | +1050 | +400 | 13.3%->8.7% |
| HOU | Foster Moreau | +850 | +950 | +100 | 10.5%->9.5% |
| HOU | Marlin Klein | +650 | +600 | -50 | 13.3%->14.3% |
| HOU | Nikko Remigio | +1150 | +1200 | +50 | 8.0%->7.7% |
| IND | Anthony Gould | +650 | +600 | -50 | 13.3%->14.3% |
| IND | Deion Burks | +700 | +650 | -50 | 12.5%->13.3% |
| IND | Quez Watkins | +1400 | +1300 | -100 | 6.7%->7.1% |
| JAX | Nate Boerkircher | +800 | +700 | -100 | 11.1%->12.5% |
| JAX | Tanner Koziol | +1400 | +2000 | +600 | 6.7%->4.8% |
| JAX | Travis Hunter | +525 | +450 | -75 | 16.0%->18.2% |
| KC | Jake Briningstool | +1650 | +1700 | +50 | 5.7%->5.6% |
| KC | Noah Gray | +525 | +575 | +50 | 16.0%->14.8% |
| LAC | Charlie Kolar | +750 | +850 | +100 | 11.8%->10.5% |
| LAC | KeAndre Lambert-Smith | +1650 | +850 | -800 | 5.7%->10.5% |
| LAC | Keaton Mitchell | +390 | +500 | +110 | 20.4%->16.7% |
| LAC | Oronde Gadsden | +850 | +900 | +50 | 10.5%->10.0% |
| LAC | Scott Matlock | +3000 | +2800 | -200 | 3.2%->3.4% |
| LV | Connor Heyward | +900 | +850 | -50 | 10.0%->10.5% |
| LV | Dylan Laube | +2000 | +2500 | +500 | 4.8%->3.8% |
| LV | Ian Thomas | +1300 | +1400 | +100 | 7.1%->6.7% |
| LV | Jalen Nailor | +575 | +750 | +175 | 14.8%->11.8% |
| MIA | Caleb Douglas | +300 | +360 | +60 | 25.0%->21.7% |
| MIA | Chris Bell | +600 | +650 | +50 | 14.3%->13.3% |
| MIA | DJ Herman | +1700 | +2000 | +300 | 5.6%->4.8% |
| MIA | Greg Dulcich | +525 | +600 | +75 | 16.0%->14.3% |
| MIA | Jalen Reagor | +2800 | +2500 | -300 | 3.4%->3.8% |
| MIA | Jalen Tolbert | +1600 | +1550 | -50 | 5.9%->6.1% |
| MIA | Kevin Coleman | +775 | +850 | +75 | 11.4%->10.5% |
| MIA | Will Kacmarek | +1900 | +2000 | +100 | 5.0%->4.8% |
| NO | Oscar Delp | +1700 | +1750 | +50 | 5.6%->5.4% |
| NYJ | Jelani Woods | +2800 | +3000 | +200 | 3.4%->3.2% |
| NYJ | Jeremy Ruckert | +2500 | +2800 | +300 | 3.8%->3.4% |
| NYJ | Kenyon Sadiq | +475 | +525 | +50 | 17.4%->16.0% |
| NYJ | Mason Taylor | +475 | +525 | +50 | 17.4%->16.0% |
| NYJ | Omar Cooper | +375 | +325 | -50 | 21.1%->23.5% |
| PHI | Grant Calcaterra | +1900 | +1750 | -150 | 5.0%->5.4% |
| PIT | Michael Pittman | +850 | +900 | +50 | 10.5%->10.0% |
| SEA | Nick Kallerup | +2500 | +2800 | +300 | 3.8%->3.4% |
| TB | Bauer Sharp | +1000 | +1050 | +50 | 9.1%->8.7% |
| TB | Chris Godwin | +525 | +575 | +50 | 16.0%->14.8% |
| TB | Jalen McMillan | +700 | +750 | +50 | 12.5%->11.8% |
| TB | Josh Williams | +1050 | +1200 | +150 | 8.7%->7.7% |
| TB | Tez Johnson | +850 | +950 | +100 | 10.5%->9.5% |
| TEN | Calvin Ridley | +600 | +650 | +50 | 14.3%->13.3% |
| WAS | Dyami Brown | +700 | +575 | -125 | 12.5%->14.8% |

Los más relevantes de esta tabla:
- **Se alargaron** (posible menor rol o duda): Khalil Herbert ATL +1150→+1850, Chris Blair ATL +1550→+2500, Emari Demercado HOU +650→+1050, Marvin Mims DEN +525→+775, Jalen Nailor LV +575→+750, Keaton Mitchell LAC +390→+500, Tanner Koziol JAX +1400→+2000, Gage Larvadain BAL +1700→+2200, Jerry Jeudy CLE +650→+750.
- **Se acortaron**: KeAndre Lambert-Smith LAC +1650→+850, Tylan Wallace CLE +2000→+1400, Dyami Brown WAS +700→+575, Travis Hunter JAX +525→+450, Omar Cooper NYJ +375→+325.
- Hay además unos 70 cambios menores de 50 centavos. Por ejemplo, Ja'Marr Chase +110→-105, Bhayshul Tuten +115→+140 y Justin Herbert +320→+360.

### Inferences
- **MIA:** Malik Willis desaparece de todas las casas y entra Kyle McCord (+1050). Eso apunta a que McCord será el QB titular. Encaja con la línea extrema: CHI -17 y MIA con 10.5 puntos de team total en BetMGM.
- **JAX:** Parker Washington estaba en +145 (su WR más corto) y no queda en ninguna casa, lo que hace probable su baja. Al mismo tiempo entran tres RB cortos (Abdullah +175, Rodriguez +225, Dobbins +250) y Tuten se alarga de +115 a +140, así que el backfield de JAX cambió mucho. Antes de usar a estos jugadores en el modelo, conviene confirmar en el depth chart.
- **WAS:** Brandon Aiyuk está retirado en todas las casas y Dyami Brown se acorta (+700→+575), lo que encaja con que Brown absorba targets.
- **IND:** Seth McGowan está retirado en todas las casas y entran DJ Giddens (+950) y Davon Booth (+2500) como reemplazo en el backfield. Lo de Drew Ogletree (TE) parece ser solo de BetMGM, y entra Harrison Bryant (+2000).
- **LAC:** Theo Wease está retirado y KeAndre Lambert-Smith se acorta a la mitad (+1650→+850), posiblemente porque sube en la rotación de WR.
- **HOU:** entra Jawhar Jordan (+340) y Demercado se alarga (+650→+1050), lo que sugiere un cambio en el RB2 o un regreso.
- Que un jugador falte solo en BetMGM pero siga en otras casas (Carter, Ogletree, McLaughlin) no es una señal fiable de baja. Son jugadores de cuota larga que BetMGM a veces no lista.

### Gaps
- No confirmé el estado de lesión de ninguno de los jugadores retirados con un reporte oficial. Eso queda para el investigador de bajas. Lo que digo sobre ellos es una inferencia a partir del mercado.

## 3. Spread y total actuales por partido, con team totals implícitos

### Takeaway
Las líneas de BetMGM coinciden con el consenso de DraftKings, FanDuel y Caesars dentro de ±0.5–1 punto. Los partidos más desequilibrados son CHI@MIA (CHI -17, total 40), TEN@DET (DET -9.5, total 54) y NYG@SEA (SEA -9, total 40). El total más alto es TEN@DET (54) y el más bajo ATL@CLE (36).

### Cited Findings
Líneas BetMGM (horarios ET). El team total implícito se calcula como local = (total − spread_local)/2 y visitante = total − local. La columna "TT BetMGM" es la línea over de team total que publica BetMGM — [RotoWire NFL odds wk14](https://www.rotowire.com/betting/nfl/tables/nfl-games-by-market.php?week=14)

| Partido | Fecha/hora | Spread BetMGM | Total BetMGM | ML BetMGM (vis/loc) | Implícito visitante | Implícito local | TT BetMGM (vis/loc) |
|---|---|---|---|---|---|---|---|
| NO@CAR | Dom 13/12 13:00 | CAR -5.5 (-108) | 45.5 | +210 / -250 | NO 20.00 | CAR 25.50 | 19.5 / 26.5 |
| TB@BAL | Dom 13/12 13:00 | BAL -2.5 (-108) | 43.5 | +115 / -135 | TB 20.50 | BAL 23.00 | 20.5 / 22.5 |
| KC@CIN | Dom 13/12 13:00 | KC -2.5 (-105) | 48.5 | -145 / +120 | KC 25.50 | CIN 23.00 | 25.5 / 23.5 |
| HOU@WAS | Dom 13/12 13:00 | HOU -3 (-108) | 45.0 | -165 / +135 | HOU 24.00 | WAS 21.00 | 24.5 / 21.5 |
| ATL@CLE | Dom 13/12 13:00 | CLE -3 (-118) | 36.0 | +145 / -175 | ATL 16.50 | CLE 19.50 | 16.5 / 19.5 |
| DEN@NYJ | Dom 13/12 13:00 | DEN -3 (-112) | 43.5 | -160 / +135 | DEN 23.25 | NYJ 20.25 | 23.5 / 20.5 |
| CHI@MIA | Dom 13/12 13:00 | CHI -17 (-110) | 40.0 | -2000 / +1100 | CHI 28.50 | MIA 11.50 | 27.5 / 10.5 |
| IND@PHI | Dom 13/12 13:00 | PHI -2.5 (-118) | 42.5 | +125 / -145 | IND 20.00 | PHI 22.50 | 20.5 / 22.5 |
| TEN@DET | Dom 13/12 13:00 | DET -9.5 (-112) | 54.0 | +425 / -550 | TEN 22.25 | DET 31.75 | 21.5 / 32.5 |
| LAC@LV | Dom 13/12 16:05 | LV -3 (-108) | 43.5 | +138 / -165 | LAC 20.25 | LV 23.25 | 20.5 / 23.5 |
| LAR@SF | Dom 13/12 16:25 | SF -5.5 (-108) | 46.5 | +210 / -250 | LAR 20.50 | SF 26.00 | 20.5 / 26.5 |
| NYG@SEA | Dom 13/12 16:25 | SEA -9 (-108) | 40.0 | +360 / -475 | NYG 15.50 | SEA 24.50 | 14.5 / 24.5 |
| BUF@GB | Dom 13/12 20:20 | BUF -2.5 (-105) | 51.0 | -145 / +120 | BUF 26.75 | GB 24.25 | 26.5 / 24.5 |
| PIT@JAX | Lun 14/12 20:15 | JAX -6.5 (-112) | 37.5 | +250 / -300 | PIT 15.50 | JAX 22.00 | 15.5 / 22.5 |

- Diferencias de BetMGM con otras casas: ATL@CLE en FanDuel CLE -3.5 / 35.5; DEN@NYJ en FanDuel DEN -2.5 y en DraftKings total 42.5; IND@PHI en DraftKings y Caesars PHI -3; NYG@SEA en FanDuel SEA -8.5 / 40.5 y en DraftKings y Caesars SEA -9.5 / 39.5; CHI@MIA en DraftKings, FanDuel y Caesars CHI -16.5; HOU@WAS en DraftKings y FanDuel total 45.5 — [RotoWire NFL odds wk14](https://www.rotowire.com/betting/nfl/tables/nfl-games-by-market.php?week=14)
- El widget en vivo de FanDuel coincide con esos valores. Por ejemplo, TB@BAL BAL -2.5 / 43.5, KC@CIN KC -2.5 / 48.5, HOU@WAS HOU -3 / 45.5 y ATL@CLE CLE -3.5 / 35.5. El texto del artículo de FanDuel es de hace 5 días, ya está desfasado (por ejemplo KC -1.5, ATL@CLE 36.5) y no se debe usar — [FanDuel Research](https://www.fanduel.com/research/nfl-odds-week-14-schedule-betting-odds-for-every-game)

### Inferences
- En el texto del artículo de FanDuel, de hace unos 5 días, KC era -1.5 y ahora es -2.5. HOU@WAS subió de 44.5 a 45–45.5 y ATL@CLE bajó de 36.5 a 35.5–36. En los demás partidos los movimientos fueron pequeños.
- Para recalcular el modelo, uso las columnas de implícitos (spread y total de BetMGM). Las líneas de team total de BetMGM pueden diferir en ±0.5–1 punto por el juice.

### Gaps
- No tengo las líneas exactas del snapshot del 12/12, así que no puedo medir cuánto se movió cada spread o total desde ese día. Solo puedo compararlo con el texto de FanDuel de hace unos 5 días.
- Los horarios vienen del campo `gameDate` de RotoWire. Asumo que están en ET; lo confirma el SNF de las 20:20 y el MNF de las 20:15.
