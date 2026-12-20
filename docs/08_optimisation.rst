Analyse critique et optimisation
================================

1. Introduction
---------------

L'optimisation d'un procédé Zero Liquid Discharge (ZLD) constitue une étape importante dans l'amélioration de ses performances techniques et énergétiques. Elle consiste à identifier les conditions opératoires permettant d'améliorer la récupération de l'eau et des sels tout en limitant les besoins énergétiques et en respectant les contraintes physiques du procédé.

Dans cette étude, l'analyse porte sur le couplage entre la distillation multi-effets (MED) et la cristallisation évaporative. L'objectif est d'identifier les paramètres ayant une influence significative sur les performances globales du système et d'étudier les possibilités d'amélioration à partir des modèles développés sous DWSIM et Python.

L'optimisation doit être réalisée à partir d'un scénario nominal de référence, puis par comparaison avec différents scénarios opératoires.

2. Identification des variables de décision
--------------------------------------------

Les variables de décision correspondent aux paramètres opératoires susceptibles d'être modifiés afin d'améliorer les performances du procédé.

Les principales variables pouvant être étudiées sont :

- La température de la vapeur de chauffe.
- La pression de fonctionnement des effets MED.
- La température de fonctionnement de chaque effet.
- Le nombre d'effets de distillation, si la configuration est modifiable.
- Le débit d'alimentation du procédé.
- La température d'alimentation.
- La concentration initiale en sels.
- Les conditions opératoires de l'étape de cristallisation.

Le choix définitif des variables dépend des paramètres effectivement représentés dans les modèles DWSIM et Python.

3. Critères d'optimisation
--------------------------

L'évaluation des performances repose sur plusieurs critères complémentaires.

3.1. Minimisation de la consommation énergétique

La réduction de la consommation thermique constitue un objectif majeur de l'optimisation.

La consommation thermique spécifique est définie par :

.. math::

   STEC = \frac{\dot{Q}_{th}}{\dot{m}_{distillat}}

avec :

- STEC : consommation thermique spécifique (kJ/kg).
- Q_th : puissance thermique fournie (kW).
- m_distillat : débit massique de distillat (kg/s).

L'objectif consiste à rechercher les conditions opératoires permettant de minimiser cette consommation tout en maintenant les performances de séparation.

3.2. Maximisation de la récupération de l'eau

Le taux de récupération de l'eau représente la proportion d'eau initialement présente dans l'alimentation qui est récupérée sous forme de distillat.

.. math::

   R_w = \frac{\dot{m}_{distillat}}
   {\dot{m}_{eau,alimentation}}\times100

L'optimisation vise à augmenter ce taux sans compromettre la qualité du distillat ni dépasser les limites de fonctionnement des équipements.

3.3. Récupération des sels

La récupération des sels sous forme solide constitue également un critère important du procédé ZLD.

Elle peut être caractérisée par :

.. math::

   R_s = \frac{\dot{m}_{cristaux}}
   {\dot{m}_{sel,alimentation}}\times100

Cet indicateur est applicable lorsque la formation et le débit des cristaux sont effectivement calculés.

4. Contraintes du procédé
-------------------------

Toute optimisation doit respecter les contraintes physiques et thermodynamiques du système.

Les principales contraintes à considérer sont :

- La conservation de la matière.
- La conservation de l'énergie.
- Les limites de température et de pression des équipements.
- Les conditions d'équilibre thermodynamique.
- La solubilité des sels dans la saumure.
- Les conditions de saturation et de sursaturation.
- La qualité requise du distillat.
- La convergence numérique des simulations.

La cristallisation doit notamment être étudiée en tenant compte de la solubilité du sel à la température considérée. Une concentration élevée ne garantit pas, à elle seule, une récupération solide correctement prédite.

5. Méthodologie d'optimisation
------------------------------

L'approche proposée repose sur une étude paramétrique progressive.

5.1. Définition du scénario nominal

Le scénario nominal constitue la référence pour toutes les comparaisons.

Il correspond aux conditions opératoires initialement définies dans les modèles DWSIM et Python.

Les paramètres d'entrée et les résultats associés doivent être enregistrés afin de garantir la reproductibilité des calculs.

5.2. Étude de sensibilité

L'étude de sensibilité consiste à faire varier un paramètre à la fois, en maintenant les autres conditions constantes.

Cette démarche permet d'identifier l'influence individuelle de chaque variable sur :

- La consommation thermique spécifique.
- Le débit de distillat.
- Le taux de récupération de l'eau.
- La concentration finale de la saumure.
- Le débit de cristaux, si disponible.

Les résultats peuvent être représentés graphiquement afin d'identifier les tendances et les paramètres les plus influents.

5.3. Comparaison des scénarios

Après l'étude de sensibilité, plusieurs configurations opératoires peuvent être comparées.

.. csv-table:: Tableau de comparaison des scénarios d'optimisation
   :header: "Scénario", "Paramètre modifié", "STEC (kJ/kg)", "Récupération eau (%)", "Observation"
   :widths: 15, 25, 20, 20, 20

   "Nominal", "Référence", "", "", ""
   "Scénario 1", "Température de chauffe", "", "", ""
   "Scénario 2", "Pression de fonctionnement", "", "", ""
   "Scénario 3", "Débit d'alimentation", "", "", ""

Les valeurs numériques seront renseignées uniquement après exécution des simulations correspondantes.

6. Approche d'optimisation numérique
------------------------------------

Lorsque le modèle Python permet de calculer les performances du procédé pour différentes conditions opératoires, une méthode d'optimisation numérique peut être envisagée.

Une première approche consiste à utiliser une recherche paramétrique sur un ensemble de valeurs admissibles.

Cette méthode permet de comparer les résultats obtenus pour différentes combinaisons de paramètres et de sélectionner les configurations respectant les contraintes définies.

Pour un objectif énergétique, la fonction à minimiser peut être formulée comme suit :

.. math::

   \min_{\mathbf{x}} STEC(\mathbf{x})

sous les contraintes :

.. math::

   R_w(\mathbf{x}) \geq R_{w,\min}

.. math::

   P_D(\mathbf{x}) \geq P_{D,\min}

et :

.. math::

   \mathbf{x}_{\min} \leq \mathbf{x} \leq \mathbf{x}_{\max}

où :

- x représente le vecteur des variables de décision.
- R_w,min représente le taux minimal de récupération d'eau exigé.
- P_D,min représente le critère minimal de qualité du distillat.

Les seuils doivent être définis à partir des exigences du procédé et des données disponibles, et non choisis arbitrairement.

Une approche multiobjectif peut également être envisagée pour étudier simultanément la réduction de la consommation énergétique et l'augmentation de la récupération de l'eau.

7. Analyse des compromis et des limites
---------------------------------------

L'amélioration d'un indicateur peut entraîner une dégradation d'un autre.

Par exemple, augmenter la récupération de l'eau peut conduire à une concentration plus importante de la saumure et à une augmentation des contraintes liées à la cristallisation.

De même, une réduction de la consommation thermique peut nécessiter une modification des températures et des pressions de fonctionnement, ce qui peut influencer les performances de transfert thermique.

L'optimisation doit donc rechercher un compromis entre :

- La consommation énergétique.
- Le taux de récupération de l'eau.
- La qualité du distillat.
- La récupération des sels.
- Les contraintes de fonctionnement des équipements.

Les limites des modèles doivent également être prises en compte. Les résultats obtenus restent dépendants des propriétés thermodynamiques, des hypothèses simplificatrices et de la précision des méthodes numériques.

Enfin, les résultats d'une optimisation numérique ne peuvent être considérés comme représentatifs d'une installation industrielle qu'après vérification des contraintes techniques et validation des modèles.

8. Conclusion
-------------

L'analyse critique et l'optimisation permettent d'identifier les paramètres opératoires susceptibles d'améliorer les performances du procédé ZLD étudié.

La démarche proposée repose sur la définition d'un scénario nominal, l'étude de sensibilité des variables de décision et la comparaison de plusieurs configurations opératoires.

La combinaison des modèles DWSIM et Python offre un cadre intéressant pour examiner les compromis entre récupération de l'eau, récupération des sels et consommation énergétique.

L'optimisation devra finalement être évaluée à partir de résultats numériques reproductibles, en tenant compte des contraintes thermodynamiques et des limites des modèles développés.