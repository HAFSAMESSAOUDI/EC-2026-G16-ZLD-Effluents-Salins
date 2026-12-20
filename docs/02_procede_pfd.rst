
Description du procédé et schéma PFD
====================================

1. Introduction
---------------

Le procédé étudié repose sur une filière de traitement des effluents
salins associant une distillation multi-effets (MED) et une
cristallisation évaporative.

Cette configuration vise à séparer progressivement l'eau et les sels
dissous contenus dans l'effluent initial. La première étape permet
de récupérer une fraction importante de l'eau par évaporation et
condensation. La saumure concentrée obtenue est ensuite dirigée vers
une étape de cristallisation afin de séparer les sels sous forme solide.

Le schéma général comprend deux sections principales :

- Une section de concentration par distillation multi-effets.
- Une section de cristallisation évaporative avec récupération
  de vapeur et séparation des cristaux.

2. Caractéristiques de l'alimentation
-------------------------------------

L'alimentation du procédé est constituée d'une saumure contenant
principalement de l'eau et du chlorure de sodium (NaCl).

Les paramètres de référence enregistrés dans le modèle Python
et le module de comparaison DWSIM sont présentés dans le tableau
suivant.

+-----------------------------+----------------+-------------+
| Paramètre                   | Valeur         | Unité       |
+=============================+================+=============+
| Débit massique              | 0,75           | kg/s        |
+-----------------------------+----------------+-------------+
| Fraction massique de NaCl   | 0,07           | kg/kg       |
+-----------------------------+----------------+-------------+
| Température                 | 30             | °C          |
+-----------------------------+----------------+-------------+

La fraction massique de NaCl correspond à 7 % de la masse totale
de l'alimentation.

Le débit massique initial de sel est donc :

.. math::

   \dot{m}_{NaCl,F} = \dot{m}_F X_F

Le débit massique d'eau est donné par :

.. math::

   \dot{m}_{eau,F} = \dot{m}_F(1-X_F)

Ces deux grandeurs constituent les bases des bilans massiques
du procédé.

3. Section de distillation multi-effets (MED)
---------------------------------------------

3.1. Principe de fonctionnement
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La distillation multi-effets consiste à réaliser plusieurs étapes
successives d'évaporation et de condensation afin de récupérer
l'eau contenue dans la saumure.

Le système étudié comporte cinq effets. Chaque effet fonctionne
à une pression inférieure à celle de l'effet précédent, ce qui
permet de réduire progressivement la température d'ébullition.

La vapeur produite dans un effet est utilisée comme source
thermique pour l'effet suivant. Ce principe permet de valoriser
la chaleur latente de condensation de la vapeur et de limiter
les besoins en énergie thermique externe.

La saumure résiduelle traverse successivement les différents
effets et devient progressivement plus concentrée en sels.

3.2. Configuration des cinq effets
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le modèle de référence comporte cinq effets caractérisés par
des températures de vapeur décroissantes.

Les valeurs enregistrées dans le module de comparaison DWSIM
sont les suivantes :

+--------+---------------------+------------------+------------------+
| Effet  | Température vapeur  | Pression         | Distillat        |
|        | (°C)                | (kPa)            | (kg/s)           |
+========+=====================+==================+==================+
| 1      | 70,98               | 30,4             | 0,24489          |
+--------+---------------------+------------------+------------------+
| 2      | 64,99               | 22,9             | 0,10813          |
+--------+---------------------+------------------+------------------+
| 3      | 58,35               | 16,4             | 0,09126          |
+--------+---------------------+------------------+------------------+
| 4      | 51,18               | 10,9             | 0,09365          |
+--------+---------------------+------------------+------------------+
| 5      | 47,05               | 8,0              | 0,06262          |
+--------+---------------------+------------------+------------------+

Le débit total de distillat MED indiqué dans les données de
référence est de 0,60054 kg/s.

Ces données illustrent la diminution progressive de la température
et de la pression au cours de la distillation multi-effets.

3.3. Équipements et fonctions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les équipements de la section MED assurent les fonctions suivantes :

- Les échangeurs thermiques assurent le transfert de chaleur
  nécessaire au chauffage et à l'évaporation de la saumure.
- Les séparateurs de phases permettent de distinguer la vapeur
  produite de la saumure liquide résiduelle.
- Les vannes de détente permettent de réduire la pression des
  courants entre certaines étapes du procédé.
- Le condenseur permet de condenser la vapeur finale et de récupérer
  une fraction supplémentaire d'eau.
- Les pompes assurent la circulation des fluides dans les différents
  circuits.

Les équipements et leurs désignations définitives seront présentés
à partir du flowsheet DWSIM du groupe.

4. Section de cristallisation évaporative
-----------------------------------------

4.1. Alimentation du cristalliseur
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

À la sortie de la section MED, la saumure présente une concentration
en sels supérieure à celle de l'alimentation initiale.

Cette saumure constitue l'alimentation de la section de cristallisation.
L'objectif est de poursuivre la séparation entre l'eau et les sels
dissous en provoquant l'évaporation d'une fraction de l'eau et la
formation de cristaux.

4.2. Principe de la cristallisation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La cristallisation évaporative repose sur l'augmentation de la
concentration de la solution jusqu'à atteindre une condition
de sursaturation.

Lorsque la concentration dépasse la solubilité du sel dans les
conditions opératoires considérées, une phase solide peut se former.

Dans le modèle Python, la cristallisation est représentée par
un cristalliseur évaporatif sous vide avec recirculation.

La recirculation permet de mélanger la saumure concentrée avec
une fraction du liquide circulant dans le cristalliseur afin
d'assurer les conditions thermiques et de concentration nécessaires.

Le modèle prend notamment en compte :

- La température de la chambre de cristallisation.
- La solubilité du chlorure de sodium.
- L'élévation du point d'ébullition.
- Le débit de recirculation.
- Le taux de cristallisation.
- Les besoins thermiques du cristalliseur.

4.3. Séparation des phases
~~~~~~~~~~~~~~~~~~~~~~~~~

La section de cristallisation permet d'obtenir plusieurs courants :

- Une phase vapeur contenant l'eau évaporée.
- Une phase solide constituée de cristaux de NaCl.
- Une phase liquide résiduelle, appelée liqueur mère.

La vapeur peut être dirigée vers un condenseur afin de récupérer
une fraction supplémentaire d'eau.

Les cristaux sont séparés de la phase liquide par une opération
de séparation solide-liquide.

La liqueur mère doit faire l'objet d'une attention particulière :
sa présence implique qu'une étape complémentaire de traitement,
de recyclage ou de récupération peut être nécessaire pour atteindre
un rejet liquide nul effectif.

5. Récupération des ressources
------------------------------

Le procédé permet d'envisager deux voies principales de récupération :

5.1. Récupération de l'eau
~~~~~~~~~~~~~~~~~~~~~~~~~

L'eau récupérée provient principalement de la condensation des
vapeurs produites dans les effets MED et dans le cristalliseur.

Le distillat obtenu peut être envisagé pour une réutilisation
industrielle après vérification de ses caractéristiques physico-
chimiques et de sa conformité à l'usage prévu.

5.2. Récupération des sels
~~~~~~~~~~~~~~~~~~~~~~~~~

Les sels précipités sont récupérés sous forme de cristaux solides.

Leur valorisation éventuelle dépend de leur pureté, de leur
composition et de la présence d'impuretés résiduelles.

6. Bilan général de fonctionnement
----------------------------------

Le procédé repose sur une succession d'opérations permettant
de séparer progressivement les constituants de l'effluent.

Le bilan général peut être représenté par les relations suivantes :

.. math::

   \dot{m}_F = \dot{m}_{eau,récupérée}
   + \dot{m}_{cristaux}
   + \dot{m}_{liqueur\ mère}

Cette expression représente le bilan global simplifié en régime
permanent, en l'absence d'autres sorties ou accumulations.

Le bilan de matière doit être vérifié séparément pour l'eau
et pour le chlorure de sodium.

La récupération de l'eau est évaluée par :

.. math::

   R_{eau} =
   \frac{\dot{m}_{eau,récupérée}}
   {\dot{m}_{eau,F}}\times 100

La récupération du sel sous forme solide est évaluée par :

.. math::

   R_{sel} =
   \frac{\dot{m}_{NaCl,cristaux}}
   {\dot{m}_{NaCl,F}}\times 100

Ces indicateurs permettront d'évaluer les performances globales
de la filière de traitement.

7. Conclusion
-------------

L'association de la distillation multi-effets et de la cristallisation
évaporative constitue une configuration intéressante pour le traitement
des effluents salins.

La MED permet de récupérer une fraction importante de l'eau et
d'augmenter la concentration de la saumure. La cristallisation
évaporative poursuit la séparation en favorisant la récupération
des sels sous forme solide.

L'évaluation de la performance globale nécessite toutefois de
vérifier les bilans de matière et d'énergie, les débits de liqueur
mère et les conditions de récupération des différentes phases.

Les résultats détaillés des simulations et la comparaison entre
DWSIM et Python seront présentés dans les chapitres suivants.
