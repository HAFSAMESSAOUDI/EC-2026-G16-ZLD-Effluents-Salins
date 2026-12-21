"""Modèle du MED à N effets en alimentation directe (éq. 1 à 12 de l'article)."""
import math
from scipy.optimize import brentq
from . import properties as pr


class ModelError(RuntimeError):
    pass


def _effect(m_f, X_f, T_f, m_h, T_h, UA):
    """Un effet : retourne dict (D, m_b, X_b, T_b, T_v, BPE, Q)."""
    lat = pr.hfg(T_h)
    Q = m_h * lat
    T_b = T_h - Q / UA                       # éq. 4
    if T_b <= 5:
        raise ModelError("Température d'effet trop basse (vapeur de chauffe trop abondante).")
    h_f = pr.h_brine(T_f, X_f) * m_f
    Dmax = m_f * (1 - X_f / 0.45)

    def Tv_of(Xb):
        bp = 0.0
        for _ in range(4):
            bp = pr.bpe(T_b - bp, Xb)
        return T_b - bp, bp

    def res(D):
        mb = m_f - D
        Xb = m_f * X_f / mb                  # éq. 2
        Tv, bp = Tv_of(Xb)
        hv = pr.h_vap(Tv) + pr.cp_vap() * bp
        return Q + h_f - D * hv - mb * pr.h_brine(T_b, Xb)   # éq. 3

    if res(1e-12) < 0:
        raise ModelError("Effet : puissance insuffisante pour évaporer (ΔT trop faible).")
    if res(Dmax) > 0:
        D = Dmax
    else:
        D = brentq(res, 1e-12, Dmax, xtol=1e-12)
    mb = m_f - D
    Xb = m_f * X_f / mb
    Tv, bp = Tv_of(Xb)
    return dict(D=D, m_b=mb, X_b=Xb, T_b=T_b, T_v=Tv, BPE=bp, Q=Q, m_f=m_f,
                X_f=X_f, T_f=T_f, m_h=m_h, T_h=T_h)


def _cascade(p, m_F, m_h1):
    effs = []
    m_f, X_f, T_f = m_F, p.X_F, p.T_F
    m_h, T_h = m_h1, p.T_H
    for i in range(p.N):
        e = _effect(m_f, X_f, T_f, m_h, T_h, p.UA_eff)
        effs.append(e)
        m_f, X_f, T_f = e["m_b"], e["X_b"], e["T_b"]       # éq. 8, 10, 11
        m_h, T_h = e["D"], e["T_v"]                         # éq. 9
    return effs


def _condenser(p, D_N, Tv_N):
    C = p.m_cw_med * 4186.0
    eps = 1 - math.exp(-p.UA_cond / C)                       # éq. 7
    return D_N * pr.hfg(Tv_N) - C * eps * (Tv_N - p.T_cw)


def solve_med(p, m_F):
    """Résout le MED pour un débit d'alimentation donné ; retourne dict de résultats."""
    def R(m_h1):
        try:
            effs = _cascade(p, m_F, m_h1)
        except ModelError:
            return 1e9
        return _condenser(p, effs[-1]["D"], effs[-1]["T_v"])

    lo, hi = 1e-4, 1.5 * m_F
    # recherche d'un intervalle de signe
    n = 24
    grid = [lo + (hi - lo) * k / n for k in range(n + 1)]
    vals = [R(g) for g in grid]
    a = b = None
    for k in range(n):
        if vals[k] < 0 <= vals[k + 1]:
            a, b = grid[k], grid[k + 1]
            break
    if a is None:
        raise ModelError("Pas de solution MED : vérifiez T_H, UA, eau de refroidissement.")
    m_h1 = brentq(R, a, b, xtol=1e-12)
    effs = _cascade(p, m_F, m_h1)
    last = effs[-1]
    C = p.m_cw_med * 4186.0
    Q_cond = last["D"] * pr.hfg(last["T_v"])
    T_cw_out = p.T_cw + Q_cond / C
    # puissance de pompage (éq. 12)
    rho_f = [pr.rho_brine(e["T_f"], e["X_f"]) for e in effs]
    E_feed = sum(e["m_f"] * p.dP_feed / (rf * p.eta_pump) for e, rf in zip(effs, rho_f))
    E_cw = p.m_cw_med * p.dP_cw / (1000.0 * p.eta_pump)
    D_tot = sum(e["D"] for e in effs)
    E_dist = D_tot * p.dP_dist / (1000.0 * p.eta_pump)
    return dict(effects=effs, m_h1=m_h1, Q_heat=m_h1 * pr.hfg(p.T_H), D_total=D_tot,
                m_b=last["m_b"], X_b=last["X_b"], T_b=last["T_b"], T_v_last=last["T_v"],
                Q_cond=Q_cond, T_cw_out=T_cw_out, E_el=E_feed + E_cw + E_dist,
                m_F=m_F, X_F=p.X_F, GOR=D_tot / m_h1)


def find_feed_for_xmax(p, lo=0.15, hi=2.5):
    """Débit d'alimentation m_F tel que X_b,N = X_max_MED (condition ZLD de l'article)."""
    def f(m):
        try:
            return solve_med(p, m)["X_b"] - p.X_max_MED
        except ModelError:
            return None
    # 1) essai rapide autour de valeurs typiques
    for a, b in ((0.4, 1.6), (0.2, 1.0), (1.0, 2.5), (0.15, 0.4)):
        fa, fb = f(a), f(b)
        if fa is not None and fb is not None and fa > 0 >= fb:
            return brentq(f, a, b, xtol=1e-9)
    # 2) balayage de secours
    grid = [lo + (hi - lo) * k / 30 for k in range(31)]
    vals = [(g, f(g)) for g in grid]
    vals = [(g, v) for g, v in vals if v is not None]
    for (g1, v1), (g2, v2) in zip(vals, vals[1:]):
        if v1 > 0 >= v2:
            return brentq(f, g1, g2, xtol=1e-9)
    raise ModelError("Configuration infaisable : avec ces UA, cette T_H et cette eau de refroidissement, le MED ne peut pas atteindre la salinité visée (écart de température disponible insuffisant). Réduisez N ou augmentez T_H.")
