# Développement et simulation avec Python

```rst
Développement et simulation avec Python
=======================================

1. Introduction
---------------

Le développement d'un modèle numérique sous Python constitue
une approche complémentaire à la simulation réalisée avec DWSIM.

L'objectif est de mettre en place un outil de calcul indépendant
permettant de représenter les principales transformations
physiques et thermodynamiques du procédé Zero Liquid Discharge
(ZLD).

Le modèle Python vise notamment à :

- Calculer les bilans de matière et d'énergie.
- Déterminer les débits des différents courants.
- Évaluer la concentration progressive de la saumure.
- Estimer la quantité d'eau récupérée.
- Étudier la séparation des sels par cristallisation.
- Calculer les indicateurs de performance du procédé.
- Comparer les résultats avec ceux obtenus sous DWSIM.

Le développement repose sur les équations présentées dans
le chapitre consacré à la modélisation mathématique et
thermodynamique.

2. Environnement de développement
---------------------------------

Le modèle est développé en langage Python dans un environnement
de travail organisé au sein du répertoire Python/ du projet.

L'environnement virtuel permet d'isoler les bibliothèques
utilisées et de faciliter la reproduction des calculs.

2.1. Configuration de l'environnement

Les informations à documenter sont les suivantes :

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Paramètre
     - Description
   * - Langage
     - Python
   * - Environnement de développement
     - Visual Studio Code
   * - Environnement virtuel
     - .venv
   * - Système d'exploitation
     - Windows
   * - Répertoire du code
     - Python/
   * - Version de Python
     - À préciser à partir de l'environnement utilisé

2.2. Bibliothèques et dépendances

Les bibliothèques doivent être recensées à partir des imports
effectivement présents dans les fichiers Python.

Le tableau suivant constitue une structure de documentation
à compléter après vérification du code.

.. list-table::
   :header-rows: 1
   :widths: 25 35 40

   * - Bibliothèque
     - Fonction principale
     - Utilisation dans le projet
   * - NumPy
     - Calcul numérique
     - Opérations mathématiques et manipulation de tableaux
   * - SciPy
     - Méthodes numériques
     - Résolution numérique, si utilisée
   * - Pandas
     - Manipulation de données
     - Organisation et traitement des résultats, si utilisée
   * - Matplotlib
     - Visualisation
     - Représentation graphique, si utilisée
   * - Autres
     - Selon le code
     - À préciser

La présence d'une bibliothèque dans ce tableau ne signifie
pas nécessairement qu'elle est utilisée dans le programme.
La liste définitive doit être établie à partir des fichiers
du projet et de leurs dépendances.

3. Architecture du programme
----------------------------

Le code Python est organisé dans le répertoire Python/
du projet.

L'architecture doit être décrite en fonction des fichiers
réellement présents et de leurs responsabilités respectives.

Les différentes fonctions du programme peuvent être regroupées
selon les responsabilités suivantes :

3.1. Gestion des données d'entrée

Cette partie concerne la définition et la récupération
des paramètres nécessaires à la simulation.

Les données peuvent notamment comprendre :

- Le débit massique de l'alimentation.
- La composition saline.
- La température d'entrée.
- La pression d'entrée.
- Les conditions opératoires des effets.
- Les paramètres de cristallisation.

Chaque donnée doit être associée à une unité et à une origine :
littérature, simulation DWSIM ou hypothèse de calcul.

3.2. Module de calcul thermodynamique

Cette partie regroupe les relations permettant de déterminer
les propriétés thermodynamiques nécessaires à la simulation.

Les calculs peuvent notamment porter sur :

- L'enthalpie massique.
- L'énergie thermique.
- Les températures et pressions.
- Les propriétés de l'eau et de la saumure.
- Les changements de phase.

Les corrélations et les méthodes de calcul doivent être
identifiées à partir des fonctions réellement programmées.

3.3. Module de bilans de matière et d'énergie

Cette partie permet de représenter les transformations
subies par l'effluent au cours du procédé.

Les calculs portent notamment sur :

- La conservation de la masse.
- La répartition de l'eau entre les différents courants.
- La concentration de la saumure.
- La quantité de sel récupérée.
- Les besoins énergétiques des opérations.

3.4. Module de cristallisation

La cristallisation constitue une étape importante du procédé.

Les calculs associés peuvent faire intervenir la solubilité,
la concentration à saturation et la quantité de sels
susceptible d'être séparée sous forme solide.

Les équations utilisées doivent être présentées en cohérence
avec le modèle de cristallisation effectivement implémenté.

3.5. Module de résultats et de visualisation

Cette partie concerne l'exploitation des résultats numériques.

Elle peut comprendre :

- L'affichage des débits calculés.
- La présentation des températures et pressions.
- Le calcul des indicateurs de performance.
- La génération de tableaux.
- La représentation graphique des résultats.

La structure définitive de cette section doit correspondre
aux fonctions et fichiers réellement disponibles.

4. Modélisation mathématique dans Python
----------------------------------------

Le modèle numérique repose sur les équations de conservation
et les relations thermodynamiques décrites dans le chapitre
précédent.

4.1. Bilan massique global

La conservation de la masse à l'échelle du procédé s'écrit :

.. math::

   F = D + B + C

avec :

- F : débit massique de l'alimentation (kg/s).
- D : débit massique de distillat (kg/s).
- B : débit massique de saumure résiduelle (kg/s).
- C : débit massique de sels cristallisés (kg/s).

4.2. Bilan sur le sel

En supposant que le sel n'est pas entraîné dans le distillat :

.. math::

   Fx_F = Bx_B + C

Cette relation permet de suivre la répartition du sel
entre la solution résiduelle et les cristaux récupérés.

4.3. Bilan énergétique

Le bilan énergétique général s'écrit :

.. math::

   \sum \dot{m}_{in}h_{in}+\dot{Q}
   =
   \sum \dot{m}_{out}h_{out}+\dot{W}

Il permet de déterminer les besoins thermiques du système
en fonction des débits et des propriétés des courants.

4.4. Calcul des performances

Le taux de récupération de l'eau peut être déterminé par :

.. math::

   R_w =
   \frac{D}{F(1-x_F)}\times100

La consommation thermique spécifique peut être exprimée par :

.. math::

   STEC = \frac{\dot{Q}_{th}}{\dot{m}_D}

Ces relations constituent des équations de référence.
Leur utilisation effective doit être vérifiée dans le code.

5. Méthodes numériques et résolution
------------------------------------

La résolution du modèle dépend de la nature des équations
et des fonctions mathématiques implémentées.

Les méthodes numériques effectivement utilisées doivent
être identifiées à partir du programme.

Il convient notamment de préciser :

- La méthode de résolution des équations non linéaires,
  si de telles équations sont présentes.
- Les méthodes d'interpolation ou d'approximation,
  si elles sont utilisées.
- Les éventuelles méthodes itératives.
- Les critères d'arrêt des calculs.
- Les tolérances numériques.
- Les conditions initiales des algorithmes.

Lorsqu'un calcul est réalisé directement à partir d'une
relation analytique, il convient de le distinguer d'une
résolution numérique itérative.

Aucune méthode particulière ne doit être attribuée
au programme sans vérification de son implémentation.

6. Correspondance entre les équations et le code
------------------------------------------------

Pour assurer la traçabilité scientifique du modèle,
chaque équation doit être associée à la fonction
Python qui réalise effectivement le calcul.

Le tableau suivant permet de documenter cette correspondance.

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * - Équation
     - Fonction Python
     - Résultat calculé
   * - Bilan massique global
     - À identifier dans le code
     - Débits des courants
   * - Bilan sur le sel
     - À identifier dans le code
     - Répartition du sel
   * - Bilan énergétique
     - À identifier dans le code
     - Besoins thermiques
   * - Relation de solubilité
     - À identifier dans le code
     - Concentration à saturation
   * - Taux de récupération
     - À identifier dans le code
     - Récupération de l'eau
   * - Consommation thermique spécifique
     - À identifier dans le code
     - STEC

Cette correspondance permet de relier les fondements
mathématiques du modèle à leur implémentation informatique.

7. Contrôle et validation du modèle
------------------------------------

La vérification du modèle numérique constitue une étape
indispensable avant l'interprétation des résultats.

Elle repose sur plusieurs contrôles complémentaires.

7.1. Fermeture du bilan massique

La fermeture du bilan massique permet de vérifier
la conservation de la matière.

L'écart relatif peut être calculé par :

.. math::

   \varepsilon_m =
   \frac{|F-(D+B+C)|}{F}\times100

Une valeur faible indique une bonne fermeture numérique
du bilan global, sous réserve que tous les courants
soient inclus dans le périmètre étudié.

7.2. Fermeture du bilan énergétique

Le contrôle énergétique consiste à comparer les apports
et les sorties d'énergie.

L'écart énergétique peut être défini par :

.. math::

   \varepsilon_E =
   \frac{|E_{in}-E_{out}|}{|E_{in}|}\times100

Les termes énergétiques doivent être définis en tenant
compte des puissances thermiques, des enthalpies
et du travail éventuel.

7.3. Cohérence physique

Les résultats doivent également respecter les conditions
physiques du procédé.

Les contrôles peuvent notamment porter sur :

- La positivité des débits massiques.
- La conservation de la masse totale.
- La conservation de la quantité de sel.
- La cohérence des fractions massiques.
- La cohérence des températures et pressions.
- Le respect des conditions de saturation.
- La cohérence des phases liquide et vapeur.

Une solution numérique convergée n'est pas nécessairement
une solution physiquement valide. Ces contrôles sont donc
complémentaires.

7.4. Convergence numérique

Lorsque le programme utilise une méthode itérative,
la convergence doit être évaluée à partir du critère
d'arrêt effectivement défini dans le code.

Les informations à documenter sont :

- Le nombre maximal d'itérations.
- La tolérance numérique.
- Le critère de convergence.
- La valeur du résidu final.
- Le comportement du calcul en cas de non-convergence.

Si les calculs sont uniquement explicites et ne comportent
pas de procédure itérative, cette partie doit être adaptée :
il ne faut pas présenter une convergence numérique
qui n'est pas effectivement recherchée par le programme.

8. Installation et exécution
----------------------------

Le projet est développé dans un environnement Python
isolé afin de faciliter la gestion des dépendances.

L'environnement virtuel .venv a été créé à la racine
du dépôt du projet.

La procédure de préparation de l'environnement doit
être documentée à partir des commandes réellement utilisées.

Création de l'environnement virtuel :

.. code-block:: powershell

   python -m venv .venv

Activation sous Windows PowerShell :

.. code-block:: powershell

   .\.venv\Scripts\Activate.ps1

Installation des dépendances :

La commande doit être adaptée au fichier de dépendances
réellement présent dans le dossier Python/.

Exemple si un fichier requirements.txt existe :

.. code-block:: powershell

   python -m pip install -r Python/requirements.txt

Exécution du modèle :

La commande exacte dépend du fichier Python principal
et du point d'entrée réellement défini dans le projet.

Exemple de syntaxe :

.. code-block:: powershell

   python Python/nom_du_script_principal.py

Les noms de fichiers et les commandes présentés comme
exemples doivent être remplacés par ceux du projet réel.

9. Intégration du code dans la documentation Sphinx
---------------------------------------------------

La documentation technique peut intégrer directement
des extraits du code Python grâce à la directive
literalinclude de Sphinx.

Cette directive permet d'afficher le contenu d'un fichier
source sans exécuter le programme.

Si le fichier principal se trouve dans Python/ et que
le chapitre actuel est docs/05_python.rst, le chemin
relatif peut être défini comme suit :

.. code-block:: rst

   .. literalinclude:: ../Python/nom_du_fichier.py
      :language: python
      :linenos:

Il est également possible d'intégrer une fonction
particulière à l'aide de la directive correspondante,
à condition que le code soit correctement structuré.

L'inclusion du code permet de faciliter la lecture,
la vérification et la traçabilité de l'implémentation.

La compilation Sphinx affiche le code source sans
importer ni exécuter les modules scientifiques du projet.

10. Comparaison avec DWSIM
--------------------------

Le modèle Python constitue une approche de calcul
complémentaire à la simulation réalisée sous DWSIM.

La comparaison doit être effectuée en utilisant
des conditions d'entrée et des hypothèses cohérentes.

Les principaux paramètres de comparaison sont :

- Le débit de distillat.
- Le débit de saumure concentrée.
- La concentration saline.
- Le débit de sels cristallisés.
- La puissance thermique.
- La consommation thermique spécifique.
- Le taux de récupération de l'eau.

Les écarts entre les deux approches peuvent provenir
des modèles thermodynamiques, des corrélations utilisées,
des hypothèses simplificatrices et des méthodes numériques.

La comparaison doit permettre d'identifier les différences
de comportement et d'évaluer la cohérence des deux approches.

11. Limites du modèle Python
----------------------------

Le modèle numérique dépend de la qualité des données
d'entrée, des équations implémentées et des hypothèses
retenues.

Les principales limites à examiner sont :

- La disponibilité des propriétés thermodynamiques.
- La précision des corrélations utilisées.
- La représentation des solutions salines non idéales.
- La prise en compte de l'élévation du point d'ébullition.
- La modélisation de la cristallisation.
- Les simplifications des bilans énergétiques.
- Les limites des données bibliographiques et opératoires.

La validation du modèle doit tenir compte de ces limites
avant toute généralisation des résultats.

12. Conclusion
--------------

Le développement sous Python permet de disposer d'un
modèle de calcul indépendant pour l'étude du procédé ZLD.

L'implémentation des bilans de matière, des bilans
énergétiques et des relations thermodynamiques permet
d'étudier la récupération de l'eau, la concentration
de la saumure et la séparation des sels.

La vérification des bilans, le contrôle de la cohérence
physique et la comparaison avec DWSIM constituent
des étapes essentielles pour évaluer la fiabilité
du modèle numérique.

Les résultats détaillés et leur interprétation seront
présentés dans le chapitre consacré aux résultats
et à la discussion.
```

