"""Extrait les flux matière d'un fichier DWSIM (.dwxmz ou .xml) vers un CSV.
Usage : python scripts/extract_dwsim.py chemin/vers/fichier.dwxmz
"""
import sys, zipfile, io, csv
import xml.etree.ElementTree as ET


def load_root(path):
    if path.lower().endswith((".dwxmz", ".zip")):
        z = zipfile.ZipFile(path)
        name = [n for n in z.namelist() if n.endswith(".xml")][0]
        return ET.parse(io.BytesIO(z.read(name))).getroot()
    return ET.parse(path).getroot()


def main(path):
    root = load_root(path)
    tags = {g.findtext("Name"): g.findtext("Tag") for g in root.iter("GraphicObject")}
    rows = []
    for o in root.iter("SimulationObject"):
        if not o.findtext("Type", "").endswith("MaterialStream"):
            continue
        tag = (tags.get(o.findtext("Name")) or o.findtext("Name")).strip()
        for ph in o.find("Phases"):
            if ph.findtext("ID") == "0":
                for pr in ph.findall("Properties"):
                    if len(list(pr)):
                        rows.append([tag, float(pr.findtext("temperature")) - 273.15,
                                     float(pr.findtext("pressure")) / 1e3,
                                     float(pr.findtext("massflow"))])
    out = "dwsim_streams.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["flux", "T_C", "P_kPa", "m_kg_s"])
        w.writerows(rows)
    print(f"{len(rows)} flux écrits dans {out}")


if __name__ == "__main__":
    main(sys.argv[1])
