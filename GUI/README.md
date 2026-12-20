# Interface Streamlit ZLD

Depuis la racine du dépôt :

```powershell
python -m pip install -r requirements.txt
python -m streamlit run GUI/app.py
```

Dans la navigation latérale, ouvrir **Flowsheet 3D interactif**. La scène Three.js 0.187.0 est intégrée dans la même application Streamlit et embarquée avec ses modules locaux (aucun CDN requis au lancement). OrbitControls gère rotation, zoom et déplacement ; Raycaster sélectionne équipements et flux. Le bouton Vue globale recadre l’installation ; PNG 4K exporte la scène depuis le navigateur.

La source des noms, connexions et positions relatives est `DWSIM/Projet_ZLD_MED_Cristalliseur.dwxmz.dwxmz`. Les hauteurs, dimensions et piquages 3D sont estimés pour le rendu : ils ne sont pas fournis par le DWXMZ. Aucune pompe n’est ajoutée car le flowsheet n’en définit pas.
### Flowsheet 3D / Digital Twin

The full-width Three.js view keeps the DWSIM inventory and route coordinates. It provides animated flow particles (play/pause and speed), flow tracing, equipment selection, MED/crystallizer camera presets, fullscreen, reset camera, cutaway and exploded views. Cutaway internals and exploded offsets are visual aids; dimensions are not DWSIM measurements. Thermal View is enabled only when the current Python simulation has supplied equipment temperatures; it does not synthesize missing values. The Streamlit sidebar remains the equipment information panel, with connections and available simulation temperatures.
