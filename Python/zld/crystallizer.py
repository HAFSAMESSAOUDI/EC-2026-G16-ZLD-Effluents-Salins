"""Cristalliseur évaporatif sous vide avec recirculation (éq. 13 à 29 de l'article)."""
import math
from scipy.optimize import brentq
from . import properties as pr
from .med import ModelError

Q_CRYST = 66.4e3   # J/kg de NaCl : chaleur de cristallisation (≈ -ΔH_diss/M)
CP_W = 4186.0


def solve_crystallizer(p, m_b, X_b, T_b):
    """
    m_b, X_b, T_b : saumure concentrée sortant du MED.
    ZLD : toute l'eau de m_b est évaporée (V) et tout le sel sort en cristaux (s).
    """
    V = m_b * (1 - X_b)             # éq. 13
    s = m_b * X_b                   # éq. 14

    # Condenseur du cristalliseur (éq. 27-28) -> température de la vapeur
    C_cw = p.m_cw_cryst * CP_W
    eps = 1 - math.exp(-p.UA_cond_cryst / C_cw)
    Tv = p.T_cw + 5.0
    for _ in range(30):
        Tv = p.T_cw + V * pr.hfg(Tv) / (C_cw * eps)
    # Température dans la chambre (éq. 26) : Tc = Tv + BPE(solution saturée)
    Tc = Tv + 8.0
    for _ in range(30):
        Xs = pr.solubility(Tc)
        Tc = Tv + pr.bpe(Tv, Xs)
    Xs = pr.solubility(Tc)
    bp = Tc - Tv
    L = pr.h_vap(Tv) + pr.cp_vap() * bp - CP_W * Tc     # chaleur à fournir par kg de vapeur

    def parts(m_r):
        X_r = Xs + (s / m_r) * (1 - Xs) * (1 / p.R_c - 1)      # éq. 22-24 (taux R_c)
        cb, cr = pr.cp_brine(T_b, X_b), pr.cp_brine(Tc, X_r)
        C = m_b * cb + m_r * cr
        T_mix = (m_b * cb * T_b + m_r * cr * Tc) / C           # éq. 15-17
        T_out = p.T_H - (p.T_H - T_mix) * math.exp(-p.UA_heater / C)   # éq. 18
        return X_r, C, T_mix, T_out

    def res(m_r):
        X_r, C, T_mix, T_out = parts(m_r)
        return C * (T_out - Tc) + s * Q_CRYST - V * L          # éq. 20 + 25

    if p.T_H <= Tc + 1:
        raise ModelError("Source de chaleur trop froide pour le cristalliseur (T_H ≤ T chambre).")
    lo, hi = 0.05, 500.0
    if res(hi) < 0:
        raise ModelError("Cristalliseur : pas de solution (T_H trop proche de la température de chambre).")
    if res(lo) > 0:
        m_r = lo
    else:
        m_r = brentq(res, lo, hi, xtol=1e-10)
    X_r, C, T_mix, T_out = parts(m_r)
    Q_h = C * (T_out - T_mix)
    m_mix = m_b + m_r
    X_mix = (m_b * X_b + m_r * X_r) / m_mix
    rho = pr.rho_brine(T_mix, X_mix)
    E_el = m_mix * p.dP_recirc / (rho * p.eta_pump) \
        + p.m_cw_cryst * p.dP_cw / (1000.0 * p.eta_pump) \
        + V * p.dP_dist / (1000.0 * p.eta_pump)                # éq. 29
    Q_cond = V * pr.hfg(Tv)
    return dict(V=V, m_s=s, m_r=m_r, X_r=X_r, X_s=Xs, T_c=Tc, T_v=Tv, BPE=bp,
                T_mix=T_mix, T_out=T_out, X_mix=X_mix, m_mix=m_mix, Q_heat=Q_h,
                m_h=Q_h / pr.hfg(p.T_H), Q_cond=Q_cond,
                T_cw_out=p.T_cw + Q_cond / C_cw, E_el=E_el,
                X_after_flash=Xs + s * (1 - Xs) / (p.R_c * (m_r + s)))
