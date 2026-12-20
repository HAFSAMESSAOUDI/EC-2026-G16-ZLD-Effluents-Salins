# Simulation du procédé avec DWSIM

```rst
Simulation du procédé avec DWSIM
================================

1. Introduction
---------------

La simulation numérique constitue une étape importante dans l'étude
du procédé Zero Liquid Discharge (ZLD). Elle permet de représenter
le comportement des différents équipements, de suivre les courants
de matière et d'énergie et d'évaluer les performances globales
du système.

Dans le cadre de ce projet, le logiciel DWSIM est utilisé pour
modéliser la filière de traitement des effluents salins reposant
sur la distillation multi-effets (MED) et la cristallisation
évaporative.

La simulation vise principalement à :

- Représenter le procédé sous forme d'un diagramme de flux
  (flowsheet).
- Définir les composants et les propriétés thermodynamiques.
- Spécifier les conditions opératoires des différents courants.
- Simuler les opérations de séparation et de transfert thermique.
- Déterminer les débits et les propriétés des courants de sortie.
- Évaluer les performances de récupération de l'eau.
- Fournir une base de comparaison pour le modèle développé sous Python.

2. Environnement de simulation
------------------------------

2.1. Présentation du logiciel

DWSIM est un simulateur de procédés chimiques permettant de
représenter des installations industrielles et de réaliser
des calculs de bilans de matière et d'énergie.

Il dispose d'une bibliothèque de composants, de modèles
thermodynamiques et d'opérations unitaires permettant de
construire un flowsheet et de simuler son fonctionnement.

Dans cette étude, DWSIM est utilisé pour représenter les
principales étapes de traitement de la saumure et analyser
les transformations thermodynamiques associées.

2.2. Informations générales

Les informations relatives à l'environnement de simulation
doivent être renseignées à partir du fichier réellement utilisé.

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Paramètre
     - Information
   * - Logiciel
     - DWSIM
   * - Version
     - À compléter selon la version installée
   * - Type de simulation
     - Régime permanent
   * - Système d'unités
     - À préciser selon le fichier
   * - Fichier de simulation
     - Dossier DWSIM/ du projet
   * - Nombre d'effets
     - À renseigner selon le flowsheet
   * - Modèle thermodynamique
     - À identifier dans la configuration DWSIM

3. Définition des composants
----------------------------

La première étape de la simulation consiste à sélectionner
les composants chimiques nécessaires à la représentation
de l'effluent et des différentes phases du procédé.

Pour une étude de traitement de saumure, la sélection des
composants doit tenir compte de la composition réelle de
l'alimentation.

Les composants effectivement présents dans le fichier
DWSIM doivent être recensés dans le tableau suivant.

.. list-table::
   :header-rows: 1
   :widths: 25 35 40

   * - Composant
     - Désignation
     - Rôle dans la simulation
   * - H2O
     - Eau
     - Solvant principal et constituant du distillat
   * - Sel dissous
     - À identifier
     - Constituant responsable de la salinité
   * - Autres espèces
     - Selon la composition
     - Constituants éventuels de l'effluent

Le choix des composants doit être cohérent avec la composition
de l'alimentation et les possibilités de représentation
thermodynamique du logiciel.

Il convient de distinguer les espèces réellement définies
dans DWSIM des composants théoriques utilisés uniquement
dans les équations du modèle Python.

4. Choix du modèle thermodynamique
----------------------------------

Le modèle thermodynamique détermine les propriétés physiques
et les équilibres utilisés par le simulateur pour calculer
le comportement des courants.

Le choix de ce modèle est particulièrement important pour
les systèmes contenant de l'eau et des sels dissous, car
les solutions électrolytiques peuvent présenter un comportement
non idéal.

Le modèle effectivement sélectionné dans le fichier DWSIM
doit être identifié et documenté.

Les éléments à préciser sont :

- Le nom du modèle thermodynamique.
- Son domaine d'application.
- Les propriétés calculées.
- Sa capacité à représenter les mélanges eau-sel.
- Ses éventuelles limites pour les fortes concentrations salines.

Une attention particulière doit être accordée à la représentation
de l'équilibre liquide-vapeur et à l'élévation du point
d'ébullition de la saumure.

Si le modèle sélectionné ne prend pas correctement en compte
les effets électrolytiques, les résultats concernant la
vaporisation et les propriétés de la saumure doivent être
interprétés avec prudence.

5. Description du flowsheet
---------------------------

5.1. Architecture générale

Le procédé est représenté par un diagramme de flux (flowsheet)
regroupant les courants de matière, les courants d'énergie
et les opérations unitaires.

La filière étudiée comprend deux grandes étapes :

- La distillation multi-effets (MED), destinée à concentrer
  progressivement la saumure et à récupérer une partie de l'eau.
- La cristallisation évaporative, destinée à poursuivre
  la concentration et à séparer les sels sous forme solide.

Le flowsheet doit permettre de visualiser les connexions
entre les équipements et de suivre l'évolution des courants
au cours du traitement.

5.2. Description des opérations unitaires

Les opérations unitaires réellement présentes dans le fichier
de simulation doivent être décrites individuellement.

Pour chaque équipement, il convient de préciser :

- Son rôle dans le procédé.
- Les courants d'entrée.
- Les courants de sortie.
- Les paramètres opératoires imposés.
- Les grandeurs calculées par DWSIM.

La description doit suivre l'ordre réel des équipements
dans le flowsheet.

5.3. Tableau des équipements

.. list-table::
   :header-rows: 1
   :widths: 25 35 40

   * - Équipement
     - Fonction
     - Paramètres à documenter
   * - Alimentation
     - Introduction de l'effluent salin
     - Débit, température, pression et composition
   * - Échangeur thermique
     - Chauffage ou récupération thermique
     - Températures, pression et puissance thermique
   * - Évaporateur MED
     - Évaporation partielle de l'eau
     - Pression, température et taux de vaporisation
   * - Condenseur
     - Condensation de la vapeur
     - Pression et température de sortie
   * - Cristalliseur
     - Séparation des sels sous forme solide
     - Conditions de cristallisation et bilan des phases

Ce tableau représente les fonctions possibles de la filière.
Il doit être adapté aux équipements réellement utilisés
dans le fichier DWSIM.

6. Définition des conditions opératoires
----------------------------------------

La simulation nécessite la spécification des conditions
d'entrée et des paramètres de fonctionnement des équipements.

Les conditions opératoires à documenter comprennent notamment :

- Le débit massique de l'alimentation.
- La température d'entrée.
- La pression d'entrée.
- La composition saline.
- Les températures de fonctionnement des effets.
- Les pressions de fonctionnement.
- Les conditions de chauffage.
- Les paramètres de condensation.
- Les conditions de sortie de la saumure concentrée.

Les valeurs numériques doivent être extraites directement
du fichier DWSIM.

6.1. Tableau des courants

.. list-table::
   :header-rows: 1
   :widths: 20 25 25 30

   * - Courant
     - Débit massique
     - Température
     - Pression
   * - Alimentation
     - À extraire
     - À extraire
     - À extraire
   * - Vapeur produite
     - À extraire
     - À extraire
     - À extraire
   * - Distillat
     - À extraire
     - À extraire
     - À extraire
   * - Saumure concentrée
     - À extraire
     - À extraire
     - À extraire

Les unités utilisées doivent être précisées dans le tableau
et rester cohérentes avec celles du fichier de simulation.

7. Procédure de simulation
--------------------------

La construction et l'exécution de la simulation suivent
une succession d'étapes.

7.1. Création du projet

Un nouveau projet est créé dans DWSIM afin de représenter
le procédé étudié.

Les composants chimiques nécessaires sont ensuite ajoutés
à la liste des substances disponibles.

7.2. Configuration thermodynamique

Le modèle thermodynamique est sélectionné à partir des
possibilités offertes par le logiciel.

Les unités de calcul sont également définies afin d'assurer
la cohérence des débits, des températures, des pressions
et des propriétés énergétiques.

7.3. Construction du flowsheet

Les opérations unitaires sont disposées dans l'espace
de travail puis reliées par les courants de matière
et d'énergie.

Chaque courant est associé à ses conditions d'entrée
et chaque équipement est configuré selon son rôle
dans le procédé.

7.4. Spécification des paramètres

Les conditions opératoires nécessaires à la résolution
sont renseignées dans les équipements et les courants.

Il est important de vérifier que le nombre de spécifications
est compatible avec les degrés de liberté du modèle.

7.5. Exécution et convergence

La simulation est exécutée après la vérification
des connexions et des paramètres.

La convergence est évaluée à partir :

- De l'absence d'erreurs de calcul bloquantes.
- De la résolution des courants de matière et d'énergie.
- De la cohérence des propriétés thermodynamiques calculées.
- De la fermeture des bilans de matière.
- De la fermeture des bilans énergétiques.

La convergence numérique ne garantit pas à elle seule
la validité physique du modèle. Les résultats doivent
également être confrontés aux hypothèses et aux données
physiques du procédé.

8. Traitement de la cristallisation
-----------------------------------

La cristallisation évaporative constitue une étape importante
du procédé ZLD puisqu'elle permet de séparer les sels dissous
sous forme solide.

Il est nécessaire de préciser si cette opération est
directement représentée dans le flowsheet DWSIM ou si
elle est traitée séparément dans le modèle Python.

Lorsque la cristallisation n'est pas entièrement représentée
par les opérations unitaires disponibles ou configurées
dans la simulation, son traitement peut être réalisé
à partir de bilans de matière et de relations de solubilité
développés dans un modèle externe.

Dans ce cas, il convient de distinguer clairement :

- Les résultats directement calculés par DWSIM.
- Les résultats obtenus par les calculs complémentaires.
- Les hypothèses utilisées pour déterminer la quantité
  de sels cristallisés.
- Les propriétés thermodynamiques éventuellement estimées
  en dehors du simulateur.

Cette distinction est indispensable pour assurer
la traçabilité des résultats et éviter de présenter
des calculs externes comme des résultats directs de DWSIM.

9. Analyse et vérification des résultats
----------------------------------------

Les résultats de la simulation doivent être analysés
à partir des propriétés des courants et des performances
des opérations unitaires.

Les grandeurs à examiner comprennent notamment :

- Les débits massiques des différents courants.
- Les températures et les pressions.
- Les fractions massiques des constituants.
- Les enthalpies des courants.
- Les puissances thermiques.
- Le débit de distillat récupéré.
- Le débit de saumure concentrée.
- Les quantités de sels séparées, si elles sont calculées.

9.1. Vérification du bilan global

La cohérence du bilan massique global est vérifiée par
la relation :

.. math::

   F = D + B + C

L'écart de fermeture doit être calculé à partir des
débits effectivement obtenus.

9.2. Vérification du bilan énergétique

Le bilan énergétique global permet de vérifier la cohérence
entre les apports et les sorties d'énergie du système.

Les puissances thermiques, les enthalpies et les éventuelles
pertes thermiques doivent être prises en compte selon
le périmètre retenu.

9.3. Comparaison avec le modèle Python

Les résultats issus de DWSIM constituent une base de
comparaison pour le modèle développé sous Python.

La comparaison doit porter sur des grandeurs définies
de manière identique :

- Débit de distillat.
- Débit de saumure.
- Concentration saline.
- Puissance thermique.
- Taux de récupération de l'eau.

Les différences observées peuvent provenir des modèles
thermodynamiques, des méthodes de calcul, des hypothèses
ou des simplifications adoptées.

10. Limites de la simulation
----------------------------

Les résultats obtenus avec DWSIM dépendent des composants
sélectionnés, du modèle thermodynamique, des