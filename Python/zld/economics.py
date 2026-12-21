"""Modèle économique (éq. 35 à 41 et tableau 6 de l'article)."""
import math
from . import properties as pr


def economics(p, r):
    m_F = r["m_F"]
    rho_F = pr.rho_brine(p.T_F, p.X_F)
    cap = m_F / rho_F * 86400.0                       # m3/jour de saumure traitée
    A_med = sum(r["A_eff"]) + r["A_cond"]
    c_med = 1082 + 2549 * A_med                       # MED (évaporateurs + condenseur)
    flow_cryst = r["med"]["m_b"] / pr.rho_brine(r["med"]["T_b"], r["med"]["X_b"]) * 86400.0
    c_cry = 28531 * math.log(max(flow_cryst, 1.01)) + 18824      # cristalliseur (tableau 6)
    c_ls = 25.31 * cap
    c_tank = (95.42 + 75.66) * cap * 1.0              # stockage alimentation + distillat (1 jour)
    c_ut, c_ot = 41.09 * cap, 83.4 * cap
    dcc = c_med + c_cry + c_ls + c_tank + c_ut + c_ot            # éq. 35
    icc = 0.10 * dcc                                              # éq. 36
    ccc = dcc + icc                                               # éq. 37
    i, n = p.interest, p.life
    crf = i * (1 + i) ** n / ((1 + i) ** n - 1)                   # éq. 38
    capex = ccc * crf                                             # éq. 39
    vol_year = cap * 365 * p.availability                         # m3 de saumure / an
    t_h = 8760 * p.availability
    steam_kg_year = r["steam_total"] * 3600 * t_h
    c_th = steam_kg_year / 1000 * p.steam_price
    c_el = (r["med"]["E_el"] + r["cryst"]["E_el"]) / 1000 * t_h * p.elec_price
    c_la, c_ch, c_re = 0.03 * vol_year, 0.019 * vol_year, 0.02 * vol_year
    opex = c_th + c_el + c_la + c_ch + c_re                       # éq. 40
    specific = (capex + opex) / vol_year                          # éq. 41
    return dict(capacity_m3_day=cap, vol_year=vol_year, dcc=dcc, icc=icc, capital=ccc,
                crf=crf, capex=capex, opex=opex, c_th=c_th, c_el=c_el, c_labor=c_la,
                c_chem=c_ch, c_maint=c_re, specific=specific,
                specific_capex=capex / vol_year, specific_opex=opex / vol_year,
                specific_thermal=c_th / vol_year,
                breakdown=dict(MED=c_med, Cristalliseur=c_cry, Stockage=c_tank,
                               Autres=c_ls + c_ut + c_ot))
