# Résultats et comparaison DWSIM/Python

```rst
Résultats et comparaison DWSIM/Python
=====================================

1. Introduction
---------------

Ce chapitre présente les résultats obtenus à partir des deux
approches de modélisation développées dans le cadre du projet
Zero Liquid Discharge (ZLD) : la simulation du procédé sous
DWSIM et le modèle numérique développé sous Python.

L'objectif est d'évaluer le comportement du système de
distillation multi-effets (MED) couplé à une cristallisation
évaporative, puis de comparer les résultats des deux outils.

La comparaison porte principalement sur les bilans de matière,
les performances de récupération de l'eau, la concentration
de la saumure et les besoins énergétiques du procédé.

Les résultats doivent être obtenus avec des conditions
d'entrée et des hypothèses identiques afin de rendre
la comparaison pertinente.

2. Conditions de comparaison
-----------------------------

2.1. Définition des scénarios

Les deux modèles doivent être évalués à partir des mêmes
conditions opératoires.

Les paramètres à harmoniser comprennent notamment :

- Le débit massique d'alimentation.
- La composition saline de l'effluent.
- La température d'alimentation.
- La pression de fonctionnement.
- Le nombre d'effets MED.
- La température de la vapeur de chauffe.
- Les conditions de cristallisation.
- Les hypothèses relatives aux pertes thermiques.

Les scénarios étudiés doivent être identifiés et documentés
dans un tableau récapitulatif.

.. csv-table:: Conditions opératoires des scénarios
   :file: ../Resultats/scenarios.csv
   :header-rows: 1

2.2. Vérification de la cohérence des entrées

Avant toute comparaison, les données introduites dans
DWSIM et Python doivent être vérifiées.

Une attention particulière doit être portée aux unités,
aux compositions massiques, aux propriétés thermodynamiques
et aux conditions aux limites.

Les éventuelles différences entre les deux modèles doivent
être signalées afin de ne pas attribuer à une méthode
numérique un écart provenant simplement des données d'entrée.

3. Résultats de simulation
--------------------------

3.1. Résultats obtenus avec DWSIM

Cette section présente les résultats issus du fichier natif
de simulation DWSIM.

Les grandeurs à extraire comprennent, selon les courants
effectivement représentés dans le flowsheet :

- Les débits massiques.
- Les températures.
- Les pressions.
- Les compositions.
- Les enthalpies.
- Les puissances thermiques.

Les résultats doivent être accompagnés de leurs unités
et de l'identification du courant ou de l'équipement concerné.

3.2. Résultats obtenus avec Python

Cette section présente les résultats calculés par le modèle
numérique développé en Python.

Les valeurs doivent être extraites directement des sorties
du programme et associées aux équations correspondantes.

Il convient de préciser les éventuelles opérations calculées
séparément, notamment lorsque la cristallisation n'est pas
explicitement représentée dans DWSIM.

3.3. Tableau comparatif

Le fichier CSV constitue le support de centralisation
des résultats des deux approches.

Il doit contenir les valeurs calculées, les unités
et les écarts entre les modèles.

.. csv-table:: Comparaison des résultats DWSIM et Python
   :file: ../Resultats/comparaison.csv
   :header-rows: 1

Les colonnes du fichier doivent permettre d'identifier
la grandeur étudiée, sa valeur obtenue sous DWSIM,
sa valeur obtenue sous Python, son unité et l'écart calculé.

4. Indicateurs de performance
-----------------------------

L'évaluation du procédé repose sur des indicateurs permettant
de caractériser la récupération de l'eau, la séparation du sel
et la consommation énergétique.

4.1. Taux de récupération de l'eau

Le taux de récupération de l'eau est défini par le rapport
entre le débit d'eau douce récupéré et le débit d'eau
introduit dans le système.

.. math::

   R_w = \frac{\dot{m}_D}
   {\dot{m}_F(1-x_F)}\times100

avec :

- R_w : taux de récupération de l'eau (%).
- m_D : débit massique de distillat (kg/s).
- m_F : débit massique d'alimentation (kg/s).
- x_F : fraction massique de sel dans l'alimentation.

4.2. Récupération du sel

La récupération du sel sous forme solide peut être évaluée
par le rapport entre le débit de cristaux récupérés
et le débit de sel introduit.

.. math::

   R_s = \frac{\dot{m}_C}
   {\dot{m}_F x_F}\times100

avec :

- R_s : taux de récupération du sel (%).
- m_C : débit massique de cristaux (kg/s).

Cet indicateur doit être utilisé lorsque le débit de cristaux
est effectivement déterminé par le modèle.

4.3. Consommation thermique spécifique

La consommation thermique spécifique représente l'énergie
thermique nécessaire pour produire une unité de masse
de distillat.

.. math::

   STEC = \frac{\dot{Q}_{th}}{\dot{m}_D}

avec :

- STEC : consommation thermique spécifique (kJ/kg).
- Q_th : puissance thermique fournie (kW).
- m_D : débit massique de distillat (kg/s).

Cette expression donne une valeur en kJ/kg lorsque
les unités de puissance et de débit sont respectivement
kJ/s et kg/s.

La définition du terme Q_th doit être identique pour
les deux modèles, notamment concernant la prise en compte
des effets et de la récupération de chaleur.

4.4. Productivité

La productivité peut être exprimée par le débit massique
de distillat produit :

.. math::

   P_D = \dot{m}_D

Elle peut également être rapportée à la quantité
d'alimentation ou à une surface d'échange, lorsque
les données nécessaires sont disponibles.

4.5. Pureté du distillat

Lorsque la composition du distillat est calculée,
sa pureté peut être caractérisée par la fraction massique
d'eau :

.. math::

   P_D = 1-x_{sel,D}

avec x_sel,D la fraction massique de sel dans le distillat.

Cette définition suppose que le sel constitue le soluté
considéré. Si d'autres espèces sont présentes, la définition
de la pureté doit être adaptée.

4.6. Granulométrie des cristaux

Si le modèle de cristallisation comporte une description
de la distribution granulométrique, les résultats peuvent
être présentés à l'aide du diamètre moyen, du diamètre
médian ou d'une distribution de tailles.

Ces indicateurs ne doivent être présentés que si les
données ou les calculs correspondants sont disponibles.

5. Quantification des écarts
----------------------------

La comparaison des résultats nécessite de quantifier
les différences entre les deux approches.

5.1. Écart absolu

Pour une grandeur X, l'écart absolu est défini par :

.. math::

   \Delta X = |X_{DWSIM}-X_{Python}|

5.2. Écart relatif

Lorsque la valeur de référence est non nulle,
l'écart relatif par rapport à DWSIM peut être calculé par :

.. math::

   \varepsilon_X =
   \frac{|X_{DWSIM}-X_{Python}|}
   {|X_{DWSIM}|}\times100

Cet indicateur permet d'exprimer la différence
entre les deux résultats en pourcentage.

Lorsque la valeur de référence est nulle ou très faible,
l'écart absolu doit être privilégié afin d'éviter
une interprétation trompeuse.

6. Représentation graphique
---------------------------

Les résultats peuvent être présentés sous forme de graphiques
afin de faciliter leur interprétation.

Les représentations pertinentes comprennent :

- La comparaison des débits massiques calculés.
- L'évolution de la concentration saline.
- La comparaison des températures des différents effets.
- La comparaison des consommations thermiques.
- L'évolution du taux de récupération de l'eau.
- Les écarts relatifs entre les deux modèles.

Chaque graphique doit préciser les axes, les unités,
les conditions opératoires et les modèles comparés.

Les scripts Python utilisés pour générer les graphiques
doivent être conservés dans le répertoire Resultats/
ou dans le dossier de code correspondant.

7. Discussion des résultats
----------------------------

7.1. Analyse des bilans de matière

L'analyse des bilans permet de vérifier la cohérence
des débits d'alimentation et des différents courants
de sortie.

Les écarts observés doivent être discutés en tenant compte
des limites numériques et des éventuels courants
non représentés dans l'un des modèles.

7.2. Analyse énergétique

La comparaison des besoins énergétiques permet d'étudier
les différences entre les deux approches de calcul.

Les écarts peuvent notamment être associés :

- Aux propriétés thermodynamiques utilisées.
- Aux hypothèses de pertes thermiques.
- À
