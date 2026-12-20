# Python : modèle ZLD (MED + cristalliseur)

Paquet `zld` : propriétés, MED, cristalliseur, indicateurs, économie, balayages, comparaison DWSIM.
Calcul seul, depuis la racine du dépôt :

    python -c "import sys; sys.path.insert(0,'Python'); from zld.params import Params; from zld.system import run; r=run(Params()); print(r['m_F'], r['STEC'], r['eco']['specific'])"

Extraction des flux DWSIM : `python Python/scripts/extract_dwsim.py DWSIM/<fichier>.dwxmz`
