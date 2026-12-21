"""Système ZLD complet : MED + cristalliseur, bilans, indicateurs et économie."""
import math
from . import properties as pr
from . import med as medm
from . import crystallizer as cry
from .med import ModelError
from .economics import economics


def U_evap(T_c):
    """Coefficient global des évaporateurs (W/m2K), El-Dessouky."""
    return (1.9695 + 1.2057e-2 * T_c - 8.5989e-5 * T_c**2 + 2.5651e-7 * T_c**3) * 1e3


def run(p, mode="zld"):
    """
    mode = "zld"   : le débit d'alimentation est calculé pour que X_b,N = X_max_MED.
    mode = "fixed" : le débit p.m_F est imposé (X_b,N est alors une sortie).
    """
    m_F = medm.find_feed_for_xmax(p) if mode == "zld" else p.m_F
    M = medm.solve_med(p, m_F)
    if M["X_b"] > pr.solubility(M["T_b"]) + 1e-9:
        warn = (f"Salinité en sortie MED ({M['X_b']:.3f}) > solubilité "
                f"({pr.solubility(M['T_b']):.3f}) : risque d'entartrage dans le MED.")
    else:
        warn = None
    C = cry.solve_crystallizer(p, M["m_b"], M["X_b"], M["T_b"])

    # --- bilans ---
    water_out = M["D_total"] + C["V"]
    salt_out = C["m_s"]
    bal_mass = m_F - water_out - salt_out
    bal_water = m_F * (1 - p.X_F) - water_out
    bal_salt = m_F * p.X_F - salt_out

    # --- indicateurs ---
    Q_th = M["Q_heat"] + C["Q_heat"]
    STEC = Q_th / m_F / 1e3                      # kJ/kg
    SEEC = (M["E_el"] + C["E_el"]) / m_F / 1e3   # kJ/kg
    # surfaces d'échange (m2)
    A_eff = [p.UA_eff / U_evap(e["T_b"]) for e in M["effects"]]
    A_cond = p.UA_cond / p.U_evap_cond
    A_hc = p.UA_heater / p.U_evap_cond
    A_cc = p.UA_cond_cryst / p.U_evap_cond
    A_tot = sum(A_eff) + A_cond + A_hc + A_cc
    sA = A_tot / m_F
    w_art = pr.w_sep_article(p.X_F, p.T_0)
    w_pitz = pr.w_sep_pitzer(p.X_F, p.T_0)
    T0K, THK = p.T_0 + 273.15, p.T_H + 273.15
    ex_in = Q_th * (1 - T0K / THK) + M["E_el"] + C["E_el"]
    eta2 = m_F * w_art / ex_in
    eta2_pitzer = m_F * w_pitz / ex_in

    res = dict(m_F=m_F, med=M, cryst=C, warning=warn,
               water_med=M["D_total"], water_cryst=C["V"], water_total=water_out,
               salt=salt_out, bal_mass=bal_mass, bal_water=bal_water, bal_salt=bal_salt,
               Q_th=Q_th, STEC=STEC, SEEC=SEEC, STEC_med=M["Q_heat"] / m_F / 1e3,
               STEC_cryst=C["Q_heat"] / m_F / 1e3, A_eff=A_eff, A_cond=A_cond,
               A_heater=A_hc, A_cond_cryst=A_cc, A_tot=A_tot, sA=sA,
               w_sep_article=w_art, w_sep_pitzer=w_pitz, eta2=eta2 * 100,
               eta2_pitzer=eta2_pitzer * 100, steam_total=M["m_h1"] + C["m_h"],
               recovery_water=water_out / (m_F * (1 - p.X_F)))
    res["eco"] = economics(p, res)
    return res
