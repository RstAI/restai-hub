#!/usr/bin/env python3
"""Calculadora del TD NFL Predictor v2.0 (v2.1 opcional con --v21) (ver MODELO_v2.md, secciones 3, 6 y 7).

Ejemplo:
  python3 td_calc.py --team-total 24.5 --rush-rate 0.45 \
      --rush-share 0.55 --rec-share 0.08 --adj-rush 1.05 \
      --odds +180 --data-quality normal
"""
import argparse
import math

TD_PER_POINT = 0.115
PRIOR_K = {"rz_carries": 15, "rz_targets": 20}
W_V20 = {"escasa": 0.35, "normal": 0.50, "probada": 0.60}
W_V21 = {"escasa": 0.45, "normal": 0.65, "probada": 0.75}
W_BY_QUALITY = W_V20
V21 = False  # se activa con --v21


def american_to_decimal(a: float) -> float:
    return 1 + a / 100 if a > 0 else 1 + 100 / abs(a)


def decimal_to_american(d: float) -> str:
    if d >= 2:
        return f"+{round((d - 1) * 100)}"
    return f"-{round(100 / (d - 1))}"


def implied(a: float) -> float:
    return 100 / (a + 100) if a > 0 else abs(a) / (abs(a) + 100)


def default_devig(a: float) -> float:
    """Descuento conservador por defecto (§6.2.3) cuando no se puede estimar el margen."""
    p = implied(a)
    cut = ((0.05, 0.09, 0.14) if V21 else (0.08, 0.12, 0.18))[0 if a <= 150 else 1 if a <= 400 else 2]
    return p * (1 - cut)


def min_ev(a: float) -> float:
    th = (0.03, 0.05, 0.08, 0.12) if V21 else (0.04, 0.06, 0.10, 0.15)
    return th[0 if a <= 150 else 1 if a <= 300 else 2 if a <= 600 else 3]


def shrink(observed: float, n: float, prior: float, k: float) -> float:
    return (n * observed + k * prior) / (n + k)


def clamp(x: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, x))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--team-total", type=float, required=True, help="total implícito del equipo")
    ap.add_argument("--rush-rate", type=float, default=0.43, help="fracción de TDs por carrera")
    ap.add_argument("--rush-share", type=float, default=0.0, help="share_rush final (tras shrinkage)")
    ap.add_argument("--rec-share", type=float, default=0.0, help="share_rec final (tras shrinkage)")
    ap.add_argument("--adj-rush", type=float, default=1.0, help="producto de ajustes de carrera")
    ap.add_argument("--adj-rec", type=float, default=1.0, help="producto de ajustes de recepción")
    ap.add_argument("--odds", type=float, required=True, help="mejor cuota americana, p. ej. 180 o -120")
    ap.add_argument("--fair-market", type=float, help="P de mercado sin margen, si ya la calculaste")
    ap.add_argument("--data-quality", choices=W_BY_QUALITY, default="normal")
    ap.add_argument("--td-hist", help="TDs/partidos de la temporada, p. ej. 8/11 (§3.5b)")
    ap.add_argument("--v21", action="store_true", help="usar parámetros v2.1 (por defecto v2.0)")
    ap.add_argument("--bankroll-units", type=float, default=100)
    a = ap.parse_args()
    global V21
    V21 = a.v21

    td_team = a.team_total * TD_PER_POINT
    lam = (td_team * a.rush_rate * a.rush_share * clamp(a.adj_rush, 0.75, 1.30)
           + td_team * (1 - a.rush_rate) * a.rec_share * clamp(a.adj_rec, 0.75, 1.30))
    if a.td_hist:
        tds, games = (float(x) for x in a.td_hist.split("/"))
        weight = 0.30 * min(1.0, games / 10)
        lam = (1 - weight) * lam + weight * (tds / games)
    p_model = 1 - math.exp(-lam)
    p_mkt = a.fair_market if a.fair_market is not None else default_devig(a.odds)
    w = (W_V21 if V21 else W_V20)[a.data_quality]
    p_final = w * p_model + (1 - w) * p_mkt

    dec = american_to_decimal(a.odds)
    ev = p_final * (dec - 1) - (1 - p_final)
    threshold = min_ev(a.odds)
    min_dec = (1 + threshold) / p_final
    kelly = max(0.0, (p_final * dec - 1) / (dec - 1))
    cap = 0.25 if a.odds > 600 else 1.0
    stake = min(cap, 0.25 * kelly * a.bankroll_units)

    print(f"TD_equipo        {td_team:.2f}")
    print(f"lambda           {lam:.3f}")
    print(f"P_modelo         {p_model:.1%}")
    print(f"P_mercado (sm)   {p_mkt:.1%}   (implícita con margen {implied(a.odds):.1%})")
    print(f"P_final (w={w})  {p_final:.1%}")
    print(f"Cuota justa      {decimal_to_american(1 / p_final)}")
    print(f"EV               {ev:+.1%}   (mínimo requerido {threshold:.0%})")
    print(f"Cuota mínima     {decimal_to_american(min_dec)}")
    verdict = "VALOR" if ev >= threshold else "EN LISTA" if ev >= -0.05 else "FUERA"
    print(f"Veredicto        {verdict}" + (f"  — stake {stake:.2f} u" if verdict == "APUESTA" else ""))


if __name__ == "__main__":
    main()
