from __future__ import annotations

import json
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import plotly.graph_objects as go

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "DWSIM" / "Projet_ZLD_MED_Cristalliseur.dwxmz.dwxmz"
PALETTE = {
    "brine": "#1261A0",       # bleu
    "vapor": "#F28C28",       # orange
    "water": "#16BDE0",       # cyan
    "energy": "#F4C542",      # jaune
    "mother": "#075E45",      # vert fonce
    "crystal": "#FFFFFF",     # blanc, bord gris pour contraste
    "other": "#718096",
}
STEEL = "#AAB9C5"
STEEL_DARK = "#526777"


def read_flowsheet(source: Path = DEFAULT_SOURCE):
    """Read equipment, drawing coordinates, stream directions and true DWSIM tags."""
    with zipfile.ZipFile(source) as archive:
        xml_name = next(n for n in archive.namelist() if n.lower().endswith(".xml"))
        root = ET.fromstring(archive.read(xml_name))
    sim = {o.findtext("Name"): o for o in root.find("SimulationObjects")}
    gfx = {g.findtext("Name"): g for g in root.find("GraphicObjects")}
    units, streams = [], []
    for oid, graphic in gfx.items():
        obj = sim[oid]
        tag = graphic.findtext("Tag") or oid
        x = (float(graphic.findtext("X") or 0) + float(graphic.findtext("Width") or 20) / 2) / 120
        y = -(float(graphic.findtext("Y") or 0) + float(graphic.findtext("Height") or 20) / 2) / 120
        if obj.findtext("ObjectClass") == "Streams":
            upstream = graphic.find("./InputConnectors/Connector")
            downstream = graphic.find("./OutputConnectors/Connector")
            src = gfx.get(upstream.get("AttachedFromObjID")) if upstream is not None and upstream.get("IsAttached") == "true" else None
            dst = gfx.get(downstream.get("AttachedToObjID")) if downstream is not None and downstream.get("IsAttached") == "true" else None
            streams.append({"tag": tag, "src": src.findtext("Tag") if src is not None else None,
                            "dst": dst.findtext("Tag") if dst is not None else None,
                            "energy": graphic.findtext("IsEnergyStream") == "true", "x": x, "y": y})
        else:
            units.append({"tag": tag, "type": obj.findtext("Type").split(".")[-1], "x": x, "y": y})
    return units, streams


def stream_kind(stream):
    name = stream["tag"].casefold()
    if "mother_liquor" in name: return "mother"
    if "nacl" in name or "crystal" in name: return "crystal"
    if stream["energy"] or "vapeur chauffante" in name or name in {"e1", "e2", "e3", "e4"}: return "energy"
    if "vapor" in name or "vapeur" in name: return "vapor"
    if "brine" in name or "saum" in name: return "brine"
    if "cool" in name or "condens" in name or "eau" in name or "water" in name: return "water"
    return "other"


def cylinder(cx, cy, cz, radius, length, axis="z", color=STEEL, n=24, opacity=1.0):
    """Low-poly stainless cylinder with closed, triangulated ends."""
    t = np.linspace(0, 2*np.pi, n, endpoint=False)
    q = np.array([-length/2, length/2])
    T, Q = np.meshgrid(t, q)
    if axis == "x": X, Y, Z = cx+Q, cy+radius*np.cos(T), cz+radius*np.sin(T)
    elif axis == "y": X, Y, Z = cx+radius*np.cos(T), cy+Q, cz+radius*np.sin(T)
    else: X, Y, Z = cx+radius*np.cos(T), cy+radius*np.sin(T), cz+Q
    xs, ys, zs = X.flatten().tolist(), Y.flatten().tolist(), Z.flatten().tolist()
    i, j, k = [], [], []
    for a in range(n):
        b = (a+1) % n
        i += [a, a+n, a+n]; j += [b, b, b+n]; k += [a+n, b+n, b]
    for ring in (0, n):
        center = len(xs); xs.append(cx if axis != "x" else cx + (-length/2 if ring == 0 else length/2))
        ys.append(cy if axis != "y" else cy + (-length/2 if ring == 0 else length/2))
        zs.append(cz if axis != "z" else cz + (-length/2 if ring == 0 else length/2))
        for a in range(n):
            b = (a+1) % n
            i.append(center); j.append(ring+a); k.append(ring+b)
    return go.Mesh3d(x=xs, y=ys, z=zs, i=i, j=j, k=k, color=color, opacity=opacity,
                     flatshading=False, hoverinfo="skip", showscale=False, lighting=dict(ambient=.48, diffuse=.72, specular=.62, roughness=.36))


def pipe_trace(points, name, color, src, dst):
    xs, ys, zs = zip(*points)
    return go.Scatter3d(x=xs, y=ys, z=zs, mode="lines", line=dict(color=color, width=6),
                        name=name, showlegend=False, hovertemplate=f"<b>{name}</b><br>{src or 'Entrée externe'} → {dst or 'Sortie externe'}<extra></extra>")


def build_figure(source: Path = DEFAULT_SOURCE):
    units, streams = read_flowsheet(source)
    by_tag = {u["tag"]: u for u in units}
    fig = go.Figure()
    # Keep stream flow endpoints exactly assigned to equipment by DWSIM. The stream
    # object's own 2D position supplies external inlets/outlets; route bends are schematic.
    for s in streams:
        p1 = (s["x"], s["y"], 1.15) if not s["src"] else (by_tag[s["src"]]["x"], by_tag[s["src"]]["y"], 1.15)
        p2 = (s["x"], s["y"], 1.15) if not s["dst"] else (by_tag[s["dst"]]["x"], by_tag[s["dst"]]["y"], 1.15)
        mid = (p1[0] + p2[0]) / 2
        fig.add_trace(pipe_trace([p1, (mid,p1[1],1.15), (mid,p2[1],1.15), p2], s["tag"], PALETTE[stream_kind(s)], s["src"], s["dst"]))
        # Flange collars at each equipment interface make the routed pipework read as industrial.
        for px, py, _ in (p1, p2):
            if s["src"] or s["dst"]:
                fig.add_trace(cylinder(px, py, 1.15, .075, .10, "x", STEEL_DARK, 12))

    selectable = []
    for u in units:
        x, y, z, typ, tag = u["x"], u["y"], 1.3, u["type"], u["tag"]
        # Process equipment only: equipment category comes directly from DWSIM type.
        if typ == "Valve":
            parts = [cylinder(x,y,z,.24,.46,"x",STEEL_DARK), cylinder(x,y,z,.19,.60,"z",STEEL),
                     cylinder(x,y,z+.43,.10,.34,"z",STEEL_DARK)]
        elif typ in ("HeatExchanger", "Cooler", "Heater"):
            # Shell-and-tube exchanger: pressure shell, channel heads, flanges, saddles and tube bank.
            parts = [cylinder(x,y,z,.43,1.38,"x",STEEL), cylinder(x-0.77,y,z,.48,.18,"x",STEEL_DARK),
                     cylinder(x+0.77,y,z,.48,.18,"x",STEEL_DARK)]
            for dx in (-.60,-.40,-.20,0,.20,.40,.60):
                parts.append(cylinder(x+dx,y,z,.445,.055,"x",STEEL_DARK,20))
            for dx in (-.43,.43):
                parts += [cylinder(x+dx,y,z-.56,.075,.75,"z",STEEL_DARK),
                          cylinder(x+dx,y,z-.85,.30,.08,"x",STEEL_DARK)]
            for yy in (-.17,.17):
                parts.append(cylinder(x,y+yy,z,.035,1.05,"x", "#DDE5EA", 12))
        elif typ in ("Vessel", "UnitOp_Crystallizer"):
            h, rad = (2.25,.46) if typ == "Vessel" else (2.8,.62)
            parts = [cylinder(x,y,z,rad,h,"z",STEEL), cylinder(x,y,z+h/2,rad+.015,.12,"z",STEEL_DARK),
                     cylinder(x,y,z-h/2,rad+.015,.12,"z",STEEL_DARK)]
            for dx,dy in ((-rad*.7,-rad*.7),(rad*.7,-rad*.7),(-rad*.7,rad*.7),(rad*.7,rad*.7)):
                parts += [cylinder(x+dx,y+dy,z-h/2-.40,.065,.85,"z",STEEL_DARK)]
            # Small nozzles, top manway and access rim, all attached to an existing vessel.
            parts += [cylinder(x,y,z+h/2+.13,.17,.22,"z",STEEL_DARK), cylinder(x,y,z+h/2+.28,.07,.10,"z",STEEL)]
            for a in np.linspace(0,2*np.pi,24,endpoint=False):
                fig.add_trace(go.Scatter3d(x=[x+(rad+.20)*np.cos(a)],y=[y+(rad+.20)*np.sin(a)],z=[z+h*.28],mode="markers",marker=dict(size=3,color=STEEL_DARK),hoverinfo="skip",showlegend=False))
            if typ == "UnitOp_Crystallizer":
                # Conical discharge hopper below CRY-1, part of the crystallizer vessel.
                fig.add_trace(go.Cone(x=[x],y=[y],z=[z-h/2-.34],u=[0],v=[0],w=[-.5],sizemode="absolute",sizeref=.7,anchor="tip",colorscale=[[0,STEEL_DARK],[1,STEEL]],showscale=False,hoverinfo="skip"))
        else:  # Mixer and conversion reactor: sealed vertical vessel with motor head.
            parts = [cylinder(x,y,z,.50,2.0,"z",STEEL), cylinder(x,y,z+1.05,.53,.18,"z",STEEL_DARK),
                     cylinder(x,y,z+1.28,.19,.35,"z",STEEL_DARK)]
        for part in parts: fig.add_trace(part)
        selectable.append((x,y,z,tag,typ))

    # Supports/pipe racks are structural, not extra process equipment.
    xs = [u["x"] for u in units]
    rack_y = min(u["y"] for u in units) - 1.35
    for x in np.linspace(min(xs), max(xs), 17):
        fig.add_trace(cylinder(x,rack_y,.62,.045,1.24,"z",STEEL_DARK,10))
    fig.add_trace(go.Scatter3d(x=[min(xs),max(xs)],y=[rack_y,rack_y],z=[1.20,1.20],mode="lines",line=dict(color=STEEL_DARK,width=8),hoverinfo="skip",showlegend=False))
    for yoff in (rack_y-.28,rack_y+.28):
        fig.add_trace(go.Scatter3d(x=[min(xs),max(xs)],y=[yoff,yoff],z=[1.70,1.70],mode="lines",line=dict(color="#526777",width=4),hoverinfo="skip",showlegend=False))

    # Equipment selection is available in Streamlit through the points returned by plotly_chart(on_select=...).
    fig.add_trace(go.Scatter3d(x=[u[0] for u in selectable], y=[u[1] for u in selectable], z=[u[2] for u in selectable],
        mode="markers+text", text=[u[3] for u in selectable], textposition="top center", textfont=dict(size=10,color="#10203F"),
        marker=dict(size=8,color="rgba(255,255,255,0.06)",line=dict(color="#30465B",width=1)),
        customdata=[[u[3],u[4]] for u in selectable], hovertemplate="<b>%{customdata[0]}</b><br>%{customdata[1]}<br>Cliquez pour sélectionner<extra></extra>",
        name="Équipements sélectionnables",showlegend=False))
    for label,key in [("Saumure saline","brine"),("Vapeur","vapor"),("Condensat / eau douce","water"),("Vapeur chauffante / énergie","energy"),("Mother Liquor","mother"),("Cristaux NaCl","crystal")]:
        fig.add_trace(go.Scatter3d(x=[None],y=[None],z=[None],mode="lines",line=dict(color=PALETTE[key],width=6),name=label))
    fig.update_layout(template="plotly_white",height=760,margin=dict(l=0,r=0,t=45,b=5),
        title="Flowsheet DWSIM · implantation 3D interactive",legend=dict(orientation="h",y=-.08),
        scene=dict(aspectmode="manual",aspectratio=dict(x=3.2,y=1.25,z=1.2),
            xaxis=dict(title="Disposition X DWSIM",range=[min(xs)-2,max(xs)+2],showbackground=True,backgroundcolor="#E7EDF2",gridcolor="#C8D2DB"),
            yaxis=dict(title="Disposition Y DWSIM",range=[rack_y-1,max(u["y"] for u in units)+2],showbackground=True,backgroundcolor="#F1F4F7",gridcolor="#C8D2DB"),
            zaxis=dict(title="Hauteur schématique",range=[0,4.8],showbackground=True,backgroundcolor="#E7EDF2",gridcolor="#C8D2DB"),
            camera=dict(eye=dict(x=.85,y=1.05,z=1.9),up=dict(x=0,y=0,z=1))))
    fig.add_annotation(text="Encombrements, hauteurs, brides et piquages illustratifs : le DWXMZ fournit une implantation 2D, pas les plans mécaniques.",
        xref="paper",yref="paper",x=.01,y=.99,showarrow=False,font=dict(size=11,color="#754200"),bgcolor="#FFF2CC")
    return fig


def write_exports(source: Path = DEFAULT_SOURCE):
    units, streams = read_flowsheet(source)
    fig = build_figure(source)
    out = ROOT / "Resultats"
    out.mkdir(exist_ok=True)
    (out / "flowsheet_3d_inventory.json").write_text(json.dumps({"units":units,"streams":streams},ensure_ascii=False,indent=2),encoding="utf-8")
    fig.write_html(out / "flowsheet_3d_interactif.html",include_plotlyjs=True,full_html=True)
    fig.write_image(out / "flowsheet_3d_isometrique.png",width=3000,height=1800,scale=1)
    print(f"Équipements: {len(units)}; flux: {len(streams)}")
    print(out / "flowsheet_3d_interactif.html")
    print(out / "flowsheet_3d_isometrique.png")


if __name__ == "__main__":
    write_exports()

