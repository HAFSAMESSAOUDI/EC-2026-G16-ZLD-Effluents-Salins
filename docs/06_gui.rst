1. Présentation générale
------------------------

L'application développée dans le cadre du projet ZLD propose
une interface graphique permettant de visualiser et d'exploiter
le modèle de traitement des effluents salins.

Elle est organisée sous forme d'un tableau de bord comprenant
un menu de navigation latéral, des indicateurs synthétiques
et une représentation graphique du procédé.

L'interface est consacrée à l'étude d'un système combinant
une distillation multi-effets (MED) et une cristallisation
évaporative pour la récupération de l'eau et la séparation
des sels.

2. Organisation de l'interface
------------------------------

L'interface principale est structurée en plusieurs zones.

2.1. Menu de navigation

Le menu latéral permet d'accéder aux différentes rubriques
de l'application :

- Présentation : description générale du projet et du procédé.
- Calcul : accès aux paramètres et aux calculs de simulation.
- Résultats : consultation des résultats numériques.
- DWSIM vs Python : comparaison des deux approches de simulation.
- Économie : étude des indicateurs économiques.
- Méthodologie : présentation des hypothèses et de la démarche
  de modélisation.

2.2. Indicateurs synthétiques

La partie supérieure du tableau de bord présente plusieurs
indicateurs relatifs au procédé étudié.

Sur la capture de l'interface, les valeurs affichées sont :

- Nombre d'effets MED : 5.
- Température de la vapeur de chauffe : 75 °C.
- Concentration saline de la saumure en sortie du MED : 260 g/kg.
- Rejet liquide affiché : 0.

Ces indicateurs donnent une vue synthétique des conditions
et des objectifs de fonctionnement du système.

Leur interprétation doit être associée aux hypothèses
et aux résultats détaillés du modèle.

2.3. Schéma du procédé

La zone centrale présente une représentation graphique
du procédé de traitement.

Le schéma comporte cinq effets de distillation multi-effets,
un condenseur MED et un cristalliseur.

La saumure circule successivement à travers les différents
effets, où elle subit une concentration progressive.
La vapeur produite contribue au fonctionnement thermique
du système selon le schéma de récupération de chaleur retenu.

À la sortie du MED, la saumure concentrée est dirigée
vers le cristalliseur. Cette dernière étape permet de
représenter la séparation du sel sous forme de cristaux
et la récupération complémentaire de l'eau.

Le schéma distingue visuellement les principaux courants :
la saumure, la vapeur, l'eau douce et les cristaux de NaCl.

2.4. Informations complémentaires

La partie inférieure de l'écran présente des informations
relatives aux composants, aux propriétés thermodynamiques
et aux hypothèses de modélisation.

Les composants visibles comprennent l'eau (H₂O) et
le chlorure de sodium (NaCl).

Les modèles et hypothèses affichés doivent être cohérents
avec ceux effectivement employés dans les calculs Python
et dans la simulation DWSIM.

3. Captures d'écran
-------------------

La figure suivante présente l'écran principal de l'application.

.. figure:: _static/interface/interface_zld.png
   :align: center
   :width: 95%
   :alt: Tableau de bord de l'application ZLD

   Figure 1 — Tableau de bord général présentant le procédé
   MED à cinq effets couplé à un cristalliseur.

Des captures complémentaires des rubriques Calcul,
Résultats, DWSIM vs Python et Économie seront ajoutées
afin de documenter les fonctionnalités de l'application.