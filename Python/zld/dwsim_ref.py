"""
Valeurs de référence extraites du fichier DWSIM `cristali_dwsim_backup.dwxmz`
(script d'extraction : scripts/extract_dwsim.py).  Modèle thermodynamique : NRTL / électrolytes.
Températures en °C, débits en kg/s, puissances en kW.
"""
import copy
import pandas as pd
from .system import run

DWSIM = dict(
    feed=dict(m=0.75, T=30.0, X=0.07),
    steam=dict(m=0.30, T=75.0, P_kPa=38.5),
    cooling=dict(m=20.0, T_in=25.0, T_out_med=26.85, T_out_cryst=25.72),
    effects=dict(
        T_vapor=[70.98, 64.99, 58.35, 51.18, 47.05],
        D=[0.24489, 0.10813, 0.09126, 0.09365, 0.06262],
        m_brine=[0.50511, 0.39699, 0.30573, 0.21208, 0.14946],
        P_kPa=[30.4, 22.9, 16.4, 10.9, 8.0],
        Q_kW=[710.37, 240.04, 203.38, 212.30, 145.22],
    ),
    med_total_distillate=0.60054,
    Q_cond_med_kW=155.38,
    Q_cond_cryst_kW=60.28,
    fresh_water_total=0.62467,
    crystals_NaCl=0.03172,
    mother_liquor_NaCl=0.02077,
    cryst_vapor=0.02413,
    cryst_T=45.0,
)

ARTICLE = dict(STEC=(895, 955), sA=(125, 140), eta2=(10, 17), cost=4.17,
               cost_waste_heat=1.16, m_F_ref=0.76, STEC_MED_N5=(450, 520))


def comparison_table(p):
    """Tableau DWSIM vs Python aux mêmes conditions d'entrée (alimentation imposée)."""
    q = copy.deepcopy(p)
    q.m_F = DWSIM["feed"]["m"]
    q.X_F = DWSIM["feed"]["X"]
    q.T_F = DWSIM["feed"]["T"]
    r = run(q, "fixed")
    M, C = r["med"], r["cryst"]
    rows = []

    def add(name, unit, dw, py):
        err = (py - dw) / dw * 100 if dw else float("nan")
        rows.append(dict(Grandeur=name, Unité=unit, DWSIM=dw, Python=py, **{"Écart (%)": err}))

    for i, e in enumerate(M["effects"][:5]):
        add(f"T vapeur effet {i+1}", "°C", DWSIM["effects"]["T_vapor"][i], e["T_v"])
    for i, e in enumerate(M["effects"][:5]):
        add(f"Distillat effet {i+1}", "kg/s", DWSIM["effects"]["D"][i], e["D"])
    add("Distillat MED total", "kg/s", DWSIM["med_total_distillate"], M["D_total"])
    add("Saumure sortie MED", "kg/s", DWSIM["effects"]["m_brine"][4], M["m_b"])
    add("Salinité sortie MED", "kg/kg", 0.0525 / DWSIM["effects"]["m_brine"][4], M["X_b"])
    add("Vapeur de chauffe MED", "kg/s", DWSIM["steam"]["m"], M["m_h1"])
    add("Chaleur MED (effet 1)", "kW", DWSIM["effects"]["Q_kW"][0], M["Q_heat"] / 1e3)
    add("Condenseur MED", "kW", DWSIM["Q_cond_med_kW"], M["Q_cond"] / 1e3)
    add("Condenseur cristalliseur", "kW", DWSIM["Q_cond_cryst_kW"], C["Q_cond"] / 1e3)
    add("Eau évaporée cristalliseur", "kg/s", DWSIM["cryst_vapor"], C["V"])
    add("Eau douce totale", "kg/s", DWSIM["fresh_water_total"], r["water_total"])
    add("Cristaux de NaCl", "kg/s", DWSIM["crystals_NaCl"], C["m_s"])
    return pd.DataFrame(rows), r
