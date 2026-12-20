"""
Interface graphique ZLD - MED + cristalliseur évaporatif
Lancer :  streamlit run app.py
"""
import copy
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# le paquet zld se trouve dans ../Python
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "Python"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from zld.params import Params
from zld import properties as pr
from zld.system import run
from zld.med import ModelError
from zld.sweeps import sweep
from zld.dwsim_ref import comparison_table, DWSIM, ARTICLE
from Resultats.flowsheet_3d import read_flowsheet, DEFAULT_SOURCE
from GUI.flowsheet3d.embed import embedded_scene

# ------------------------------------------------------------------ design
NAVY, BLUE, CYAN, VIOLET = "#08183A", "#1F6FEB", "#12D6E3", "#7B5CFF"
ORANGE, CORAL, GREEN = "#FF9F1C", "#FF5C5C", "#17C48A"
# code couleur du procédé : eau = bleu, vapeur = corail, saumure = gris-bleu, NaCl = orange
WATER, RED, GREYBLUE, TEAL = "#2E8BFF", CORAL, "#5B7C99", "#12C2D3"

st.set_page_config(page_title="ZLD | MED + Cristalliseur", page_icon="💧", layout="wide")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Poppins:wght@600;700;800&family=Space+Grotesk:wght@500;700&display=swap');

.stApp, .stApp p, .stApp li, .stApp label, .stApp input, .stApp textarea,
.stApp [data-testid="stWidgetLabel"] *, .stApp [data-testid="stCaptionContainer"] *,
.stApp [data-testid="stExpander"] summary p, .stApp button p {
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stIconMaterial"], .material-icons, [class*="material-symbols"] {
    font-family: 'Material Symbols Rounded' !important;
}
.stApp { background: radial-gradient(1200px 500px at 85% -10%, #E6DDFF 0%, rgba(230,221,255,0) 60%),
                     radial-gradient(900px 500px at -10% 10%, #D3F6FB 0%, rgba(211,246,251,0) 55%), #F2F6FC; }
.block-container { padding-top: 2.2rem; max-width: 1320px; }
.stApp p, .stApp li { font-size: 1.08rem; line-height: 1.65; }
.stApp [data-testid="stWidgetLabel"] p { font-size: 1.02rem; font-weight: 500; color: %NAVY%; }
h1, h2, h3, h4 { font-family: 'Poppins', sans-serif !important; color: %NAVY%; letter-spacing: -0.01em; }
h2 { font-size: 1.75rem !important; font-weight: 700 !important; }
h3 { font-size: 1.4rem !important; font-weight: 700 !important; }

/* ---------- barre latérale ---------- */
section[data-testid="stSidebar"] { background: linear-gradient(180deg, #071533 0%, #0B2A6B 55%, #3B2A9E 100%); }
section[data-testid="stSidebar"] * { color: #EAF1FF; }
.brand { display:flex; gap:12px; align-items:center; margin: 6px 0 4px 0; }
.brand .logo { width:48px; height:48px; border-radius:14px; display:flex; align-items:center; justify-content:center;
    font-size:1.6rem; background: linear-gradient(135deg, %CYAN%, %VIOLET%); box-shadow: 0 6px 18px rgba(18,214,227,.45); }
.brand .t { font-family:'Poppins',sans-serif; font-weight:800; font-size:1.45rem; line-height:1.1; color:white; }
.brand .s { font-size:.85rem; opacity:.8; }
.sb-info { font-size:.92rem; line-height:1.5; opacity:.9; margin:8px 0; }
.sb-ref { background: rgba(255,255,255,.09); border-radius:12px; padding:10px 12px; font-size:.82rem; line-height:1.45; }
section[data-testid="stSidebar"] [data-baseweb="radio"] > div:first-child { display:none; }
section[data-testid="stSidebar"] div[role="radiogroup"] { gap: 6px; }
section[data-testid="stSidebar"] label[data-baseweb="radio"] { width:100%; padding:11px 14px; border-radius:12px;
    transition: background .15s ease; background: rgba(255,255,255,.05); }
section[data-testid="stSidebar"] label[data-baseweb="radio"]:hover { background: rgba(255,255,255,.16); }
section[data-testid="stSidebar"] label[data-baseweb="radio"]:has(input:checked) {
    background: linear-gradient(90deg, %CYAN%, %BLUE% 70%); box-shadow: 0 6px 16px rgba(18,214,227,.35); }
section[data-testid="stSidebar"] label[data-baseweb="radio"] p { font-size: 1.1rem !important; font-weight: 700; margin:0; }
section[data-testid="stSidebar"] hr { border-color: rgba(255,255,255,.18); }

/* ---------- en-têtes de page ---------- */
.hero { position:relative; overflow:hidden; background: linear-gradient(120deg, #071533 0%, #123C9C 50%, %VIOLET% 100%);
    color:white; padding: 38px 42px; border-radius: 24px; margin-bottom: 20px; box-shadow: 0 18px 40px rgba(18,60,156,.28); }
.hero:after { content:""; position:absolute; right:-70px; top:-70px; width:300px; height:300px; border-radius:50%;
    background: radial-gradient(circle, rgba(18,214,227,.55), rgba(18,214,227,0) 70%); }
.hero h1 { font-family:'Poppins',sans-serif !important; color:white !important; font-size: 2.9rem; font-weight:800;
    line-height:1.12; margin:0 0 12px 0; max-width: 900px; }
.hero h1 .hl { background: linear-gradient(90deg, %CYAN%, #9CF6FF, %ORANGE%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.hero p { font-size: 1.2rem; margin: 4px 0; opacity:.95; max-width: 820px; position:relative; z-index:1; }
.hero .who { font-size:1rem; opacity:.8; margin-top:12px; }
.pagehead { display:flex; align-items:center; gap:18px; padding: 20px 26px; border-radius: 20px; margin-bottom: 20px; color:white;
    box-shadow: 0 12px 28px rgba(8,24,58,.18); }
.pagehead .ic { font-size:2.3rem; width:66px; height:66px; border-radius:18px; display:flex; align-items:center; justify-content:center;
    background: rgba(255,255,255,.2); }
.pagehead h1 { font-family:'Poppins',sans-serif !important; color:white !important; margin:0; font-size:2.2rem; font-weight:800; line-height:1.15; }
.pagehead p { margin:2px 0 0 0; font-size:1.08rem; opacity:.92; }

.chips { display:flex; flex-wrap:wrap; gap:12px; margin: 4px 0 22px 0; }
.chip { flex: 1 1 190px; background:white; border-radius:18px; padding:14px 18px; box-shadow: 0 6px 18px rgba(8,24,58,.08); }
.chip .n { font-family:'Space Grotesk',sans-serif; font-size:2rem; font-weight:700; line-height:1.1; }
.chip .d { font-size:.98rem; color:#4B5D78; }

/* ---------- cartes ---------- */
.card { background:white; border-radius:20px; padding: 20px 22px 18px 22px; height:100%; position:relative; overflow:hidden;
    box-shadow: 0 8px 22px rgba(8,24,58,.09); }
.card:before { content:""; position:absolute; left:0; top:0; right:0; height:6px; background: var(--g); }
.card .ci { width:46px; height:46px; border-radius:14px; display:flex; align-items:center; justify-content:center;
    font-size:1.5rem; background: var(--g); margin-bottom:10px; }
.card h4 { margin: 0 0 8px 0; font-size:1.3rem; font-weight:700; }
.card ul { margin:0; padding-left:20px; color:#2C3E5C; }
.card li { font-size:1.02rem !important; margin-bottom:3px; }

.kpi { border-radius:20px; padding:18px 20px; color:white; position:relative; overflow:hidden; background: var(--g);
    box-shadow: 0 12px 26px rgba(8,24,58,.18); min-height: 150px; }
.kpi:after { content:""; position:absolute; right:-30px; bottom:-30px; width:120px; height:120px; border-radius:50%; background: rgba(255,255,255,.14); }
.kpi .l { font-size:.98rem; font-weight:700; opacity:.95; }
.kpi .v { font-family:'Space Grotesk',sans-serif; font-size:2.35rem; font-weight:700; line-height:1.15; margin-top:2px; }
.kpi .u { font-size:1rem; font-weight:500; opacity:.9; margin-left:4px; }
.kpi .s { font-size:.92rem; opacity:.92; margin-top:4px; }
.kpi .b { display:inline-block; margin-top:8px; padding:3px 10px; border-radius:999px; background: rgba(255,255,255,.25); font-size:.85rem; font-weight:700; }
.mini { background:white; border-radius:16px; padding:12px 16px; border-left:6px solid var(--c); box-shadow: 0 6px 16px rgba(8,24,58,.08); }
.mini .l { font-size:.92rem; color:#4B5D78; }
.mini .v { font-family:'Space Grotesk',sans-serif; font-size:1.7rem; font-weight:700; color:%NAVY%; }

.lock { background: repeating-linear-gradient(135deg, #E7ECF5, #E7ECF5 10px, #EEF2F9 10px, #EEF2F9 20px); border-radius:12px;
    padding:9px 14px; margin:6px 0; color:#42536E; font-size:1rem; border:1px dashed #B7C3D8; }
.ok { background: linear-gradient(90deg, #D6F8EA, #EAFBF4); color:#0B6B47; padding:12px 16px; border-radius:14px; font-weight:700;
    border-left:6px solid %GREEN%; font-size:1.05rem; }
.warn { background: linear-gradient(90deg, #FFE9CC, #FFF5E6); color:#8A4B00; padding:12px 16px; border-radius:14px; font-weight:700;
    border-left:6px solid %ORANGE%; font-size:1.05rem; margin-bottom:8px; }

/* ---------- boutons ---------- */
.stButton>button, .stDownloadButton>button { border:0; border-radius:14px; font-weight:700; padding:.75rem 1.6rem;
    background: linear-gradient(90deg, %CYAN%, %BLUE% 55%, %VIOLET%); color:white; box-shadow: 0 10px 22px rgba(31,111,235,.35);
    transition: transform .15s ease, box-shadow .15s ease; }
.stButton>button p, .stDownloadButton>button p { font-size:1.12rem !important; font-weight:700; color:white; }
.stButton>button:hover, .stDownloadButton>button:hover { transform: translateY(-2px); box-shadow: 0 14px 28px rgba(31,111,235,.45); color:white; border:0; }
.stButton>button:focus-visible { outline: 3px solid %ORANGE%; outline-offset: 2px; }
.bigbtn .stButton>button { padding: 1.1rem 2.6rem; border-radius: 18px; }
.bigbtn .stButton>button p { font-size:1.4rem !important; }

/* ---------- widgets ---------- */
[data-testid="stExpander"] { background:white; border-radius:16px !important; border:0 !important; box-shadow: 0 6px 16px rgba(8,24,58,.08); margin-bottom:10px; }
[data-testid="stExpander"] summary p { font-size:1.2rem; font-weight:700; font-family:'Poppins',sans-serif; color:%NAVY%; }
[data-testid="stVerticalBlockBorderWrapper"] { border-radius:18px; }
div[data-testid="stDataFrame"] { border-radius:14px; overflow:hidden; box-shadow: 0 6px 16px rgba(8,24,58,.08); }

/* ---------- animation du schéma ---------- */
.flow { stroke-dasharray: 8 7; animation: dash 1.1s linear infinite; }
.flowslow { stroke-dasharray: 5 6; animation: dash 1.8s linear infinite; }
@keyframes dash { to { stroke-dashoffset: -15; } }
.crys { animation: fall 2.6s ease-in infinite; }
.c2 { animation-delay: .8s; } .c3 { animation-delay: 1.6s; }
@keyframes fall { 0% { transform: translateY(-8px); opacity:0; } 25% { opacity:1; } 100% { transform: translateY(36px); opacity:0; } }
@media (prefers-reduced-motion: reduce) { .flow, .flowslow, .crys { animation: none; } }
</style>
"""
for _k, _v in dict(NAVY=NAVY, BLUE=BLUE, CYAN=CYAN, VIOLET=VIOLET, ORANGE=ORANGE, GREEN=GREEN).items():
    CSS = CSS.replace(f"%{_k}%", _v)
st.markdown(CSS, unsafe_allow_html=True)


def H(s):
    """HTML sans indentation ni lignes vides (sinon Streamlit le traite comme du Markdown)."""
    return "\n".join(l.strip() for l in s.splitlines() if l.strip())


def html(s):
    st.markdown(H(s), unsafe_allow_html=True)


def page_head(icon, title, sub, c1, c2):
    html(f"""<div class="pagehead" style="background:linear-gradient(110deg,{c1},{c2})">
    <div class="ic">{icon}</div><div><h1>{title}</h1><p>{sub}</p></div></div>""")


def kpi(col, label, value, unit="", sub="", g=(BLUE, VIOLET), icon="", badge=None):
    b = f'<div class="b">{badge}</div>' if badge else ""
    col.markdown(H(f"""<div class="kpi" style="--g:linear-gradient(135deg,{g[0]},{g[1]})">
    <div class="l">{icon} {label}</div><div class="v">{value}<span class="u">{unit}</span></div>
    <div class="s">{sub}</div>{b}</div>"""), unsafe_allow_html=True)


def mini(col, label, value, color):
    col.markdown(H(f"""<div class="mini" style="--c:{color}"><div class="l">{label}</div>
    <div class="v">{value}</div></div>"""), unsafe_allow_html=True)


def in_range(v, lo, hi):
    return "✔ dans la plage de l'article" if lo <= v <= hi else "▲ hors plage de l'article"


def style_fig(fig, title=None, h=400):
    fig.update_layout(template="plotly_white", height=h, title=dict(text=title, font=dict(size=19, family="Poppins, sans-serif", color=NAVY)),
                      font=dict(family="DM Sans, sans-serif", size=14, color=NAVY),
                      margin=dict(l=12, r=12, t=60 if title else 20, b=12),
                      legend=dict(orientation="h", y=-0.22), plot_bgcolor="white", paper_bgcolor="white",
                      colorway=[BLUE, CORAL, ORANGE, VIOLET, GREEN])
    return fig


# ------------------------------------------------------------------ état
DEF = Params()
FIELDS = {  # clé -> (min, max, pas, libellé, unité, facteur d'affichage)
    "X_F": (0.03, 0.10, 0.001, "Salinité alimentation", "kg/kg", 1),
    "T_F": (15.0, 45.0, 1.0, "Température alimentation", "°C", 1),
    "m_F": (0.3, 1.2, 0.01, "Débit d'alimentation (mode imposé)", "kg/s", 1),
    "N": (3, 9, 1, "Nombre d'effets MED", "", 1),
    "T_H": (60.0, 85.0, 1.0, "Température vapeur de chauffe", "°C", 1),
    "UA_eff": (20.0, 80.0, 1.0, "UA par effet", "kW/K", 1e3),
    "UA_cond": (20.0, 80.0, 1.0, "UA condenseur MED", "kW/K", 1e3),
    "m_cw_med": (5.0, 40.0, 1.0, "Eau de refroidissement MED", "kg/s", 1),
    "T_cw": (15.0, 35.0, 1.0, "Température eau de refroidissement", "°C", 1),
    "UA_heater": (10.0, 60.0, 1.0, "UA réchauffeur cristalliseur", "kW/K", 1e3),
    "UA_cond_cryst": (10.0, 60.0, 1.0, "UA condenseur cristalliseur", "kW/K", 1e3),
    "m_cw_cryst": (5.0, 40.0, 1.0, "Eau de refroidissement cristalliseur", "kg/s", 1),
    "R_c": (0.5, 1.0, 0.01, "Taux de cristallisation Rc", "", 1),
    "X_max_MED": (0.20, 0.265, 0.005, "Salinité visée sortie MED", "kg/kg", 1),
    "eta_pump": (0.5, 0.9, 0.01, "Rendement des pompes", "", 1),
}


def init_state():
    if "page" not in st.session_state:
        st.session_state.page = "1 · Présentation"
    for k, (_, _, _, _, _, f) in FIELDS.items():
        key = f"w_{k}"
        if key not in st.session_state:
            st.session_state[key] = float(getattr(DEF, k)) / f if k != "N" else int(DEF.N)
    for k, v in dict(mode="zld", steam_price=DEF.steam_price, elec_price=DEF.elec_price,
                     interest=DEF.interest * 100, life=int(DEF.life)).items():
        st.session_state.setdefault(f"w_{k}", v)


def reset_params():
    for k, (_, _, _, _, _, f) in FIELDS.items():
        st.session_state[f"w_{k}"] = float(getattr(DEF, k)) / f if k != "N" else int(DEF.N)
    st.session_state["w_mode"] = "zld"
    st.session_state.pop("res", None)


def go_calc():
    st.session_state.page = "2 · Calcul"
    st.session_state.autorun = True


def build_params():
    p = Params()
    for k, (_, _, _, _, _, f) in FIELDS.items():
        v = st.session_state[f"w_{k}"] * f
        setattr(p, k, int(round(v)) if k == "N" else float(v))
    p.steam_price = float(st.session_state["w_steam_price"])
    p.elec_price = float(st.session_state["w_elec_price"])
    p.interest = float(st.session_state["w_interest"]) / 100
    p.life = float(st.session_state["w_life"])
    return p


@st.cache_data(show_spinner=False)
def cached_run(pd_, mode):
    return run(Params(**pd_), mode)


def compute():
    p = build_params()
    try:
        st.session_state.res = cached_run(p.dict(), st.session_state["w_mode"])
        st.session_state.res_params = p
        st.session_state.err = None
    except ModelError as e:
        st.session_state.res = None
        st.session_state.err = str(e)


init_state()

# ------------------------------------------------------------------ barre latérale
PAGES = ["1 · Présentation", "2 · Calcul", "3 · Résultats", "4 · DWSIM vs Python",
         "5 · Économie", "6 · Méthodologie", "Flowsheet 3D interactif"]
if st.query_params.get("view") == "3d" and not st.session_state.get("_url_page_initialized"):
    st.session_state.page = PAGES[-1]
    st.session_state._url_page_initialized = True
with st.sidebar:
    html("""<div class="brand"><div class="logo">💧</div><div><div class="t">Projet ZLD</div>
    <div class="s">MED + cristalliseur</div></div></div>
    <div class="sb-info">Évaporation &amp; Cristallisation<br>FST Settat · Univ. Hassan 1er<br>F.I : PIC · 2026</div>""")
    st.markdown("---")
    st.radio("Navigation", PAGES, key="page", label_visibility="collapsed")
    st.markdown("---")
    html("""<div class="sb-ref">Référence : Chen et al.,<br><i>Desalination</i> 502 (2021) 114928</div>""")
page = st.session_state.page

# Keep flowsheet controls and metadata outside the 3D viewport.
if page == PAGES[-1]:
    units, streams = read_flowsheet(DEFAULT_SOURCE)
    tags = [u["tag"] for u in units]
    with st.sidebar:
        st.markdown("---")
        st.markdown("### Flowsheet DWSIM")
        k1, k2 = st.columns(2)
        k1.metric("Équipements", len(units))
        k2.metric("Flux", len(streams))
        selected = st.selectbox("Équipement à examiner", ["Vue globale", *tags], key="flowsheet_equipment_picker")
        selected_tag = None if selected == "Vue globale" else selected
        st.session_state.flowsheet_equipment = selected_tag
        if selected_tag:
            unit = next(u for u in units if u["tag"] == selected_tag)
            st.markdown(f"**{unit['tag']}**  \n{unit['type']}")
            functions = {"Valve": "Régulation / isolement du flux", "HeatExchanger": "Échange thermique", "Cooler": "Refroidissement", "Heater": "Chauffage", "Vessel": "Séparation / flash", "Mixer": "Mélange des flux", "Reactor_Conversion": "Conversion selon le modèle DWSIM", "UnitOp_Crystallizer": "Cristallisation"}
            st.caption("Fonction : " + functions.get(unit["type"], "Type déclaré par DWSIM"))
            incoming = [s["tag"] for s in streams if s.get("dst") == selected_tag]
            outgoing = [s["tag"] for s in streams if s.get("src") == selected_tag]
            st.caption("Entrants : " + (", ".join(incoming) if incoming else "entrée externe / aucun"))
            st.caption("Sortants : " + (", ".join(outgoing) if outgoing else "sortie externe / aucun"))
            current = st.session_state.get("res")
            if current:
                measured = {}
                med_effects = current.get("med", {}).get("effects", [])
                if selected_tag.startswith("HX-"):
                    idx = int(selected_tag[3:]) - 1
                    if idx < len(med_effects):
                        measured["Température vapeur chauffante"] = med_effects[idx].get("T_h")
                flash_tags = ["Flash_1", "V-2", "Flash-3", "flash-4", "Flash -5"]
                if selected_tag in flash_tags:
                    idx = flash_tags.index(selected_tag)
                    if idx < len(med_effects):
                        measured["Température d’ébullition"] = med_effects[idx].get("T_b")
                if selected_tag == "COND-MED":
                    measured["Température vapeur"] = current.get("med", {}).get("T_v_last")
                if selected_tag == "CRY-1":
                    measured["Température mélange"] = current.get("cryst", {}).get("T_mix")
                if selected_tag == "COND-CRYST":
                    measured["Température vapeur"] = current.get("cryst", {}).get("T_v")
                if selected_tag == "HEAT-C":
                    measured["Température de chauffe"] = getattr(st.session_state.get("res_params"), "T_H", None)
                values = [(label, value) for label, value in measured.items() if isinstance(value, (int, float))]
                if values:
                    st.markdown("**Paramètres disponibles · simulation**")
                    for label, value in values:
                        st.caption(f"{label} : {value:.2f} °C")
            st.caption("Aucune cote mécanique n’est déduite de ces données.")
        st.markdown("**Couleurs des flux**")
        for color, label in [("#1261a0", "Saumure saline"), ("#f28c28", "Vapeur"), ("#16bde0", "Condensat / eau douce"), ("#f4c542", "Vapeur chauffante / énergie"), ("#075e45", "Mother Liquor"), ("#ffffff", "Cristaux NaCl")]:
            st.markdown(f'<div style="display:flex;align-items:center;gap:.55rem;margin:.28rem 0;font-size:.86rem"><span style="width:22px;height:5px;border-radius:4px;background:{color};display:inline-block"></span>{label}</div>', unsafe_allow_html=True)
        st.caption("Glisser : orbiter · molette : zoomer · clic droit : déplacer · cliquer un équipement pour le sélectionner.")
        if st.session_state.get("res"):
            st.caption("Thermal View : températures disponibles dans la dernière simulation.")
        else:
            st.caption("Thermal View disponible après une simulation ; aucune température n’est ajoutée artificiellement.")
        st.caption("Les dimensions, altitudes et intérieurs cutaway non décrits dans le DWXMZ sont des aides visuelles estimées.")

# =================================================================== 1. Présentation
if page == PAGES[0]:
    html("""<div class="hero"><h1><span class="hl">Zero Liquid Discharge</span> : de l'eau douce et du sel, sans aucun rejet liquide</h1>
    <p>Un évaporateur multi-effets concentre la saumure, puis un cristalliseur évaporatif récupère le NaCl solide.</p>
    <div class="who">Encadrante : Pr. Messaoudi Hafsa · Simulation DWSIM + modèle Python + interface interactive</div></div>""")

    html("""<div class="chips">
    <div class="chip" style="border-bottom:5px solid #12D6E3"><div class="n" style="color:#0AA9B6">5 effets</div><div class="d">MED à alimentation directe</div></div>
    <div class="chip" style="border-bottom:5px solid #FF5C5C"><div class="n" style="color:#E04545">75 °C</div><div class="d">vapeur de chauffe</div></div>
    <div class="chip" style="border-bottom:5px solid #5B7C99"><div class="n" style="color:#4A6784">260 g/kg</div><div class="d">saumure à la sortie du MED</div></div>
    <div class="chip" style="border-bottom:5px solid #FF9F1C"><div class="n" style="color:#E08600">0 rejet</div><div class="d">eau douce + NaCl solide</div></div>
    </div>""")

    effects = "".join(f"""<rect x="{96+i*118}" y="86" width="100" height="112" rx="16" fill="url(#ge)" stroke="#9CF6FF" stroke-width="1.5"/>
    <text x="{146+i*118}" y="130" text-anchor="middle" font-size="19" font-weight="700" fill="white" font-family="Poppins,sans-serif">Effet {i+1}</text>
    <text x="{146+i*118}" y="154" text-anchor="middle" font-size="13" fill="#D6F6FF">HX-{i+1} · Flash</text>
    <text x="{146+i*118}" y="176" text-anchor="middle" font-size="12" fill="#BFE9FF">VALVE-{i+1}</text>""" for i in range(5))
    brine = "".join(f'<line class="flow" x1="{196+i*118}" y1="142" x2="{214+i*118}" y2="142" stroke="#8FB3D9" stroke-width="3.5" marker-end="url(#ab)"/>' for i in range(4))
    vap = "".join(f'<path class="flowslow" d="M{146+i*118},200 Q{205+i*118},250 {264+i*118},200" fill="none" stroke="#FF7A7A" stroke-width="2.6" marker-end="url(#ar)"/>' for i in range(4))
    svg = f"""<div style="background:linear-gradient(135deg,#071533,#0E2C70);border-radius:24px;padding:14px 10px 6px 10px;box-shadow:0 18px 40px rgba(8,24,58,.3)">
<svg viewBox="0 0 1000 380" xmlns="http://www.w3.org/2000/svg" style="width:100%;font-family:'DM Sans',sans-serif">
<defs>
<linearGradient id="ge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#12B8E6"/><stop offset="1" stop-color="#3B5BDB"/></linearGradient>
<linearGradient id="gc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFB020"/><stop offset="1" stop-color="#FF6B3D"/></linearGradient>
<linearGradient id="gw" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2E8BFF"/><stop offset="1" stop-color="#12D6E3"/></linearGradient>
<marker id="ab" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#8FB3D9"/></marker>
<marker id="ar" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#FF7A7A"/></marker>
<marker id="aw" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#4DB8FF"/></marker>
</defs>
<text x="24" y="34" font-size="20" font-weight="700" fill="white" font-family="Poppins,sans-serif">Schéma du procédé</text>
<text x="24" y="56" font-size="13" fill="#9FB6DD">flux animés : saumure (gris-bleu), vapeur (corail), eau douce (bleu), cristaux NaCl (orange)</text>
<line class="flow" x1="14" y1="142" x2="94" y2="142" stroke="#8FB3D9" stroke-width="3.5" marker-end="url(#ab)"/>
<text x="14" y="122" font-size="13" font-weight="700" fill="#BFD3F0">S1_BRINE</text>
<text x="14" y="168" font-size="12" fill="#9FB6DD">70 g/kg · 30 °C</text>
{effects}{brine}{vap}
<line class="flow" x1="30" y1="300" x2="30" y2="212" stroke="#FF7A7A" stroke-width="3.5"/>
<path class="flow" d="M30,212 L30,200 L96,200 L96,176" fill="none" stroke="#FF7A7A" stroke-width="3.5" marker-end="url(#ar)"/>
<text x="42" y="300" font-size="14" font-weight="700" fill="#FF9B9B">Vapeur de chauffe 75 °C</text>
<path class="flowslow" d="M146,200 L146,200" stroke="none"/>
<rect x="560" y="290" width="160" height="58" rx="14" fill="url(#gw)"/>
<text x="640" y="314" text-anchor="middle" font-size="15" font-weight="700" fill="white" font-family="Poppins,sans-serif">Condenseur MED</text>
<text x="640" y="334" text-anchor="middle" font-size="12" fill="#E6F7FF">COND-MED · eau 25 °C</text>
<path class="flowslow" d="M618,200 L618,288" fill="none" stroke="#FF7A7A" stroke-width="2.6" marker-end="url(#ar)"/>
<line class="flow" x1="720" y1="319" x2="800" y2="319" stroke="#4DB8FF" stroke-width="3.5" marker-end="url(#aw)"/>
<text x="808" y="324" font-size="15" font-weight="700" fill="#7CCBFF">Eau douce</text>
<line class="flow" x1="696" y1="142" x2="770" y2="142" stroke="#8FB3D9" stroke-width="3.5" marker-end="url(#ab)"/>
<text x="682" y="120" font-size="13" font-weight="700" fill="#BFD3F0">saumure concentrée</text>
<text x="700" y="168" font-size="13" fill="#FFD28A">≈ 260 g/kg</text>
<rect x="774" y="74" width="212" height="148" rx="20" fill="url(#gc)" stroke="#FFE2A8" stroke-width="1.5"/>
<text x="880" y="108" text-anchor="middle" font-size="20" font-weight="700" fill="white" font-family="Poppins,sans-serif">Cristalliseur</text>
<text x="880" y="136" text-anchor="middle" font-size="13" fill="#FFF3DD">CRY-1 · chauffage HEAT-C</text>
<text x="880" y="156" text-anchor="middle" font-size="13" fill="#FFF3DD">flash sous vide</text>
<text x="880" y="176" text-anchor="middle" font-size="13" fill="#FFF3DD">liqueur mère recyclée</text>
<line class="flow" x1="880" y1="72" x2="880" y2="26" stroke="#4DB8FF" stroke-width="3" marker-end="url(#aw)"/>
<text x="892" y="42" font-size="12" fill="#7CCBFF">vapeur → eau douce</text>
<polygon class="crys" points="836,232 846,244 836,256 826,244" fill="#FFD27A"/>
<polygon class="crys c2" points="880,232 890,244 880,256 870,244" fill="#FFB020"/>
<polygon class="crys c3" points="924,232 934,244 924,256 914,244" fill="#FF9F1C"/>
<text x="880" y="292" text-anchor="middle" font-size="16" font-weight="700" fill="#FFC15A">Cristaux de NaCl</text>
</svg></div>"""
    st.markdown(H(svg), unsafe_allow_html=True)
    st.write("")
    c1, c2, c3 = st.columns(3, gap="large")
    c1.markdown(H("""<div class="card" style="--g:linear-gradient(135deg,#12D6E3,#1F6FEB)"><div class="ci">🧪</div><h4>Composants</h4><ul><li>Eau (H₂O)</li>
    <li>Chlorure de sodium (NaCl)</li><li>Ions Na⁺ et Cl⁻ (DWSIM)</li>
    <li>Sel considéré seul, comme dans l'article</li></ul></div>"""), unsafe_allow_html=True)
    c2.markdown(H("""<div class="card" style="--g:linear-gradient(135deg,#7B5CFF,#C04CFF)"><div class="ci">📐</div><h4>Propriétés et modèles</h4><ul>
    <li>Eau/vapeur : IAPWS-IF97</li><li>cp saumure : El-Dessouky</li>
    <li>Élévation du point d'ébullition : Pitzer</li>
    <li>Solubilité NaCl : éq. 23 de l'article</li><li>DWSIM : NRTL électrolytes</li></ul></div>"""), unsafe_allow_html=True)
    c3.markdown(H("""<div class="card" style="--g:linear-gradient(135deg,#FFB020,#FF6B3D)"><div class="ci">📋</div><h4>Hypothèses</h4><ul><li>Régime permanent</li>
    <li>Pas de pertes thermiques</li><li>Distillat sans sel</li>
    <li>Vapeur totalement condensée à saturation</li><li>Alimentation directe (forward feed)</li></ul></div>"""), unsafe_allow_html=True)
    st.write("")
    st.info("**Principe** : le MED concentre la saumure jusqu'à ≈ 260 g/kg (proche de la saturation) ; "
            "le cristalliseur évapore l'eau restante et fait précipiter tout le sel. "
            "Aucun rejet liquide : eau douce + NaCl solide.")
    st.markdown('<div class="bigbtn">', unsafe_allow_html=True)
    st.button("▶  Lancer le calcul", on_click=go_calc, type="primary")
    st.markdown('</div>', unsafe_allow_html=True)

# =================================================================== 2. Calcul
elif page == PAGES[1]:
    page_head("⚙️", "Calcul du procédé", "Réglez les paramètres d'opération à gauche, les résultats se mettent à jour à droite.",
              BLUE, VIOLET)
    L, R = st.columns([1, 1.5], gap="large")
    with L:
        st.subheader("🔒 Éléments figés (comme dans DWSIM)")
        for t in ["Composants : H₂O, NaCl (Na⁺, Cl⁻)", "Topologie : MED à alimentation directe + cristalliseur à recirculation",
                  "Équations : bilans masse, sel, énergie, UA·ΔT, BPE (Pitzer)", "Solubilité : Xs = 0,2628 + 62,75·10⁻⁶T + 1,08·10⁻⁶T²",
                  "Vapeur de chauffe saturée (MED et réchauffeur)"]:
            st.markdown(f'<div class="lock">🔒 {t}</div>', unsafe_allow_html=True)
        st.subheader("🎛️ Paramètres modifiables")
        st.radio("Mode de calcul", ["zld", "fixed"], key="w_mode", horizontal=True,
                 format_func=lambda x: "ZLD : débit calculé" if x == "zld" else "Débit imposé")
        groups = {"💧 Alimentation": ["X_F", "T_F", "m_F"], "🏭 MED": ["N", "T_H", "UA_eff", "UA_cond", "X_max_MED"],
                  "❄️ Eau de refroidissement": ["T_cw", "m_cw_med", "m_cw_cryst"],
                  "🧂 Cristalliseur": ["UA_heater", "UA_cond_cryst", "R_c"], "⚡ Pompes": ["eta_pump"]}
        for g, ks in groups.items():
            with st.expander(g, expanded=(g in ("💧 Alimentation", "🏭 MED"))):
                for k in ks:
                    lo, hi, stp, lab, unit, f = FIELDS[k]
                    d = float(getattr(DEF, k)) / f if k != "N" else int(DEF.N)
                    dis = (k == "m_F" and st.session_state["w_mode"] == "zld")
                    st.slider(f"{lab} [{unit}]  · DWSIM/article : {d:g}" if unit else f"{lab}  · réf. : {d:g}",
                              min_value=type(stp)(lo) if k == "N" else float(lo),
                              max_value=type(stp)(hi) if k == "N" else float(hi),
                              step=stp, key=f"w_{k}", disabled=dis)
        b1, b2 = st.columns(2)
        run_clicked = b1.button("Recalculer", width="stretch")
        b2.button("Valeurs DWSIM", on_click=reset_params, width="stretch")
    if run_clicked or st.session_state.pop("autorun", False) or "res" not in st.session_state:
        with st.spinner("Résolution du MED et du cristalliseur…"):
            compute()
    with R:
        st.subheader("📊 Calcul détaillé")
        if st.session_state.get("err"):
            st.markdown(f'<div class="warn">⚠ {st.session_state.err}</div>', unsafe_allow_html=True)
        r = st.session_state.get("res")
        if r:
            if r["warning"]:
                st.markdown(f'<div class="warn">⚠ {r["warning"]}</div>', unsafe_allow_html=True)
            ok = abs(r["bal_mass"]) < 1e-6 and abs(r["bal_salt"]) < 1e-6
            st.markdown(f'<div class="{"ok" if ok else "warn"}">{"✔ Bilan ZLD vérifié (masse, eau, sel)" if ok else "⚠ Bilan non fermé"}'
                        f" · débit d'alimentation = {r['m_F']:.3f} kg/s</div>", unsafe_allow_html=True)
            st.write("")
            m1, m2, m3 = st.columns(3)
            mini(m1, "Débit d'alimentation", f"{r['m_F']:.3f} kg/s", GREYBLUE)
            mini(m2, "Eau douce produite", f"{r['water_total']:.3f} kg/s", WATER)
            mini(m3, "NaCl cristallisé", f"{r['salt']:.4f} kg/s", ORANGE)
            st.write("")
            M, C = r["med"], r["cryst"]
            df = pd.DataFrame([{"Effet": i + 1, "T chauffe (°C)": e["T_h"], "T ébullition (°C)": e["T_b"],
                                "T vapeur (°C)": e["T_v"], "BPE (K)": e["BPE"], "Chaleur (kW)": e["Q"] / 1e3,
                                "Distillat (kg/s)": e["D"], "Saumure (kg/s)": e["m_b"],
                                "Salinité sortie (g/kg)": e["X_b"] * 1000} for i, e in enumerate(M["effects"])])
            st.markdown("#### MED : effet par effet")
            st.dataframe(df.round(3), hide_index=True, width="stretch")
            st.markdown("#### Cristalliseur")
            cdf = pd.DataFrame([
                ("Eau évaporée (V)", C["V"], "kg/s"), ("Sel cristallisé", C["m_s"], "kg/s"),
                ("Recirculation (liqueur mère)", C["m_r"], "kg/s"), ("Salinité liqueur mère", C["X_r"] * 1000, "g/kg"),
                ("Solubilité à T chambre", C["X_s"] * 1000, "g/kg"), ("T chambre", C["T_c"], "°C"),
                ("T vapeur / condenseur", C["T_v"], "°C"), ("T après réchauffeur", C["T_out"], "°C"),
                ("Chaleur réchauffeur", C["Q_heat"] / 1e3, "kW"), ("Vapeur de chauffe", C["m_h"], "kg/s")],
                columns=["Grandeur", "Valeur", "Unité"])
            st.dataframe(cdf.round(3), hide_index=True, width="stretch")
            st.markdown("#### Bilan global")
            bdf = pd.DataFrame([("Alimentation", r["m_F"]), ("Eau douce MED", r["water_med"]),
                                ("Eau douce cristalliseur", r["water_cryst"]), ("Sel NaCl", r["salt"]),
                                ("Écart bilan masse", r["bal_mass"])], columns=["Flux", "kg/s"])
            st.dataframe(bdf.round(5), hide_index=True, width="stretch")
            st.button("Voir les résultats →", on_click=lambda: st.session_state.update(page=PAGES[2]))

# =================================================================== 3. Résultats
elif page == PAGES[2]:
    page_head("📈", "Résultats et indicateurs", "Performances énergétiques, profils du MED et études paramétriques.",
              "#0AA9B6", BLUE)
    r = st.session_state.get("res")
    if not r:
        st.warning("Lancez d'abord un calcul (page 2).")
        st.stop()
    p = st.session_state.res_params
    k = st.columns(5, gap="medium")
    kpi(k[0], "STEC", f"{r['STEC']:.0f}", "kJ/kg", f"article : {ARTICLE['STEC'][0]}–{ARTICLE['STEC'][1]}",
        (CORAL, "#FF8A4C"), "🔥", in_range(r["STEC"], *ARTICLE["STEC"]))
    kpi(k[1], "SEEC", f"{r['SEEC']:.1f}", "kJ/kg", "électricité spécifique", (BLUE, "#12B8E6"), "⚡")
    kpi(k[2], "Rendement 2ᵉ principe", f"{r['eta2']:.1f}", "%", f"article : {ARTICLE['eta2'][0]}–{ARTICLE['eta2'][1]} %",
        (VIOLET, "#C04CFF"), "♻️", in_range(r["eta2"], *ARTICLE["eta2"]))
    kpi(k[3], "Surface spécifique", f"{r['sA']:.0f}", "m²/(kg/s)", f"article : {ARTICLE['sA'][0]}–{ARTICLE['sA'][1]}",
        ("#0AA9B6", "#17C48A"), "📏", in_range(r["sA"], *ARTICLE["sA"]))
    c_ok = abs(r["eco"]["specific"] - ARTICLE["cost"]) / ARTICLE["cost"] <= 0.2
    kpi(k[4], "Coût", f"{r['eco']['specific']:.2f}", "$/m³", f"article : {ARTICLE['cost']}",
        (ORANGE, "#FF6B3D"), "💰", "✔ à ±20 % de l'article" if c_ok else "▲ écart > 20 %")
    st.write("")
    M, C = r["med"], r["cryst"]
    idx = [f"Effet {i+1}" for i in range(len(M["effects"]))]
    a, b = st.columns(2)
    fig = go.Figure()
    fig.add_bar(x=idx, y=[e["T_b"] for e in M["effects"]], name="T ébullition", marker_color=RED)
    fig.add_bar(x=idx, y=[e["T_v"] for e in M["effects"]], name="T vapeur", marker_color=WATER)
    a.plotly_chart(style_fig(fig.update_layout(barmode="group", yaxis_title="°C"), "Profil de température du MED"),
                   width="stretch")
    fig = go.Figure()
    fig.add_scatter(x=idx, y=[e["X_b"] * 1000 for e in M["effects"]], name="Salinité", mode="lines+markers",
                    line=dict(color=GREYBLUE, width=4), marker=dict(size=10))
    fig.add_scatter(x=idx, y=[pr.solubility(e["T_b"]) * 1000 for e in M["effects"]], name="Solubilité NaCl",
                    line=dict(color=ORANGE, dash="dash", width=3))
    b.plotly_chart(style_fig(fig.update_layout(yaxis_title="g/kg"), "Concentration de la saumure par effet"),
                   width="stretch")
    a, b = st.columns(2)
    fig = go.Figure()
    fig.add_bar(x=["Chaleur spécifique"], y=[r["STEC_med"]], name="MED", marker_color=TEAL)
    fig.add_bar(x=["Chaleur spécifique"], y=[r["STEC_cryst"]], name="Cristalliseur", marker_color=ORANGE)
    fig.add_hrect(y0=ARTICLE["STEC"][0], y1=ARTICLE["STEC"][1], line_width=0, fillcolor="rgba(123,92,255,.15)",
                  annotation_text="plage de l'article", annotation_position="top left")
    a.plotly_chart(style_fig(fig.update_layout(barmode="stack", yaxis_title="kJ/kg"), "STEC : MED vs cristalliseur"),
                   width="stretch")
    fig = go.Figure(go.Pie(labels=["Eau douce MED", "Eau douce cristalliseur", "NaCl"],
                           values=[r["water_med"], r["water_cryst"], r["salt"]], hole=.55,
                           marker_colors=[WATER, TEAL, ORANGE]))
    b.plotly_chart(style_fig(fig, "Répartition des produits (ZLD)"), width="stretch")

    st.subheader("🔬 Études paramétriques")
    st.caption("Équivalent des figures 4 à 8 de l'article (mode ZLD : le débit est recalculé à chaque point).")
    if st.button("Lancer les balayages (≈ 20 s)"):
        with st.spinner("Calcul des balayages…"):
            q = copy.deepcopy(p)
            st.session_state.sw = dict(
                N=sweep(q, "N", [3, 4, 5, 6, 7, 8, 9]),
                T_H=sweep(q, "T_H", [55, 60, 65, 70, 75, 80]),
                m_F=sweep(q, "m_F", [0.6, 0.65, 0.7, 0.75, 0.8], mode="fixed"))
    sw = st.session_state.get("sw")
    if sw:
        labels = dict(N="Nombre d'effets", T_H="Température source de chaleur (°C)", m_F="Débit d'alimentation (kg/s)")
        for var, df in sw.items():
            d = df.dropna()
            cols = st.columns(3)
            for c, (y, t, col) in zip(cols, [("STEC", "STEC (kJ/kg)", RED), ("sA", "Surface spécifique (m²/(kg/s))", TEAL),
                                              ("eta2", "Rendement 2ᵉ principe (%)", VIOLET)]):
                f = go.Figure(go.Scatter(x=d[var], y=d[y], mode="lines+markers", line=dict(color=col, width=4),
                                         marker=dict(size=10)))
                f.update_layout(xaxis_title=labels[var], yaxis_title=t)
                c.plotly_chart(style_fig(f, t, 310), width="stretch")
            if len(d) < len(df):
                st.caption(f"Points non réalisables ignorés pour « {labels[var]} » (ΔT disponible insuffisant).")
        allr = pd.concat({k: v for k, v in sw.items()})
        st.download_button("⬇ Exporter les balayages (CSV)", allr.to_csv().encode("utf-8"), "balayages_zld.csv")

    st.subheader("📦 Export")
    summary = pd.DataFrame([("m_F", r["m_F"], "kg/s"), ("STEC", r["STEC"], "kJ/kg"), ("SEEC", r["SEEC"], "kJ/kg"),
                            ("sA", r["sA"], "m²/(kg/s)"), ("eta2", r["eta2"], "%"),
                            ("cout", r["eco"]["specific"], "$/m3")], columns=["indicateur", "valeur", "unité"])
    st.download_button("⬇ Résultats principaux (CSV)", summary.to_csv(index=False).encode("utf-8"), "resultats_zld.csv")

# =================================================================== 4. DWSIM vs Python
elif page == PAGES[3]:
    page_head("⚖️", "Comparaison DWSIM / Python", "Mêmes entrées dans les deux outils, écarts en % et interprétation.",
              VIOLET, "#C04CFF")
    p = build_params()
    try:
        df, rr = comparison_table(p)
    except ModelError as e:
        st.error(str(e))
        st.stop()
    st.caption("Mêmes entrées dans les deux outils : 0,75 kg/s, 70 g/kg, 30 °C, vapeur à 75 °C, UA = 50 kW/K par échangeur, "
               "eau de refroidissement 20 kg/s à 25 °C.")
    html("""<div style="display:flex;gap:10px;flex-wrap:wrap;margin:4px 0 12px 0">
    <span style="background:#D6F8EA;color:#0B6B47;padding:6px 14px;border-radius:999px;font-weight:700">écart &lt; 5 %</span>
    <span style="background:#FFE9CC;color:#8A4B00;padding:6px 14px;border-radius:999px;font-weight:700">5 à 15 %</span>
    <span style="background:#FFD9D9;color:#9B1C1C;padding:6px 14px;border-radius:999px;font-weight:700">&gt; 15 %</span></div>""")

    def color(v):
        if pd.isna(v):
            return ""
        a = abs(v)
        return ("background-color:#D6F8EA" if a < 5 else "background-color:#FFE9CC" if a < 15
                else "background-color:#FFD9D9")
    st.dataframe(df.style.map(color, subset=["Écart (%)"]).format(
        {"DWSIM": "{:.4g}", "Python": "{:.4g}", "Écart (%)": "{:+.1f}"}), hide_index=True, width="stretch", height=600)
    sub = df[df["Unité"] == "kg/s"].copy()
    fig = go.Figure()
    fig.add_bar(x=sub["Grandeur"], y=sub["DWSIM"], name="DWSIM", marker_color=NAVY)
    fig.add_bar(x=sub["Grandeur"], y=sub["Python"], name="Python", marker_color=CYAN)
    st.plotly_chart(style_fig(fig.update_layout(barmode="group", yaxis_title="kg/s", xaxis_tickangle=-35),
                              "Débits : DWSIM vs Python", 460), width="stretch")
    D = DWSIM
    st.subheader("📝 Interprétation")
    with st.container(border=True):
        st.markdown(f"""
- **Distillat MED total** : {D['med_total_distillate']:.3f} kg/s (DWSIM) contre {rr['med']['D_total']:.3f} kg/s (Python), écart de l'ordre de quelques %. Les deux outils s'accordent sur la quantité d'eau produite par le MED.
- **Vapeur de chauffe** : DWSIM impose 0,30 kg/s alors que Python la **calcule** par bilan UA·ΔT ({rr['med']['m_h1']:.3f} kg/s). Le facteur de performance (GOR) est de {D['med_total_distillate']/D['steam']['m']:.1f} dans DWSIM et de {rr['med']['GOR']:.1f} dans Python : la valeur DWSIM correspond à un apport de chaleur non entièrement valorisé (rendements des échangeurs HX entre 41 % et 97 %).
- **Répartition par effet** : écarts plus marqués sur l'effet 1 et l'effet 5. Dans DWSIM, la chaleur de l'effet 1 sert surtout à préchauffer l'alimentation (710 kW pour 0,245 kg/s évaporés), tandis que Python résout l'équilibre complet effet par effet avec BPE.
- **Salinité en sortie du MED** : {0.0525/D['effects']['m_brine'][4]:.2f} kg/kg dans DWSIM, au-dessus de la solubilité (≈ 0,265) : le modèle d'électrolytes ne précipite pas le sel dans le MED. Python signale ce risque par une alerte.
- **Cristalliseur** : dans le fichier DWSIM, {D['mother_liquor_NaCl']:.3f} kg/s de NaCl restent dans la liqueur mère (non recyclée) et seuls {D['crystals_NaCl']:.3f} kg/s cristallisent, soit environ 60 % du sel. Le modèle Python ferme la boucle de recirculation (ZLD) et récupère tout le sel ; c'est une piste d'amélioration du schéma DWSIM (recycler `MOTHER_LIQUOR`).
- **Fiabilité** : DWSIM donne une simulation rapide, avec un modèle thermodynamique rigoureux (NRTL électrolytes), mais plusieurs grandeurs y sont imposées. Python est entièrement paramétrable et reproductible, au prix de corrélations simplifiées (BPE de Pitzer à 25 °C, cp de El-Dessouky).
""")

# =================================================================== 5. Économie
elif page == PAGES[4]:
    page_head("💰", "Analyse économique", "CAPEX, OPEX et coût de l'eau produite, avec des prix modifiables.",
              "#E08600", CORAL)
    c = st.columns(4)
    c[0].number_input("Prix de la vapeur ($/t)", 0.0, 30.0, step=0.5, key="w_steam_price")
    c[1].number_input("Prix de l'électricité ($/kWh)", 0.0, 0.5, step=0.005, key="w_elec_price", format="%.3f")
    c[2].number_input("Taux d'intérêt (%)", 1.0, 15.0, step=0.5, key="w_interest")
    c[3].number_input("Durée de vie (ans)", 10, 40, step=1, key="w_life")
    r = st.session_state.get("res")
    if not r:
        st.warning("Lancez d'abord un calcul (page 2).")
        st.stop()
    p = build_params()
    try:
        r = cached_run(p.dict(), st.session_state["w_mode"])
    except ModelError as e:
        st.error(str(e))
        st.stop()
    e = r["eco"]
    st.write("")
    k = st.columns(4, gap="medium")
    kpi(k[0], "Coût spécifique", f"{e['specific']:.2f}", "$/m³", f"article : {ARTICLE['cost']} $/m³", (ORANGE, "#FF6B3D"), "💵")
    kpi(k[1], "CAPEX annualisé", f"{e['specific_capex']:.2f}", "$/m³", f"investissement {e['capital']/1e3:.0f} k$", (BLUE, "#12B8E6"), "🏗️")
    kpi(k[2], "OPEX", f"{e['specific_opex']:.2f}", "$/m³", f"dont chaleur {e['specific_thermal']:.2f}", (VIOLET, "#C04CFF"), "🔧")
    kpi(k[3], "Capacité", f"{e['capacity_m3_day']:.0f}", "m³/j", "saumure traitée", ("#0AA9B6", "#17C48A"), "🚰")
    st.write("")
    a, b = st.columns(2)
    labels = list(e["breakdown"].keys())
    fig = go.Figure(go.Bar(x=labels, y=[e["breakdown"][l] / 1e3 for l in labels],
                           marker_color=[TEAL, ORANGE, VIOLET, "#B8C4D0"]))
    a.plotly_chart(style_fig(fig.update_layout(yaxis_title="k$"), "Coûts d'investissement directs"), width="stretch")
    fig = go.Figure(go.Bar(x=["Chaleur", "Électricité", "Main d'œuvre", "Produits chimiques", "Maintenance"],
                           y=[e["c_th"], e["c_el"], e["c_labor"], e["c_chem"], e["c_maint"]],
                           marker_color=[RED, ORANGE, GREYBLUE, TEAL, "#B8C4D0"]))
    b.plotly_chart(style_fig(fig.update_layout(yaxis_title="$/an"), "Coûts d'exploitation annuels"), width="stretch")
    st.info("Avec une source de chaleur gratuite (chaleur fatale), le coût spécifique baisse d'environ le coût de la chaleur : "
            f"≈ {e['specific'] - e['specific_thermal']:.2f} $/m³. L'article annonce 1,16 $/m³ dans ce scénario. "
            "L'écart avec l'article vient surtout du CAPEX : les surfaces d'échange et le volume des réservoirs ne sont pas détaillés dans l'article.")

# =================================================================== 6. Méthodologie
elif page == PAGES[5]:
    page_head("📚", "Méthodologie", "Équations, hypothèses et références du modèle Python.", "#08183A", BLUE)
    with st.container(border=True):
        st.markdown(r"""
**Modèle MED (éq. 1 à 12).** Pour chaque effet $i$ :
$\dot m_{f}=\dot m_b+\dot D$ ; $\dot m_b X_b=\dot m_f X_f$ ; $\dot m_h h_{fg}=UA\,(T_h-T_b)$ ;
$\dot m_h h_{fg}+\dot m_f h_f=\dot D\,h_v+\dot m_b h_b$ ; $T_b=T_v+BPE(X_b)$.
La vapeur de l'effet $i$ chauffe l'effet $i+1$ ; le condenseur final impose le niveau de température bas.
La vapeur de chauffe du premier effet est trouvée par une résolution de racine (Brent) sur le bilan du condenseur.

**Condition ZLD.** Le débit d'alimentation est ajusté pour que la saumure sortant du dernier effet atteigne $X_{b,N}=0{,}26$ kg/kg
(juste sous la solubilité de NaCl).

**Cristalliseur (éq. 13 à 29).** Mélange avec la liqueur mère, chauffage ($\varepsilon$-NTU), flash sous vide, cristallisation
avec un taux $R_c$. La recirculation $\dot m_r$ est trouvée par un bilan d'énergie : $C(T_{out}-T_c)+\dot m_s q_{cr}=\dot V L$.

**Indicateurs (éq. 30 à 34).** STEC, SEEC, surface spécifique, rendement du second principe
$\eta_{II}=\dot m_F w_{sep}/[\dot Q(1-T_0/T_H)+\dot E]$ avec $w_{sep}$ de l'éq. 34 (mélange idéal). Un travail minimal rigoureux
(activités de Pitzer) est aussi calculé.

**Économie (éq. 35 à 41).** CAPEX annualisé par le facteur de recouvrement du capital, plus OPEX (vapeur, électricité,
main d'œuvre, produits chimiques, maintenance), rapportés au volume de saumure traité.

**Hypothèses spécifiques à ce code** : eau de refroidissement à 25 °C et 20 kg/s pour chaque condenseur (valeurs du fichier DWSIM) ;
coefficients globaux des condenseurs et du réchauffeur fixés à 3 kW/m²K ; chaleur de cristallisation de NaCl 66 kJ/kg ;
BPE calculé avec les coefficients de Pitzer à 25 °C ; stockage dimensionné pour une journée.

**Références.** Chen et al., *Desalination* 502 (2021) 114928 ; Sharqawy et al. (2010) ; El-Dessouky & Ettouney (2002) ;
Wagner & Kretzschmar, IAPWS-IF97 ; Pitzer (1973).
""")


# =================================================================== 7. Flowsheet 3D DWSIM
else:
    st.markdown("""<style>
    [data-testid="stAppViewBlockContainer"] {max-width:none!important;width:100%!important;padding:1.0rem .65rem .25rem!important}
    [data-testid="stIFrame"] {width:100%!important;margin:0!important}
    [data-testid="stIFrame"] iframe {width:100%!important;height:calc(100vh - 145px)!important;min-height:700px!important;border:0!important}
    </style>""", unsafe_allow_html=True)
    page_head("🏭", "Flowsheet 3D interactif", "Implantation et connexions issues du fichier DWSIM fourni.", BLUE, CYAN)
    st.button("← Retour à la présentation", key="flowsheet_back", on_click=lambda: st.session_state.update(page=PAGES[0]))
    selected = st.session_state.get("flowsheet_equipment")
    thermal = {}
    result = st.session_state.get("res")
    params = st.session_state.get("res_params")
    if result:
        effects = result.get("med", {}).get("effects", [])
        flash_tags = ["Flash_1", "V-2", "Flash-3", "flash-4", "Flash -5"]
        for i, effect in enumerate(effects[:5]):
            if i < len(flash_tags) and isinstance(effect.get("T_b"), (int, float)):
                thermal[flash_tags[i]] = float(effect["T_b"])
            if isinstance(effect.get("T_h"), (int, float)):
                thermal[f"HX-{i + 1}"] = float(effect["T_h"])
        med = result.get("med", {})
        cryst = result.get("cryst", {})
        for tag, value in [("COND-MED", med.get("T_v_last")), ("CRY-1", cryst.get("T_mix")),
                           ("COND-CRYST", cryst.get("T_v")), ("HEAT-C", getattr(params, "T_H", None))]:
            if isinstance(value, (int, float)):
                thermal[tag] = float(value)
    scene = embedded_scene(selected, st.session_state.get("flowsheet_reset_nonce", 0), thermal)
    st.iframe(scene, height=1000, width="stretch")
