import math
import numpy as np

# Topes por módulo (fracción sobre λ). Ajustables con backtesting.
CAPS = {"matchup": 0.15, "fisico": 0.10, "estilo": 0.07, "arbitro": 0.05,
        "contexto": 0.08, "tendencia": 0.06, "plantilla": 0.25, "clima": 0.08}
NET_CAP = 0.30

def dc_matrix(lh, la, rho=-0.10, max_g=10):
    """Matriz Dixon-Coles normalizada (filas = local, columnas = visitante)."""
    ph = np.array([math.exp(-lh) * lh**k / math.factorial(k) for k in range(max_g + 1)])
    pa = np.array([math.exp(-la) * la**k / math.factorial(k) for k in range(max_g + 1)])
    m = np.outer(ph, pa)
    m[0, 0] *= 1 - lh * la * rho
    m[0, 1] *= 1 + lh * rho
    m[1, 0] *= 1 + la * rho
    m[1, 1] *= 1 - rho
    return m / m.sum()

def base_lambdas(mu_h, mu_a, att_h, def_a, att_a, def_h):
    """λ base: media de la competición × ataque propio × defensa rival (ratings ya contraídos a 1.0)."""
    return mu_h * att_h * def_a, mu_a * att_a * def_h

def shrink(observed, n, k=8):
    w = n / (n + k)
    return w * observed + (1 - w) * 1.0

def apply_modules(lam, adjustments):
    """adjustments: {'matchup': +0.08, 'fisico': -0.04, ...} sobre ESTE λ. Aplica topes y devuelve λ y traza."""
    total, trace = 1.0, []
    for mod, v in adjustments.items():
        cap = CAPS[mod]
        v2 = max(-cap, min(cap, v))
        total *= 1 + v2
        trace.append(f"{mod} {v2:+.0%}" + (" (tope)" if v2 != v else ""))
    total = max(1 - NET_CAP, min(1 + NET_CAP, total))
    return lam * total, trace

def mixture(lh, la, sigma=0.12, n=2_000, rho=-0.10, seed=7):
    rng = np.random.default_rng(seed)
    sh = lh * np.exp(rng.normal(-sigma**2 / 2, sigma, n))
    sa = la * np.exp(rng.normal(-sigma**2 / 2, sigma, n))
    acc = sum(dc_matrix(h, a, rho) for h, a in zip(sh, sa))
    return acc / acc.sum()

def verdict(m):
    p1, pX, p2 = float(np.tril(m, -1).sum()), float(np.trace(m)), float(np.triu(m, 1).sum())
    gap = abs(p1 - p2)
    if pX >= 0.30 or gap < 0.03:
        res, side = "EMPATE", "X"
    elif gap < 0.06:
        side = "1" if p1 > p2 else "2"
        res = "PAREJO, ligera ventaja " + ("LOCAL" if side == "1" else "VISITANTE")
    else:
        side = "1" if p1 > p2 else "2"
        res = "GANA " + ("LOCAL" if side == "1" else "VISITANTE")
    cells = [(m[i, j], f"{i}-{j}") for i in range(7) for j in range(7)
             if (side == "1" and i > j) or (side == "2" and j > i) or (side == "X" and i == j)]
    score = max(cells)[1]
    top = max(p1, p2)
    conf = "ALTA" if top >= 0.58 else "MEDIA" if top >= 0.45 else "BAJA"
    if res == "EMPATE" or gap < 0.06:
        conf = "BAJA"
    return {"1": round(p1, 3), "X": round(pX, 3), "2": round(p2, 3), "resultado": res,
            "marcador": score, "confianza": conf}

if __name__ == "__main__":
    lh, la = base_lambdas(1.55, 1.20, shrink(1.30, 15), shrink(0.85, 15), shrink(1.20, 15), shrink(0.90, 15))
    lh2, t1 = apply_modules(lh, {"matchup": 0.08, "fisico": -0.03, "plantilla": -0.10, "arbitro": 0.0})
    la2, t2 = apply_modules(la, {"matchup": -0.05, "fisico": -0.06, "estilo": 0.04, "plantilla": 0.0})
    print(f"λ base {lh:.2f}-{la:.2f} -> ajustado {lh2:.2f}-{la2:.2f}", t1, t2)
    print(verdict(mixture(lh2, la2, sigma=0.12)))
