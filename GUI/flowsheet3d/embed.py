from __future__ import annotations
import base64
import json
from pathlib import Path
from Resultats.flowsheet_3d import read_flowsheet

HERE = Path(__file__).resolve().parent


def embedded_scene(selected: str | None = None, reset_key: int = 0, thermal: dict[str, float] | None = None) -> str:
    """Build one self-contained Three.js document for Streamlit's component iframe."""
    units, streams = read_flowsheet()
    payload = {"units": units, "streams": streams, "selected": selected, "resetKey": reset_key,
               "thermal": thermal or {}}
    data = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    template = (HERE / "index.html").read_text(encoding="utf-8")
    css = (HERE / "scene.css").read_text(encoding="utf-8")
    js = (HERE / "scene.js").read_text(encoding="utf-8")
    core = (HERE.parent / "static" / "three" / "three.core.js").read_bytes()
    three = (HERE.parent / "static" / "three" / "three.module.js").read_text(encoding="utf-8")
    controls = (HERE.parent / "static" / "three" / "OrbitControls.js").read_bytes()
    core_url = "data:text/javascript;base64," + base64.b64encode(core).decode("ascii")
    three = three.replace("from './three.core.js'", "from '" + core_url + "'")
    three_url = "data:text/javascript;base64," + base64.b64encode(three.encode("utf-8")).decode("ascii")
    controls_url = "data:text/javascript;base64," + base64.b64encode(controls).decode("ascii")
    import_map = json.dumps({"imports": {"three": three_url, "three/addons/controls/OrbitControls.js": controls_url}})
    return ("<!doctype html><html lang=\"fr\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><style>" + css + "</style></head><body>" + template +
            "<script type=\"application/json\" id=\"flowsheetData\">" + data + "</script><script type=\"importmap\">" + import_map + "</script><script type=\"module\">" + js + "</script></body></html>")
