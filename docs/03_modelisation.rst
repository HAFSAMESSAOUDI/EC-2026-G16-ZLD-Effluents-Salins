
Modélisation mathématique et thermodynamique
============================================

1. Introduction
---------------

La modélisation mathématique et thermodynamique constitue une étape
essentielle dans l'étude du procédé Zero Liquid Discharge (ZLD).
Elle permet de décrire quantitativement les transformations subies
par l'effluent salin au cours des différentes opérations unitaires.

Dans cette étude, le système considéré associe une distillation
multi-effets (MED) et une cristallisation évaporative. La modélisation
repose sur l'établissement des bilans de matière et d'énergie,
ainsi que sur les relations thermodynamiques permettant de décrire
les changements de phase et la concentration progressive de la saumure.

L'objectif est de disposer d'un cadre mathématique permettant
d'interpréter les résultats de la simulation DWSIM et de développer
un modèle de calcul indépendant sous Python.

2. Hypothèses de modélisation
-----------------------------

Afin de simplifier l'étude et de rendre les calculs reproductibles,
les hypothèses suivantes sont considérées comme base de modélisation.
Elles devront être confrontées aux choix réellement effectués dans
les simulations du groupe.

- Le fonctionnement du système est considéré en régime permanent.
- Les phénomènes d'accumulation de matière et d'énergie sont négligés.
- Les pertes thermiques vers l'environnement sont négligées dans
  le modèle de base.
- Les débits massiques sont exprimés en kg/s.
- Les bilans de matière sont établis en distinguant l'eau et les sels
  dissous.
- Le distillat est considéré comme de l'eau pure dans le bilan
  simplifié. Cette hypothèse devra être adaptée si l'entraînement
  de sels est pris en compte.
- Les propriétés thermodynamiques sont évaluées à partir des conditions
  de température, de pression et de composition.
- La cristallisation est étudiée à partir de la relation entre
  la solubilité et la concentration de la solution.

Les hypothèses relatives à la nature du sel, à la composition de
l'alimentation et au modèle de propriétés thermodynamiques doivent
être précisées à partir des données du projet.

3. Variables et paramètres du modèle
------------------------------------

Les principales variables utilisées dans la modélisation sont
présentées dans le tableau suivant.

.. list-table::
   :header-rows: 1
   :widths: 25 40 20

   * - Symbole
     - Désignation
     - Unité
   * - F
     - Débit massique d'alimentation
     - kg/s
   * - D
     - Débit massique de distillat
     - kg/s
   * - B
     - Débit massique de saumure concentrée
     - kg/s
   * - C
     - Débit massique de sels cristallisés
     - kg/s
   * - x
     - Fraction massique de sel
     - kg/kg
   * - T
     - Température
     - °C ou K
   * - P
     - Pression
     - Pa ou kPa
   * - h
     - Enthalpie massique
     - kJ/kg
   * - Q_dot
     - Puissance thermique
     - kW
   * - m_dot
     - Débit massique
     - kg/s
   * - U
     - Coefficient global de transfert thermique
     - W/(m².K)
   * - A
     - Surface d'échange thermique
     - m²

Les indices utilisés sont :

- F : alimentation.
- D : distillat.
- B : saumure.
- C : cristaux.
- i : numéro de l'effet de la MED.
- in : entrée.
- out : sortie.

4. Bilans de matière
--------------------

4.1. Bilan massique global

Pour un système fonctionnant en régime permanent, le bilan
massique général s'écrit :

.. math::
   :label: bilan_matiere_global

   \sum \dot{m}_{\mathrm{entrée}}
   -
   \sum \dot{m}_{\mathrm{sortie}} = 0

Pour l'ensemble de la filière ZLD, en considérant une alimentation,
un distillat, une saumure résiduelle et des sels cristallisés :

.. math::
   :label: bilan_global_zld

   F = D + B + C

Cette relation exprime la conservation de la masse à l'échelle
du système complet.

4.2. Bilan de matière sur l'eau

En supposant que les cristaux sont constitués de sel et que le
distillat ne contient pas de sel :

.. math::
   :label: bilan_eau

   F(1-x_F) = D + B(1-x_B)

où x_F et x_B représentent respectivement les fractions massiques
de sel dans l'alimentation et dans la saumure finale.

4.3. Bilan de matière sur le sel

En négligeant les pertes de sel dans le distillat :

.. math::
   :label: bilan_sel

   Fx_F = Bx_B + C

Cette équation permet de déterminer la quantité de sel restant
dans la saumure et la quantité séparée sous forme de cristaux.

Si aucune cristallisation n'a lieu, le terme C est nul.

4.4. Taux de récupération de l'eau

Le taux de récupération de l'eau correspond au rapport entre
le débit de distillat récupéré et le débit d'eau initialement
introduit dans le système.

.. math::
   :label: taux_recuperation

   R_w = \frac{D}{F(1-x_F)} \times 100

Il est exprimé en pourcentage.

5. Modélisation de la distillation multi-effets (MED)
-----------------------------------------------------

5.1. Principe de fonctionnement

La distillation multi-effets repose sur l'utilisation successive
de plusieurs effets d'évaporation. La vapeur produite dans un effet
peut être utilisée comme source thermique pour l'effet suivant,
fonctionnant à une pression plus faible.

Cette organisation permet de valoriser la chaleur de vaporisation
et de réduire les besoins en énergie thermique externe.

Chaque effet est caractérisé par une température, une pression,
un débit de solution et un débit de vapeur produit.

5.2. Bilan de matière d'un effet

Pour un effet i, le bilan massique global s'écrit :

.. math::
   :label: bilan_effet

   F_i = B_i + V_i

avec :

- F_i : débit de solution entrant dans l'effet i.
- B_i : débit de saumure sortant de l'effet i.
- V_i : débit de vapeur d'eau produit dans l'effet i.

En considérant que le sel est non volatil :

.. math::
   :label: bilan_sel_effet

   F_i x_i = B_i x_{B_i}

La fraction massique de sel à la sortie de l'effet devient :

.. math::
   :label: concentration_effet

   x_{B_i} = \frac{F_i x_i}{B_i}

Cette relation traduit l'augmentation de la concentration saline
à mesure que l'eau est évaporée.

5.3. Bilan énergétique d'un effet

Le bilan énergétique général en régime permanent s'écrit :

.. math::
   :label: bilan_energie_effet

   \sum \dot{m}_{in} h_{in} + \dot{Q}
   =
   \sum \dot{m}_{out} h_{out} + \dot{W}

Dans le cas simplifié d'un effet sans travail mécanique et sans
pertes thermiques :

.. math::
   :label: energie_med

   F_i h_{F_i} + Q_i
   =
   B_i h_{B_i} + V_i h_{V_i}

où :

- h_Fi : enthalpie massique de la solution entrante.
- h_Bi : enthalpie massique de la saumure sortante.
- h_Vi : enthalpie massique de la vapeur produite.
- Q_i : chaleur reçue par l'effet.

Cette équation permet d'évaluer les besoins thermiques associés
à chaque étape d'évaporation.

5.4. Transfert thermique

La puissance thermique transférée à travers une surface d'échange
peut être exprimée par :

.. math::
   :label: transfert_thermique

   Q_i = U_i A_i \Delta T_{lm,i}

avec :

- U_i : coefficient global de transfert thermique.
- A_i : surface d'échange thermique.
- Delta T_lm,i : différence moyenne logarithmique de température.

La différence moyenne logarithmique est définie par :

.. math::
   :label: dtml

   \Delta T_{lm}
   =
   \frac{\Delta T_1-\Delta T_2}
   {\ln(\Delta T_1/\Delta T_2)}

Cette relation est applicable lorsque les différences de température
aux deux extrémités sont positives et non nulles.

5.5. Équilibre liquide-vapeur

Lorsqu'une solution est chauffée sous une pression donnée, son
évaporation dépend de son équilibre thermodynamique entre les phases
liquide et vapeur.

Pour de l'eau pure, la température de saturation est fonction
de la pression :

.. math::
   :label: saturation_eau

   T = T_{sat}(P)

Pour une saumure, la présence de sels dissous modifie les propriétés
d'équilibre et peut provoquer une élévation de la température
d'ébullition par rapport à l'eau pure.

Cette différence est appelée élévation du point d'ébullition
(Boiling Point Elevation, BPE) :

.. math::
   :label: bpe

   BPE = T_{eb,solution} - T_{sat,eau}(P)

Sa valeur dépend notamment de la concentration saline et de la
pression de fonctionnement.

6. Modélisation de la cristallisation évaporative
-------------------------------------------------

6.1. Principe de la cristallisation

La cristallisation évaporative consiste à concentrer une solution
saline par évaporation d'une partie de son eau jusqu'à atteindre
des conditions permettant la formation d'une phase solide.

La quantité de sel pouvant rester dissoute dépend de la solubilité,
qui varie notamment avec la température et la nature du sel.

6.2. Solubilité

La solubilité du sel est représentée par une fonction de la température :

.. math::
   :label: solubilite

   C_{sat} = f(T)

où C_sat représente la concentration à saturation.

La corrélation utilisée pour décrire cette fonction doit être
choisie en fonction du sel effectivement présent dans l'effluent
et de son domaine de validité.

6.3. Sursaturation

La sursaturation caractérise l'état d'une solution dont la
concentration dépasse la concentration d'équilibre à saturation.

Elle peut être exprimée par le rapport :

.. math::
   :label: rapport_sursaturation

   S = \frac{C}{C_{sat}}

avec :

- S : rapport de sursaturation.
- C : concentration réelle du soluté.
- C_sat : concentration à saturation aux mêmes conditions.

Lorsque S est supérieur à 1, la solution est sursaturée.

La sursaturation constitue une condition favorable à la nucléation
et à la croissance des cristaux. Elle ne suffit cependant pas,
à elle seule, à déterminer la cinétique de cristallisation.

6.4. Bilan massique du cristalliseur

En régime permanent, le bilan massique global du cristalliseur
s'écrit :

.. math::
   :label: bilan_cristalliseur

   B_{in} = B_{out} + V + C

où :

- B_in : débit de saumure alimentant le cristalliseur.
- B_out : débit de solution liquide résiduelle.
- V : débit de vapeur d'eau évaporée.
- C : débit de cristaux produits.

En supposant que le distillat et la vapeur ne contiennent pas
de sel, le bilan du sel s'écrit :

.. math::
   :label: sel_cristalliseur

   B_{in}x_{in} = B_{out}x_{out} + C

Si la solution liquide sortante est à saturation :

.. math::
   :label: concentration_saturation

   x_{out} = x_{sat}(T,P)

Cette dernière relation ne peut être appliquée que si l'état
de saturation est effectivement atteint dans le modèle.

6.5. Bilan énergétique du cristalliseur

Le bilan énergétique général du cristalliseur s'écrit :

.. math::
   :label: energie_cristalliseur

   \sum \dot{m}_{in}h_{in} + Q
   =
   \sum \dot{m}_{out}h_{out}

En détaillant les principaux courants :

.. math::
   :label: energie_cristalliseur_detail

   B_{in}h_{in} + Q
   =
   B_{out}h_{out} + Vh_V + Ch_C

où h_C représente l'enthalpie massique des cristaux.

Cette formulation doit être adaptée si les enthalpies de
cristallisation ou les effets thermiques associés aux changements
de phase sont pris en compte séparément.

7. Propriétés thermodynamiques
------------------------------

La détermination des propriétés thermodynamiques est indispensable
pour effectuer les bilans énergétiques et caractériser les
changements de phase.

Les principales propriétés utilisées sont :

- La température T.
- La pression P.
- L'enthalpie massique h.
- L'entropie massique s.
- La masse volumique rho.
- La capacité thermique massique Cp.

L'enthalpie massique est une fonction de l'état thermodynamique :

.. math::
   :label: enthalpie

   h = f(T,P,x)

De même, l'entropie massique peut être exprimée sous la forme :

.. math::
   :label: entropie

   s = f(T,P,x)

Pour l'eau pure, ces propriétés peuvent être déterminées à partir
de relations thermodynamiques ou de bases de données de propriétés
physiques.

Pour les solutions salines, il est nécessaire d'utiliser un modèle
adapté aux mélanges électrolytiques lorsque les effets de la
dissociation ionique et de la non-idéalité sont significatifs.

Le choix du modèle thermodynamique et du domaine de validité doit
être documenté dans les chapitres consacrés à la simulation DWSIM
et au modèle Python.

8. Indicateurs de performance
-----------------------------

8.1. Consommation thermique spécifique

La consommation thermique spécifique (STEC) représente l'énergie
thermique consommée rapportée à la masse de distillat récupérée.

.. math::
   :label: stec

   STEC = \frac{Q_{th}}{D}

avec :

- Q_th : énergie thermique consommée sur la période considérée.
- D : masse de distillat récupérée sur la même période.

Si le calcul est effectué en régime permanent avec une puissance
thermique et un débit massique :

.. math::

   STEC = \frac{\dot{Q}_{th}}{\dot{m}_D}

L'unité obtenue est le kJ/kg lorsque la puissance est exprimée
en kW et le débit en kg/s.

8.2. Consommation électrique spécifique

La consommation électrique spécifique est définie par :

.. math::
   :label: sec

   SEC = \frac{P_{el}}{\dot{m}_D}

où P_el représente la puissance électrique consommée.

L'unité peut être exprimée en kWh/m3 après conversion du débit
de distillat en volume et harmonisation des unités de temps.

8.3. Rendement de récupération des sels

Le rendement de récupération du sel peut être exprimé par :

.. math::
   :label: rendement_sel

   R_s = \frac{C}{Fx_F}\times 100

Il représente la fraction du sel initialement introduit qui
est récupérée sous forme de cristaux.

8.4. Évaluation therm
