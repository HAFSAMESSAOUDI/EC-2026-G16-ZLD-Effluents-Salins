Reproductibilité du travail
============================

Cette section décrit les conditions nécessaires pour reproduire les
travaux de conception, de modélisation et d'analyse du procédé
Zero Liquid Discharge (ZLD) étudié. Elle précise l'environnement
logiciel, l'organisation des fichiers, les données d'entrée, les
paramètres de simulation et l'ordre d'exécution des différentes étapes.

Environnement logiciel
----------------------

Les versions exactes des logiciels et bibliothèques utilisées doivent
être renseignées afin de garantir la reproductibilité des résultats.

.. list-table::
   :header-rows: 1
   :widths: 35 35 30

   * - Logiciel ou outil
     - Version utilisée
     - Fonction
   * - Windows
     - À compléter
     - Système d'exploitation
   * - DWSIM
     - À compléter
     - Modélisation et simulation du procédé
   * - Python
     - À compléter
     - Calculs numériques et traitement des résultats
   * - NumPy
     - À compléter
     - Calcul numérique
   * - SciPy
     - À compléter
     - Résolution numérique et optimisation, si utilisée
   * - Pandas
     - À compléter
     - Manipulation des données
   * - Matplotlib
     - À compléter
     - Génération des graphiques
   * - Sphinx
     - 9.1.0
     - Construction de la documentation

Les versions des bibliothèques Python doivent être relevées dans
l'environnement réellement utilisé. Une version mentionnée dans un
exemple ne doit pas être considérée comme une version installée.

Organisation des fichiers
------------------------

Le projet est organisé en plusieurs répertoires correspondant aux
différentes étapes de l'étude.

.. code-block:: text

   EC-2026-G16-ZLD-Effluents-Salins/
   |
   |-- DWSIM/
   |   |-- fichiers de simulation
   |   |-- README.md
   |
   |-- Python/
   |   |-- scripts de calcul
   |   |-- données d'entrée
   |   |-- README.md
   |
   |-- GUI/
   |   |-- fichiers de l'interface
   |   |-- README.md
   |
   |-- Resultats/
   |   |-- comparaison.csv
   |   |-- graphiques
   |   |-- README.md
   |
   |-- Presentation/
   |
   |-- docs/
       |-- 01_contexte.rst
       |-- 02_procede_pfd.rst
       |-- 03_modelisation.rst
       |-- 04_dwsim.rst
       |-- 05_python.rst
       |-- 06_gui.rst
       |-- 07_resultats.rst
       |-- 08_optimisation.rst
       |-- 09_conclusion.rst
       |-- 10_references.rst
       |-- 11_reproductibilite.rst

Les noms et sous-répertoires indiqués doivent être adaptés à
l'arborescence réellement présente dans le dépôt GitHub.

Données et paramètres nécessaires
---------------------------------

Pour reproduire les simulations, il est nécessaire de conserver les
données d'entrée et les paramètres utilisés dans les deux modèles.

Les informations à documenter comprennent notamment :

* le débit massique ou volumique de l'effluent d'alimentation ;
* la composition saline et la fraction massique d'eau ;
* la température et la pression d'alimentation ;
* les propriétés thermodynamiques et les modèles de calcul retenus ;
* les températures et pressions de fonctionnement des équipements ;
* le nombre d'effets de la distillation, si le modèle MED est retenu ;
* les conditions de concentration et de cristallisation ;
* les hypothèses relatives aux pertes thermiques et aux rendements.

Toutes les grandeurs doivent être accompagnées de leurs unités.
Les mêmes conditions d'entrée doivent être appliquées aux simulations
DWSIM et Python pour permettre une comparaison cohérente.

Scénarios étudiés
-----------------

Les scénarios doivent être identifiés et documentés dans un tableau
récapitulatif.

.. list-table::
   :header-rows: 1
   :widths: 25 40 35

   * - Scénario
     - Description
     - Objectif
   * - Nominal
     - Conditions de fonctionnement de référence
     - Établir les performances initiales
   * - Sensibilité
     - Modification d'un paramètre à la fois
     - Identifier les paramètres influents
   * - Optimisé
     - Conditions sélectionnées après analyse
     - Améliorer les performances du procédé

Les valeurs numériques de chaque scénario doivent être renseignées
à partir des fichiers d'entrée et des simulations effectivement réalisées.

Procédure de reproduction
-------------------------

La reproduction complète du travail suit l'ordre des étapes ci-dessous.

1. Récupération du dépôt
~~~~~~~~~~~~~~~~~~~~~~~

Cloner le dépôt GitHub :

.. code-block:: bash

   git clone https://github.com/HAFSAMESSAOUDI/EC-2026-G16-ZLD-Effluents-Salins.git

Accéder au répertoire du projet :

.. code-block:: bash

   cd EC-2026-G16-ZLD-Effluents-Salins

2. Exécution de la simulation DWSIM
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Ouvrir DWSIM.
* Charger le fichier de simulation correspondant au procédé.
* Vérifier les composants, les propriétés thermodynamiques et les
  conditions opératoires.
* Vérifier les unités et les paramètres des équipements.
* Exécuter le calcul et contrôler la convergence.
* Exporter les résultats nécessaires à la comparaison.

Le fichier de simulation utilisé et la version de DWSIM doivent être
identifiés dans le dépôt.

3. Exécution du modèle Python
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Créer un environnement virtuel :

.. code-block:: bash

   python -m venv .venv

Sous Windows PowerShell, l'activer :

.. code-block:: powershell

   .\.venv\Scripts\Activate.ps1

Installer les dépendances documentées dans le projet :

.. code-block:: bash

   python -m pip install -r Python/requirements.txt

Si le fichier de dépendances se trouve à un autre emplacement,
adapter la commande à son chemin réel.

Exécuter ensuite le script principal du modèle :

.. code-block:: bash

   python Python/nom_du_script_principal.py

Le nom du script doit être remplacé par celui réellement présent dans
le dépôt. Les fichiers d'entrée, les paramètres et les résultats
générés doivent être conservés.

4. Génération et comparaison des résultats
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Récupérer les résultats issus de DWSIM.
* Récupérer les résultats calculés avec Python.
* Vérifier que les deux modèles utilisent les mêmes conditions
  opératoires et les mêmes unités.
* Calculer les écarts absolus et relatifs.
* Générer les tableaux et graphiques comparatifs.
* Enregistrer les résultats dans le répertoire ``Resultats/``.

Le fichier ``Resultats/comparaison.csv`` constitue le support de
centralisation des résultats comparatifs.

5. Lancement de l'interface graphique
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Se placer dans le répertoire de l'interface :

.. code-block:: bash

   cd GUI

Lancer le script principal de l'interface :

.. code-block:: bash

   python nom_du_script_gui.py

Le nom de la commande dépend du framework et du fichier réellement
utilisés. L'interface doit permettre de consulter les paramètres
et les résultats disponibles, sans modifier silencieusement les
conditions des simulations de référence.

6. Construction de la documentation Sphinx
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Revenir à la racine du projet, puis installer les dépendances
documentaires :

.. code-block:: bash

   python -m pip install -r docs/requirements.txt

Construire la documentation HTML :

.. code-block:: bash

   python -m sphinx -n -W --keep-going -b html docs docs/_build/html

Ouvrir le fichier généré :

.. code-block:: text

   docs/_build/html/index.html

La construction doit être réalisée sans avertissement ni erreur.

Répartition des contributions
-----------------------------

Le travail est réalisé en groupe de trois membres. La répartition
ci-dessous constitue une proposition à confirmer selon les contributions
effectivement réalisées.

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Membre
     - Contributions
     - Livrables associés
   * - Zeroual Khadija
     - Modélisation, bilans, analyse des performances et rédaction
     - Modèle, calculs et documentation
   * - Benrhazal Salma
     - À compléter selon les tâches effectivement réalisées
     - À compléter
   * - Elangoud Douha
     - À compléter selon les tâches effectivement réalisées
     - À compléter

Cette répartition doit refléter les contributions réelles de chaque
membre et ne doit pas être utilisée comme une attribution automatique
des travaux.

Traçabilité des résultats
-------------------------

Pour garantir la traçabilité, chaque version des résultats présentés
doit être associée à une version précise du dépôt GitHub.

.. code-block:: text

   Branche :
   Tag :
   Commit :
   Date de génération des résultats :

Le commit ou le tag doit correspondre exactement à la version des
fichiers de simulation, des scripts Python, des données d'entrée et
des résultats présentés dans le rapport.

Les informations peuvent être obtenues avec les commandes suivantes :

.. code-block:: bash

   git branch --show-current
   git rev-parse HEAD
   git describe --tags --always
   git status --short

Une fois les résultats vérifiés et la documentation finalisée,
il est recommandé de créer un tag de version pour identifier
la version de référence de l'étude.

Limites de reproductibilité
---------------------------

La reproduction des résultats dépend de la disponibilité des fichiers
de simulation, des données d'entrée, des versions logicielles et des
modèles de propriétés thermodynamiques.

Toute modification des paramètres, des hypothèses ou des versions
logicielles peut entraîner des différences dans les résultats.
Ces différences doivent être documentées afin de préserver la
traçabilité scientifique du travail.