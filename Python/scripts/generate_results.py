"""Génère les résultats (CSV + figures) dans le dossier Resultats/.
Usage (depuis la racine du dépôt) :  python Python/scripts/generate_results.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "Python"))
OUT = ROOT / "Resultats"
OUT.mkdir(exist_ok=True)

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from zld.params import Params
from zld.system import run
from zld.sweeps import sweep
from zld.dwsim_ref import comparison_table, ARTICLE
from zld import properties as pr

NAVY, CYAN, BLUE, VIOLET, ORANGE, CORAL = "#08183A", "#12C2D3", "#1F6FEB", "#7B5CFF", "#FF9F1C", "#FF5C5C"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.alpha": .25, "figure.dpi": 130})

p = Params()
r = run(p, "zld")
M, C = r["med"], r["cryst"]

# 1. résultats principaux
main = pd.DataFrame([
    ("Débit d'alimentation ZLD", r["m_F"], "kg/s"), ("Eau douce totale", r["water_total"], "kg/s"),
    ("NaCl cristallisé", r["salt"], "kg/s"), ("STEC", r["STEC"], "kJ/kg"), ("STEC MED", r["STEC_med"], "kJ/kg"),
    ("STEC cristalliseur", r["STEC_cryst"], "kJ/kg"), ("SEEC", r["SEEC"], "kJ/kg"),
    ("Surface spécifique", r["sA"], "m2/(kg/s)"), ("Rendement 2e principe", r["eta2"], "%"),
    ("Coût spécifique", r["eco"]["specific"], "$/m3"), ("Écart bilan masse", r["bal_mass"], "kg/s"),
    ("Écart bilan sel", r["bal_salt"], "kg/s")], columns=["indicateur", "valeur", "unité"])
main.to_csv(OUT / "resultats_principaux.csv", index=False, encoding="utf-8")

# 2. MED effet par effet
med = pd.DataFrame([{"effet": i + 1, "T_chauffe_C": e["T_h"], "T_ebullition_C": e["T_b"], "T_vapeur_C": e["T_v"],
                     "BPE_K": e["BPE"], "chaleur_kW": e["Q"] / 1e3, "distillat_kg_s": e["D"],
                     "saumure_kg_s": e["m_b"], "salinite_sortie_g_kg": e["X_b"] * 1000}
                    for i, e in enumerate(M["effects"])])
med.to_csv(OUT / "med_effet_par_effet.csv", index=False, encoding="utf-8")

# 3. comparaison DWSIM / Python
df, _ = comparison_table(p)
df.to_csv(OUT / "comparaison_dwsim_python.csv", index=False, encoding="utf-8")

# 4. balayages
sw = dict(N=sweep(p, "N", [3, 4, 5, 6, 7, 8, 9]), T_H=sweep(p, "T_H", [55, 60, 65, 70, 75, 80]),
          m_F=sweep(p, "m_F", [0.6, 0.65, 0.7, 0.75, 0.8], mode="fixed"))
for k, d in sw.items():
    d.to_csv(OUT / f"balayage_{k}.csv", index=False, encoding="utf-8")

# ---------------- figures
x = [f"Effet {i+1}" for i in range(len(M["effects"]))]
fig, ax = plt.subplots(figsize=(7, 4))
w = .38
ax.bar([i - w/2 for i in range(len(x))], [e["T_b"] for e in M["effects"]], w, label="T ébullition", color=CORAL)
ax.bar([i + w/2 for i in range(len(x))], [e["T_v"] for e in M["effects"]], w, label="T vapeur", color=BLUE)
ax.set_xticks(range(len(x))); ax.set_xticklabels(x); ax.set_ylabel("°C"); ax.set_title("Profil de température du MED")
ax.legend(); fig.tight_layout(); fig.savefig(OUT / "fig_profil_temperature.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(x, [e["X_b"] * 1000 for e in M["effects"]], "o-", color=NAVY, lw=2.5, label="Salinité")
ax.plot(x, [pr.solubility(e["T_b"]) * 1000 for e in M["effects"]], "--", color=ORANGE, lw=2.5, label="Solubilité NaCl")
ax.set_ylabel("g/kg"); ax.set_title("Concentration de la saumure par effet"); ax.legend()
fig.tight_layout(); fig.savefig(OUT / "fig_salinite.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(4.5, 4.5))
ax.bar(["Chaleur spécifique"], [r["STEC_med"]], color=CYAN, label="MED")
ax.bar(["Chaleur spécifique"], [r["STEC_cryst"]], bottom=[r["STEC_med"]], color=ORANGE, label="Cristalliseur")
ax.axhspan(*ARTICLE["STEC"], color=VIOLET, alpha=.15, label="plage de l'article")
ax.set_ylabel("kJ/kg"); ax.set_title("STEC : MED vs cristalliseur"); ax.legend()
fig.tight_layout(); fig.savefig(OUT / "fig_stec.png"); plt.close(fig)

labels = dict(N="Nombre d'effets", T_H="Température de la source de chaleur (°C)", m_F="Débit d'alimentation (kg/s)")
for k, d in sw.items():
    d = d.dropna()
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.6))
    for ax, (y, t, c) in zip(axs, [("STEC", "STEC (kJ/kg)", CORAL), ("sA", "Surface spécifique (m²/(kg/s))", CYAN),
                                    ("eta2", "Rendement 2e principe (%)", VIOLET)]):
        ax.plot(d[k], d[y], "o-", color=c, lw=2.5); ax.set_xlabel(labels[k]); ax.set_ylabel(t)
    fig.tight_layout(); fig.savefig(OUT / f"fig_balayage_{k}.png"); plt.close(fig)

s = df[df["Unité"] == "kg/s"]
fig, ax = plt.subplots(figsize=(9, 4.5))
ix = range(len(s))
ax.bar([i - w/2 for i in ix], s["DWSIM"], w, label="DWSIM", color=NAVY)
ax.bar([i + w/2 for i in ix], s["Python"], w, label="Python", color=CYAN)
ax.set_xticks(list(ix)); ax.set_xticklabels(s["Grandeur"], rotation=40, ha="right"); ax.set_ylabel("kg/s")
ax.set_title("Débits : DWSIM vs Python"); ax.legend(); fig.tight_layout()
fig.savefig(OUT / "fig_comparaison_debits.png"); plt.close(fig)
print("Résultats écrits dans", OUT)
