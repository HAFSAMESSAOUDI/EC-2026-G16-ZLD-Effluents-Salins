
Présentation et contexte industriel
===================================

1. Contexte général
-------------------

La raréfaction des ressources en eau douce et l'augmentation des besoins
en eau des activités humaines et industrielles constituent des enjeux
majeurs à l'échelle mondiale. Le dessalement de l'eau de mer et des eaux
saumâtres représente une solution permettant de répondre à une partie
de ces besoins.

Cependant, les procédés de dessalement génèrent des effluents résiduels
fortement concentrés en sels dissous, généralement désignés sous le terme
de saumures. Ces rejets présentent des contraintes environnementales
liées à leur forte salinité et à leur gestion après traitement.

Dans les installations de dessalement, la saumure constitue un flux
résiduel dont la concentration saline est supérieure à celle de l'eau
d'alimentation. Son rejet direct dans le milieu naturel peut perturber
les équilibres des écosystèmes aquatiques, notamment en raison des
modifications locales de salinité.

Face à cette problématique, le développement de technologies permettant
de réduire le volume des rejets liquides et de récupérer les ressources
contenues dans ces effluents présente un intérêt environnemental,
économique et technologique.


2. Présentation du procédé Zero Liquid Discharge
------------------------------------------------

Le Zero Liquid Discharge (ZLD), ou procédé à rejet liquide nul, désigne
une stratégie de traitement visant à éliminer les rejets liquides
résiduels d'un système industriel, en maximisant la récupération
de l'eau et en séparant les sels dissous sous forme solide.

Le principe repose généralement sur une concentration progressive
de l'effluent, suivie d'une opération de cristallisation permettant
d'obtenir une phase solide contenant les sels.

Dans cette étude, la filière considérée repose sur l'association
de deux opérations principales :

- La distillation multi-effets (MED), destinée à récupérer une partie
  importante de l'eau contenue dans la saumure tout en augmentant
  progressivement sa concentration saline.
- La cristallisation évaporative, destinée à traiter la saumure
  concentrée issue de la MED afin de récupérer les sels sous forme
  de cristaux et de poursuivre la récupération de l'eau.

La vapeur produite au cours des opérations d'évaporation peut être
condensée afin d'obtenir un distillat potentiellement réutilisable,
sous réserve de vérifier sa qualité physico-chimique.

Les sels séparés constituent une phase solide dont la composition
et la pureté dépendent notamment de la composition initiale de
l'effluent et des conditions opératoires de cristallisation.

L'objectif global de cette filière est de limiter les rejets liquides
résiduels tout en favorisant la récupération de l'eau et des matières
dissoutes.


3. Référence scientifique et état de l'art
------------------------------------------

Le présent projet s'appuie notamment sur les travaux de Chen et al.
(2021), intitulés :

"A zero liquid discharge system integrating multi-effect distillation
and evaporative crystallization for desalination brine treatment".

Publié dans la revue *Desalination*, cet article présente une
configuration ZLD associant une distillation multi-effets et un
cristalliseur évaporatif pour le traitement des saumures issues
du dessalement.

Les auteurs étudient une alimentation présentant une salinité de
70 g/kg et réalisent une analyse thermodynamique ainsi qu'une
évaluation technico-économique du système.

Les principaux indicateurs étudiés dans cet article sont :

- La consommation thermique spécifique (STEC).
- La surface spécifique de transfert thermique.
- Le rendement selon le deuxième principe de la thermodynamique.
- La consommation électrique.
- Le coût spécifique de traitement.

Les résultats rapportés dans cette référence bibliographique indiquent,
selon les conditions étudiées :

- Une consommation thermique spécifique comprise entre
  600 et 1100 kJ/kg.
- Une surface spécifique de transfert thermique comprise entre
  110 et 340 m²/(kg/s).
- Un rendement selon le deuxième principe compris entre 10 et 17 %.
- Un coût spécifique de traitement de 4,17 $/m³.

Ces valeurs constituent des références bibliographiques permettant
de situer les performances du procédé. Elles ne représentent pas
les résultats obtenus dans les simulations réalisées par le groupe.

La comparaison entre les performances bibliographiques et les résultats
du modèle développé devra tenir compte des conditions opératoires,
des hypothèses de calcul et des méthodes de définition des indicateurs.

Référence bibliographique
~~~~~~~~~~~~~~~~~~~~~~~~~

Chen et al. (2021), "A zero liquid discharge system integrating
multi-effect distillation and evaporative crystallization for
desalination brine treatment", *Desalination*.

Les informations bibliographiques complémentaires, notamment le volume,
les pages et le DOI, devront être ajoutées après vérification de
la publication originale.


4. Enjeux industriels et environnementaux
-----------------------------------------

La mise en œuvre d'un procédé ZLD présente plusieurs intérêts
environnementaux, économiques et technologiques.

4.1. Enjeux environnementaux
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Limiter les rejets d'effluents fortement salins.
- Réduire les impacts environnementaux associés à l'évacuation
  des saumures.
- Favoriser la réutilisation de l'eau récupérée.
- Contribuer à une gestion plus durable des ressources hydriques.

4.2. Enjeux économiques
~~~~~~~~~~~~~~~~~~~~~~~

- Réduire potentiellement les besoins en eau neuve grâce à la
  récupération du distillat.
- Étudier la possibilité de valoriser les sels cristallisés.
- Évaluer les coûts énergétiques et les coûts d'exploitation
  associés au traitement.
- Examiner l'intérêt économique de la récupération de chaleur.

4.3. Enjeux technologiques
~~~~~~~~~~~~~~~~~~~~~~~~~~

- Maîtriser les transferts thermiques dans les différents effets.
- Contrôler la concentration saline et les phénomènes de sursaturation.
- Étudier les conditions de fonctionnement du cristalliseur.
- Limiter les risques d'entartrage et d'encrassement.
- Assurer la cohérence des bilans de matière et d'énergie.


5. Objectifs scientifiques et techniques du projet
---------------------------------------------------

Le projet a pour objectif de concevoir, modéliser et étudier un procédé
Zero Liquid Discharge basé sur la distillation multi-effets et la
cristallisation évaporative des effluents salins, en vue de récupérer
l'eau et les sels contenus dans la saumure.

La démarche adoptée repose sur plusieurs étapes complémentaires :

- Étudier le principe de fonctionnement d'une filière ZLD associant
  distillation multi-effets et cristallisation évaporative.
- Décrire les différentes opérations unitaires et les courants
  de matière et d'énergie.
- Établir une modélisation mathématique et thermodynamique du procédé.
- Réaliser une simulation du système sous DWSIM.
- Développer un modèle de calcul indépendant avec Python.
- Concevoir une interface graphique permettant de renseigner
  les paramètres opératoires et de visualiser les résultats.
- Comparer les résultats issus des différentes approches.
- Étudier l'influence des paramètres opératoires sur les performances
  du système.

L'évaluation des performances repose notamment sur les indicateurs
suivants :

- Débit de distillat récupéré.
- Débit de saumure concentrée.
- Débit de sels cristallisés.
- Taux de récupération de l'eau.
- Consommation thermique spécifique.
- Consommation électrique spécifique.
- Rendement thermodynamique.
- Écarts entre les résultats des différents modèles.

Les valeurs numériques de ces indicateurs seront déterminées
et présentées dans les chapitres consacrés aux simulations
et aux résultats.


6. Périmètre de l'étude
-----------------------

Le périmètre du travail comprend la modélisation, la simulation
et l'analyse d'un procédé de traitement d'effluents salins par
distillation multi-effets et cristallisation évaporative.

L'étude porte principalement sur :

- La caractérisation de l'alimentation.
- La description des équipements et des courants du procédé.
- La modélisation thermodynamique.
- L'établissement des bilans massiques et énergétiques.
- La simulation numérique avec DWSIM.
- Le développement du modèle Python.
- La réalisation d'une interface graphique.
- L'analyse comparative des résultats.
- L'étude de l'influence des paramètres opératoires.

L'étude est menée dans un cadre de conception et de simulation
numérique. Les résultats obtenus dépendent des hypothèses adoptées,
des propriétés thermodynamiques utilisées et des limites des modèles
employés.

Les résultats numériques devront donc être interprétés en tenant
compte du domaine de validité des modèles et des simplifications
introduites dans les calculs.


7. Origine et classification des données
----------------------------------------

Pour assurer la traçabilité et la reproductibilité de l'étude,
les données utilisées sont classées selon leur origine.

7.1. Données bibliographiques
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Elles proviennent principalement de l'article de Chen et al. (2021).
Elles permettent de définir le cadre scientifique, les références
de comparaison et les conditions étudiées dans la littérature.

7.2. Données de simulation DWSIM
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Elles correspondent aux paramètres d'alimentation, aux compositions,
aux conditions opératoires et aux résultats issus du fichier de
simulation DWSIM du groupe.

7.3. Données du modèle Python
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Elles correspondent aux paramètres définis dans le code, aux
corrélations thermodynamiques, aux équations de calcul et aux
résultats générés par le modèle numérique.

7.4. Hypothèses pédagogiques
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Elles regroupent les simplifications et les valeurs adoptées
lorsque certaines données expérimentales ou industrielles ne sont
pas disponibles. Elles doivent être explicitement identifiées
et justifiées.

7.5. Synthèse des sources de données
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 25 35 40

   * - Catégorie
     - Origine
     - Utilisation dans le projet

   * - Données bibliographiques
     - Chen et al. (2021)
     - Références scientifiques et comparaison des performances.

   * - Données DWSIM
     - Fichier de simulation du groupe
     - Paramètres opératoires et résultats de simulation.

   * - Données Python
     - Modèle numérique développé par le groupe
     - Calculs indépendants et analyse des performances.

   * - Hypothèses pédagogiques
     - Hypothèses définies pour l'étude
     - Compléter les données indisponibles et simplifier les modèles.

La distinction entre ces différentes catégories permet de séparer
les données issues de la littérature, les paramètres propres aux
simulations du groupe et les hypothèses introduites pour la réalisation
des calculs.


8. Organisation de la documentation
-----------------------------------

La documentation est organisée de manière à présenter progressivement
les fondements scientifiques, la description du procédé, les méthodes
de modélisation et les résultats obtenus.

Les différentes parties abordent notamment :

- La présentation du contexte industriel et des objectifs du projet.
- La description du procédé et du diagramme de flux.
- La modélisation mathématique et thermodynamique.
- La simulation du procédé sous DWSIM.
- Le développement du modèle numérique sous Python.
- La présentation de l'interface graphique.
- L'analyse des résultats et leur comparaison.
- Les limites du modèle et les perspectives d'amélioration.


.. raw:: html

   <hr>

.. centered::

   **Projet Zero Liquid Discharge (ZLD)**

   Zeroual Khadija – Benrhazal Salma – [Nom du troisième membre]

   © 2026 – Tous droits réservés.
