"""Études paramétriques (équivalent des figures 4 à 8 et 12 de l'article)."""
import copy
import pandas as pd
from .system import run
from .med import ModelError


def _row(r, extra):
    d = dict(m_F=r["m_F"], X_b_MED=r["med"]["X_b"], STEC=r["STEC"],
                STEC_MED=r["STEC_med"], STEC_cryst=r["STEC_cryst"], SEEC=r["SEEC"],
                sA=r["sA"], eta2=r["eta2"], cost=r["eco"]["specific"],
                m_recirc=r["cryst"]["m_r"], T_c=r["cryst"]["T_c"])
    d.update(extra)
    return d


def sweep(p, name, values, mode="zld"):
    rows = []
    for v in values:
        q = copy.deepcopy(p)
        setattr(q, name, type(getattr(p, name))(v) if name == "N" else v)
        try:
            rows.append(_row(run(q, mode), {name: v}))
        except ModelError:
            rows.append({name: v})
    return pd.DataFrame(rows)
