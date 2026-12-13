# BI-DataMining --- Analyse décisionnelle et Data Mining des absences

Projet académique réalisé dans le cadre du Master 1 --- Semestre 1.\
L'objectif est de construire une solution décisionnelle complète pour
analyser les absences des employés, depuis la génération et
l'intégration des données jusqu'à l'analyse multidimensionnelle, la
visualisation et le clustering avec K-Means.

------------------------------------------------------------------------

## Table des matières

1.  [Présentation du projet](#1-présentation-du-projet)
2.  [Objectifs](#2-objectifs)
3.  [Architecture générale](#3-architecture-générale)
4.  [Technologies utilisées](#4-technologies-utilisées)
5.  [Génération des données](#5-génération-des-données)
6.  [Modélisation décisionnelle](#6-modélisation-décisionnelle)
7.  [ETL avec Talend](#7-etl-avec-talend)
8.  [Base de données SQL Server](#8-base-de-données-sql-server)
9.  [Cube OLAP avec SSAS
    Multidimensional](#9-cube-olap-avec-ssas-multidimensional)
10. [Rapports Power BI](#10-rapports-power-bi)
11. [Data Mining avec WEKA ---
    K-Means](#11-data-mining-avec-weka--k-means)
12. [Résultats du clustering](#12-résultats-du-clustering)
13. [Structure du dépôt](#13-structure-du-dépôt)
14. [Installation et exécution](#14-installation-et-exécution)
15. [Contrôles et validation](#15-contrôles-et-validation)
16. [Limites et précautions
    d'interprétation](#16-limites-et-précautions-dinterprétation)
17. [Pistes d'amélioration](#17-pistes-damélioration)
18. [Auteurs et contexte académique](#18-auteurs-et-contexte-académique)

------------------------------------------------------------------------

## 1. Présentation du projet

Le projet **BI-DataMining** porte sur l'analyse des absences au sein
d'une organisation. Il met en place une chaîne décisionnelle permettant
de transformer des données opérationnelles relatives aux employés et aux
demandes d'absence en informations utiles à l'analyse.

La solution couvre les principales étapes d'un projet décisionnel :

-   génération de données de démonstration cohérentes ;
-   préparation et intégration des données avec un processus ETL ;
-   stockage dans un entrepôt de données relationnel ;
-   modélisation dimensionnelle en étoile ;
-   création d'un cube OLAP multidimensionnel ;
-   conception de tableaux de bord interactifs ;
-   segmentation des employés à l'aide de l'algorithme K-Means.

Le projet utilise des données synthétiques. Les noms des employés sont
marocains et les libellés métier sont principalement en français.

## 2. Objectifs

### Objectif général

Mettre en œuvre une solution de Business Intelligence et de Data Mining
pour suivre, analyser et mieux comprendre les absences des employés.

### Objectifs spécifiques

1.  Construire un jeu de données représentatif comprenant les employés,
    les villes, les catégories et les demandes d'absence.
2.  Prendre en compte les jours ouvrables et les jours fériés officiels
    marocains dans la préparation des données.
3.  Organiser les données dans un entrepôt de données SQL Server.
4.  Concevoir un schéma en étoile avec une table de faits et des
    dimensions.
5.  Construire un cube SSAS Multidimensional pour effectuer des analyses
    OLAP.
6.  Créer des rapports Power BI pour analyser les absences selon
    plusieurs axes.
7.  Appliquer K-Means afin de regrouper les employés en trois groupes
    interprétables :
    -   faible taux d'absence ;
    -   taux d'absence modéré ;
    -   taux d'absence élevé.

## 3. Architecture générale

La chaîne de traitement suit le flux conceptuel ci-dessous :

``` text
Données synthétiques
        |
        v
Génération des données avec Python
(employés, villes, catégories, jours fériés,
demandes et détails d'absence)
        |
        v
Fichiers CSV
        |
        v
ETL avec Talend Open Studio
        |
        v
SQL Server — AbsenceDW
(entrepôt de données en étoile)
        |
        v
SSAS Multidimensional
(dimensions, mesures et cube OLAP)
        |
        v
Power BI
(tableaux de bord décisionnels)


Données employés et indicateurs d'absence
        |
        v
Préparation du jeu de données avec SQL Server
        |
        v
Export CSV
        |
        v
WEKA — Prétraitement et K-Means
        |
        v
Affectation de chaque employé à un cluster
        |
        v
Excel — enrichissement et libellés métier
        |
        v
Power BI — tableau de bord de clustering
```

Le flux OLAP et le flux de Data Mining sont deux usages complémentaires
des données de l'entrepôt : le premier sert à l'analyse
multidimensionnelle, tandis que le second sert à découvrir des groupes
d'employés présentant des profils d'absence similaires.

## 4. Technologies utilisées

  -----------------------------------------------------------------------
  Technologie                         Rôle dans le projet
  ----------------------------------- -----------------------------------
  Python                              Génération et préparation des
                                      données

  Faker                               Génération de données synthétiques,
                                      notamment des identités

  Pandas                              Manipulation et export des données

  NumPy                               Opérations numériques et génération
                                      de données

  CSV                                 Format d'échange des données

  Talend Open Studio 8.x              Intégration et transformation ETL

  Microsoft SQL Server                Stockage relationnel et entrepôt de
                                      données

  SQL                                 Requêtes, agrégations et
                                      préparation des données

  SQL Server Analysis Services (SSAS) Cube OLAP en mode Multidimensional

  Power BI Desktop                    Rapports et visualisations
                                      interactives

  WEKA                                Prétraitement et clustering K-Means

  Microsoft Excel                     Enrichissement du résultat WEKA et
                                      préparation des libellés
  -----------------------------------------------------------------------

## 5. Génération des données

Un générateur Python a été développé pour produire des données
synthétiques cohérentes destinées à alimenter l'entrepôt.

### Données générées

Les volumes principaux du jeu de données sont les suivants :

  Élément                            Volume
  -------------------------------- --------
  Employés                              550
  Villes marocaines                      12
  Services / départements                 6
  Catégories d'absence                    6
  Demandes d'absence                 10 000
  Jours fériés officiels chargés         47

Les données d'absence comprennent notamment les demandes, les
affectations et les détails nécessaires à la construction du modèle
décisionnel.

Les statuts des 10 000 demandes générées sont répartis comme suit :

  Statut             Nombre
  ------------ ------------
  Acceptée            8 000
  Refusée             1 200
  En attente            800
  **Total**      **10 000**

Les employés utilisent des prénoms et noms marocains. Les villes,
catégories et statuts utilisent des libellés français.

### Jours ouvrables et jours fériés

Le projet contient un fichier de jours fériés marocains
`data/jours_feries.csv`. Les fonctions de calcul prennent en compte :

-   les jours de la semaine ;
-   les week-ends ;
-   les jours fériés officiels ;
-   le calcul du nombre de jours ouvrables entre deux dates.

Les fonctions utilitaires incluent notamment le chargement des jours
fériés, la vérification d'un jour ouvrable, le comptage des jours
ouvrables et l'ajout d'un nombre de jours ouvrables à une date.

### Exécution du générateur

Depuis le dossier du générateur de données :

``` bash
# Créer et activer un environnement virtuel (Windows)
python -m venv venv
venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Générer les données
python main.py
```

Les fichiers générés sont enregistrés dans le dossier `data/` du
générateur. Les noms exacts des fichiers peuvent dépendre de la version
du générateur présente dans le dépôt.

## 6. Modélisation décisionnelle

L'entrepôt de données suit un **schéma en étoile (Star Schema)**. La
table de faits centrale contient les événements d'absence et les mesures
à analyser. Elle est reliée aux dimensions descriptives.

### Dimensions

-   **Dim_Employe** : informations descriptives sur les employés.
-   **dim_ville** : informations géographiques.
-   **dim_categorie** : catégories d'absence.
-   **dim_date** : informations calendaires permettant l'analyse
    temporelle.

### Table de faits

-   **fact_absence** : faits et indicateurs associés aux demandes
    d'absence.

Les principaux champs exploités comprennent :

  Champ                Utilisation
  -------------------- -------------------------------------------
  `nb_jour`            Nombre de jours d'absence
  `num_demande`        Identifiant de la demande
  `taux_absenteisme`   Taux associé à l'enregistrement d'absence
  `status`             Statut de la demande
  `code_emp`           Référence à l'employé
  `Id Date Début`      Rôle de la date de début
  `Id Date Demande`    Rôle de la date de demande
  `Id Date Fin`        Rôle de la date de fin

La dimension date est utilisée selon plusieurs rôles : date de début,
date de demande et date de fin. Elle contient des attributs calendaires
tels que l'année, le trimestre, le mois et le jour.

### Pourquoi un schéma en étoile ?

Le schéma en étoile facilite les agrégations et les analyses selon
plusieurs dimensions. Il permet par exemple de répondre à des questions
comme :

-   Combien de jours d'absence ont été enregistrés par année ?
-   Quelles catégories représentent le plus de jours d'absence ?
-   Comment les absences se répartissent-elles entre les villes ?
-   Comment évoluent les demandes selon les périodes ?
-   Quelle est la répartition des demandes acceptées, refusées et en
    attente ?

## 7. ETL avec Talend

Talend Open Studio est utilisé pour réaliser le processus ETL :

-   **Extract** : lire les données sources générées, notamment les
    fichiers CSV ;
-   **Transform** : préparer les données, appliquer les transformations
    nécessaires et organiser les champs ;
-   **Load** : charger les données dans les tables SQL Server de
    l'entrepôt.

Le processus ETL assure le passage des fichiers sources vers le modèle
décisionnel. Les flux doivent respecter les relations entre les
dimensions et la table de faits, notamment les clés de référence.

> Les noms précis des jobs Talend, leurs composants et l'ordre détaillé
> des sous-jobs doivent être documentés à partir des fichiers Talend
> réellement présents dans le dépôt.

## 8. Base de données SQL Server

La base décisionnelle utilisée dans le projet est :

``` sql
AbsenceDW
```

Elle contient les dimensions et la table de faits du schéma en étoile.

### Vérifier les tables

Après le chargement des données, il est possible de vérifier les volumes
avec des requêtes SQL telles que :

``` sql
USE AbsenceDW;
GO

SELECT COUNT(*) AS NombreEmployes
FROM Dim_Employe;

SELECT COUNT(*) AS NombreFaitsAbsence
FROM fact_absence;
```

### Exemple : préparer les données employé pour K-Means

La requête suivante construit une ligne par employé. Elle agrège les
absences acceptées et conserve aussi les employés sans absence acceptée
grâce à `LEFT JOIN`.

``` sql
USE AbsenceDW;
GO

WITH EmployeeAbsences AS (
    SELECT
        code_emp,
        SUM(nb_jour) AS Total_Nb_Jour,
        COUNT(DISTINCT num_demande) AS Nb_Demandes,
        AVG(taux_absenteisme) AS Taux_Absenteisme_Moyen
    FROM fact_absence
    WHERE status = N'Acceptée'
    GROUP BY code_emp
)
SELECT
    e.code_emp AS Employee_ID,
    e.nom AS Nom,
    e.prenom AS Prenom,
    COALESCE(a.Total_Nb_Jour, 0) AS Total_Nb_Jour,
    COALESCE(a.Nb_Demandes, 0) AS Nb_Demandes,
    COALESCE(a.Taux_Absenteisme_Moyen, 0) AS Taux_Absenteisme_Moyen
FROM Dim_Employe e
LEFT JOIN EmployeeAbsences a
    ON e.code_emp = a.code_emp
ORDER BY e.code_emp;
```

Le résultat attendu contient **550 lignes**, soit une ligne par employé.
Il est exporté en CSV pour être utilisé dans WEKA.

## 9. Cube OLAP avec SSAS Multidimensional

Le projet utilise **SSAS Multidimensional**, conformément à l'approche
multidimensionnelle demandée dans le cadre académique.

Le cube créé est nommé :

``` text
Absence Cube
```

Il s'appuie sur la base `AbsenceDW`.

### Dimensions et hiérarchies

Les dimensions du cube permettent d'analyser les faits par employé,
ville, catégorie et date.

La dimension Date possède une hiérarchie :

``` text
Année
  └── Trimestre
        └── Mois
              └── Jour
```

La dimension Date est utilisée avec trois rôles :

-   Date Début ;
-   Date Demande ;
-   Date Fin.

### Mesures principales

  -----------------------------------------------------------------------
  Mesure                              Agrégation / signification
  ----------------------------------- -----------------------------------
  `Nb Jour`                           Somme des jours d'absence

  `Fact Absence Count`                Nombre d'enregistrements de faits

  `Taux Absenteisme`                  Valeur du taux enregistrée dans la
                                      table de faits

  `Duree Moyenne Absence`             Nombre moyen de jours par
                                      enregistrement

  `Taux Absenteisme Moyen`            Moyenne calculée du taux enregistré
  -----------------------------------------------------------------------

Exemple de membre calculé pour la durée moyenne :

``` mdx
IIF(
    [Measures].[Fact Absence Count] = 0,
    NULL,
    [Measures].[Nb Jour] / [Measures].[Fact Absence Count]
)
```

Exemple de membre calculé pour le taux moyen, selon la convention de
stockage des taux dans le projet :

``` mdx
IIF(
    [Measures].[Fact Absence Count] = 0,
    NULL,
    (
        [Measures].[Taux Absenteisme]
        / [Measures].[Fact Absence Count]
    ) / 100
)
```

Le format d'affichage de ce dernier membre est configuré en pourcentage.

**Important :** la formule de taux moyen ci-dessus correspond à la
moyenne des taux enregistrés par enregistrement, selon la structure de
données utilisée. Elle ne doit pas être présentée automatiquement comme
le taux global d'absence de toute l'organisation sans validation de son
dénominateur métier.

### Déploiement et traitement

Les étapes générales de mise en service du cube sont :

1.  Configurer la source de données vers `AbsenceDW`.
2.  Configurer la vue de source de données.
3.  Créer les dimensions et leurs attributs.
4.  Définir les relations et les rôles de date.
5.  Créer le cube et ses mesures.
6.  Ajouter les membres calculés nécessaires.
7.  Déployer le projet SSAS.
8.  Traiter (Process) le cube et vérifier les résultats dans le
    navigateur du cube.

## 10. Rapports Power BI

Le projet comprend un rapport de Business Intelligence connecté au cube
SSAS en **Live Connection**. Le rapport principal comporte cinq pages
d'analyse.

### 10.1 Vue générale

Présente les indicateurs clés et une vue synthétique des absences :

-   indicateurs globaux ;
-   évolution ou répartition par année ;
-   analyse par catégorie ;
-   analyse par ville.

### 10.2 Analyse temporelle

Permet d'étudier les absences selon le temps :

-   année, trimestre et mois ;
-   évolution mensuelle du nombre de demandes ;
-   durée moyenne selon la catégorie ;
-   filtres temporels.

### 10.3 Analyse géographique et par catégorie

Permet de comparer les absences entre les villes et les catégories,
notamment au moyen de graphiques empilés.

### 10.4 Analyse des demandes par catégorie et par ville

Permet d'examiner la répartition des demandes selon les catégories et
les villes.

### 10.5 Analyse des statuts

Présente la répartition des demandes selon leur statut :

-   Acceptée ;
-   Refusée ;
-   En attente.

La page comprend notamment une visualisation de répartition et des
tableaux consacrés aux demandes refusées et en attente.

### Rapport de clustering

Un second rapport Power BI indépendant est consacré aux résultats
K-Means. Il importe le fichier Excel contenant les affectations aux
clusters et les informations des employés.

Titre du tableau de bord :

**Analyse et Segmentation des Employés selon leur Taux d'Absence par la
Méthode K-Means**

Les visualisations comprennent :

1.  **Répartition des employés par niveau d'absence** --- diagramme en
    anneau ;
2.  **Nombre d'employés par niveau d'absence** --- histogramme ;
3.  **Taux moyen d'absence par niveau de regroupement** --- comparaison
    des moyennes ;
4.  **Nombre moyen de jours d'absence par niveau** --- comparaison des
    jours moyens ;
5.  **Classification des employés par niveau d'absence** --- tableau
    détaillé avec identifiant, nom, prénom, groupe et indicateurs.

Le rapport de clustering est séparé du rapport SSAS afin de conserver le
rapport principal en Live Connection et d'importer simplement le fichier
Excel des affectations.

## 11. Data Mining avec WEKA --- K-Means

### Objectif

Le but du clustering est de segmenter les 550 employés en trois groupes
selon leurs profils d'absence :

-   faible taux d'absence ;
-   taux d'absence modéré ;
-   taux d'absence élevé.

K-Means est un algorithme de clustering non supervisé. Il cherche à
répartir les observations en K groupes en minimisant la distance entre
les observations et le centroïde de leur groupe.

### Préparation des données

Le CSV exporté depuis SQL Server contient initialement :

-   `Employee_ID`
-   `Nom`
-   `Prenom`
-   `Total_Nb_Jour`
-   `Nb_Demandes`
-   `Taux_Absenteisme_Moyen`

Les colonnes d'identification et de nom (`Employee_ID`, `Nom`, `Prenom`)
ne sont pas utilisées dans le calcul des distances. Elles servent
ensuite à retrouver les employés associés aux résultats.

Les trois variables numériques utilisées pour le clustering sont :

1.  `Total_Nb_Jour` ;
2.  `Nb_Demandes` ;
3.  `Taux_Absenteisme_Moyen`.

### Prétraitement

Dans WEKA Explorer :

1.  Charger le fichier CSV des employés.
2.  Retirer les attributs d'identification et de nom du jeu de données
    utilisé par l'algorithme.
3.  Conserver les trois variables numériques.
4.  Mettre l'attribut de classe sur `None` pour que la standardisation
    soit appliquée à toutes les variables numériques.
5.  Appliquer le filtre `Standardize`.
6.  Ouvrir l'onglet `Cluster`.
7.  Choisir `SimpleKMeans`.
8.  Fixer `numClusters = 3`.
9.  Utiliser le jeu d'entraînement.
10. Activer la conservation de l'ordre des instances
    (`preserveInstancesOrder`) afin de pouvoir associer les affectations
    aux lignes d'origine.
11. Exécuter le clustering et enregistrer les affectations.

### Pourquoi standardiser ?

Les variables n'ont pas nécessairement la même échelle. Le nombre de
jours, le nombre de demandes et le taux moyen peuvent avoir des
amplitudes différentes.

La standardisation met les variables sur une échelle comparable, afin
qu'une variable ne domine pas artificiellement le calcul des distances
uniquement à cause de son unité ou de son amplitude.

### Réassociation des employés

Les affectations exportées par WEKA sont ensuite rapprochées des
informations d'origine dans Excel en utilisant l'ordre des instances
conservé lors du clustering.

Le fichier Excel final contient notamment :

-   numéro d'instance ;
-   variables numériques utilisées ;
-   cluster attribué ;
-   identifiant employé ;
-   nom ;
-   prénom ;
-   taux moyen original non standardisé ;
-   niveau d'absence traduit en libellé français.

Les libellés sont affectés selon le classement des moyennes originales
des taux d'absence observées dans les clusters.

## 12. Résultats du clustering

Le modèle final a été exécuté sur **550 employés**, avec trois variables
standardisées et trois clusters.

### Résultat WEKA

  Indicateur                                        Résultat
  -------------------------------------- -------------------
  Nombre d'instances                                     550
  Nombre de variables utilisées                            3
  Nombre de clusters                                       3
  Nombre d'itérations                                      8
  Within-cluster sum of squared errors     14.28226394846665

### Taille des clusters

  Cluster WEKA     Employés        Part
  -------------- ---------- -----------
  Cluster 0             114        21 %
  Cluster 1             233        42 %
  Cluster 2             203        37 %
  **Total**         **550**   **100 %**

### Centroïdes standardisés

  Variable                     Cluster 0   Cluster 1   Cluster 2
  -------------------------- ----------- ----------- -----------
  `Total_Nb_Jour`                 1.5366     -0.8583      0.1222
  `Nb_Demandes`                   1.5771     -0.8681      0.1107
  `Taux_Absenteisme_Moyen`        0.0768     -0.1497      0.1288

Les centroïdes montrent notamment que le Cluster 0 présente des valeurs
standardisées élevées pour le nombre de jours et le nombre de demandes,
alors que le Cluster 1 présente des valeurs faibles sur ces deux
variables. Le Cluster 2 est plus proche de la moyenne sur ces
indicateurs.

### Interprétation métier des clusters

Les moyennes du taux d'absence original calculées dans Excel sont :

  Cluster WEKA            Taux moyen original
  --------------------- ---------------------
  Cluster 0                       2.453722509
  Cluster 1                       2.281159047
  Cluster 2                       2.493315616
  **Moyenne globale**         **2.395231807**

Les libellés métier ont été attribués en classant les clusters selon
leur moyenne du taux d'absence original :

  Cluster WEKA   Libellé métier            Employés
  -------------- ----------------------- ----------
  Cluster 1      Faible taux d'absence          233
  Cluster 0      Taux d'absence modéré          114
  Cluster 2      Taux d'absence élevé           203

Ces noms sont des étiquettes interprétatives ajoutées après l'exécution
de K-Means. Les numéros de cluster WEKA n'ont pas de signification
ordinale intrinsèque.

**À retenir :** K-Means a utilisé les trois variables, pas uniquement le
taux d'absence. Les différences entre les moyennes de taux sont
relativement faibles. Les libellés faible, modéré et élevé représentent
donc un classement relatif entre les trois groupes dans ce jeu de
données, et non des seuils réglementaires ou des catégories absolues.

## 13. Structure du dépôt

La structure générale connue du dépôt est la suivante :

``` text
BI-DataMining/
│
├── AbsenceCube/
│   └── Projet SSAS Multidimensional et cube OLAP
│
├── DataMining (Weka)/
│   └── Fichiers et résultats liés au clustering
│
├── PowerBI Dashboard/
│   └── Rapports Power BI (.pbix) et ressources associées
│
├── Sql Server DataBase/
│   └── Scripts, sauvegardes ou ressources SQL Server
│
├── Talend/
│   └── Jobs et ressources ETL
│
├── absence_data_generator/
│   ├── generators/
│   ├── utils/
│   ├── data/
│   ├── main.py
│   └── requirements.txt
│
└── README.md
```

Cette arborescence présente les principaux dossiers observés dans le
dépôt. Les noms et fichiers internes peuvent varier selon les versions
sauvegardées. Le dossier `venv/` ne doit normalement pas être versionné
dans Git.

## 14. Installation et exécution

Le projet combine plusieurs outils de bureau. Il ne se lance donc pas
avec une seule commande. Chaque partie doit être ouverte et exécutée
dans son environnement.

### Prérequis

-   Windows ;
-   Python 3 ;
-   Microsoft SQL Server ;
-   SQL Server Management Studio (SSMS) ;
-   SQL Server Data Tools / Visual Studio avec les composants SSAS
    Multidimensional nécessaires ;
-   Talend Open Studio 8.x ;
-   Power BI Desktop ;
-   WEKA ;
-   Microsoft Excel.

### Étape 1 --- Récupérer le dépôt

``` bash
git clone <URL_DU_DEPOT>
cd BI-DataMining
```

Remplacer `<URL_DU_DEPOT>` par l'URL réelle du dépôt Git.

### Étape 2 --- Générer les données

``` bash
cd absence_data_generator

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
python main.py
```

Vérifier que les fichiers de données attendus ont été générés dans le
dossier `data/`.

### Étape 3 --- Préparer SQL Server

1.  Ouvrir SQL Server Management Studio.
2.  Se connecter à l'instance SQL Server utilisée pour le projet.
3.  Restaurer la sauvegarde de la base si une sauvegarde est fournie, ou
    exécuter les scripts SQL du dépôt dans l'ordre prévu.
4.  Vérifier la présence de la base `AbsenceDW`.
5.  Vérifier les dimensions et la table de faits.
6.  Vérifier les volumes chargés.

Les noms d'instance, identifiants et chemins de sauvegarde dépendent de
l'environnement local et ne sont pas codés en dur dans ce README.

### Étape 4 --- Exécuter les jobs Talend

1.  Ouvrir le projet Talend présent dans le dossier `Talend/`.
2.  Vérifier les connexions aux fichiers sources.
3.  Vérifier la connexion à SQL Server.
4.  Exécuter les jobs ETL dans l'ordre défini dans le projet.
5.  Contrôler les volumes chargés dans `AbsenceDW`.

### Étape 5 --- Déployer et traiter le cube SSAS

1.  Ouvrir la solution SSAS dans `AbsenceCube/`.
2.  Vérifier la source de données SQL Server.
3.  Vérifier les propriétés de déploiement.
4.  Déployer le cube `Absence Cube`.
5.  Traiter les dimensions et le cube.
6.  Vérifier les mesures dans le navigateur SSAS.

### Étape 6 --- Ouvrir les rapports Power BI

-   Ouvrir le rapport principal dans `PowerBI Dashboard/` et vérifier sa
    connexion Live à SSAS.
-   Ouvrir le rapport de clustering et vérifier la source Excel
    importée.
-   Actualiser les données si nécessaire.

### Étape 7 --- Reproduire le clustering

1.  Exécuter la requête SQL de préparation des données employé.
2.  Exporter les 550 lignes au format CSV.
3.  Charger le CSV dans WEKA.
4.  Retirer les colonnes d'identification et de nom des variables
    utilisées.
5.  Standardiser les trois variables numériques.
6.  Exécuter `SimpleKMeans` avec trois clusters et conserver l'ordre des
    instances.
7.  Exporter les affectations.
8.  Réassocier les résultats aux employés dans Excel.
9.  Calculer ou récupérer les taux originaux et ajouter les libellés
    métier.
10. Actualiser le rapport Power BI de clustering.

## 15. Contrôles et validation

Avant de considérer le projet comme terminé, vérifier les points
suivants :

### Données sources

-   [ ] Les fichiers de données sont générés.
-   [ ] Les 550 employés sont présents.
-   [ ] Les villes et catégories sont correctement référencées.
-   [ ] Les dates et jours ouvrables sont cohérents.
-   [ ] Les statuts des demandes sont renseignés.

### Entrepôt SQL Server

-   [ ] La base `AbsenceDW` est accessible.
-   [ ] Les dimensions sont chargées.
-   [ ] La table `fact_absence` contient les données attendues.
-   [ ] Les clés de référence correspondent aux dimensions.
-   [ ] Les valeurs de mesures sont cohérentes.

### SSAS

-   [ ] Le cube `Absence Cube` est déployé.
-   [ ] Les dimensions sont traitées.
-   [ ] Les hiérarchies de dates fonctionnent.
-   [ ] Les mesures retournent des valeurs.
-   [ ] Les membres calculés ne provoquent pas d'erreur.

### Power BI

-   [ ] Le rapport principal se connecte correctement à SSAS.
-   [ ] Les cinq pages du rapport principal affichent les données.
-   [ ] Les filtres et interactions fonctionnent.
-   [ ] Le rapport de clustering contient les 550 employés.
-   [ ] Les trois niveaux d'absence apparaissent dans les visuels.
-   [ ] Les nombres des visuels correspondent aux affectations WEKA.

### WEKA

-   [ ] Les trois variables numériques sont standardisées.
-   [ ] Le nombre de clusters est fixé à 3.
-   [ ] Les 550 instances sont prises en compte.
-   [ ] L'ordre des instances est conservé pour la réassociation.
-   [ ] Les affectations sont exportées et associées aux bons employés.

## 16. Limites et précautions d'interprétation

1.  **Données synthétiques :** les résultats servent à démontrer une
    démarche BI et Data Mining. Ils ne décrivent pas nécessairement le
    comportement réel d'une organisation.
2.  **Taux moyen :** `Taux_Absenteisme_Moyen` est calculé comme la
    moyenne des taux enregistrés dans les faits acceptés pour chaque
    employé. Il s'agit d'un indicateur construit à partir des données
    disponibles, pas automatiquement d'un taux annuel global calculé à
    partir du temps théorique de travail.
3.  **Employés sans absence acceptée :** la requête SQL conserve ces
    employés et remplace les valeurs absentes des agrégats par zéro.
4.  **Clustering multivarié :** K-Means utilise les jours d'absence, le
    nombre de demandes et le taux moyen. Les clusters ne sont donc pas
    créés uniquement à partir du taux.
5.  **Étiquettes des clusters :** les noms faible, modéré et élevé sont
    attribués après l'apprentissage en comparant les moyennes des taux
    originaux. Les numéros de cluster peuvent changer lors d'une
    nouvelle exécution.
6.  **Interprétation relative :** les moyennes de taux des groupes sont
    proches. Il faut présenter les niveaux comme une segmentation
    relative à ce jeu de données, et non comme des seuils universels.
7.  **Reproductibilité :** pour reproduire exactement les mêmes
    affectations, il faut conserver le fichier source, le prétraitement,
    les paramètres WEKA et la configuration de l'algorithme.

## 17. Pistes d'amélioration

-   Ajouter une documentation détaillée de chaque job Talend et de ses
    contrôles.
-   Automatiser l'export SQL, le clustering et l'intégration des
    résultats.
-   Ajouter des indicateurs calculés à partir du temps de travail
    théorique par employé.
-   Comparer plusieurs valeurs de K et évaluer les clusters avec des
    métriques adaptées, par exemple le coefficient de silhouette.
-   Tester la stabilité des groupes sur plusieurs exécutions.
-   Ajouter des filtres Power BI supplémentaires si les données de ville
    et de service sont disponibles dans le jeu de clustering.
-   Documenter les règles de qualité et de validation des données.

## 18. Auteurs et contexte académique

**Projet :** BI-DataMining --- Analyse décisionnelle et Data Mining des
absences\
**Niveau :** Master 1 --- Semestre 1\
**Domaine :** Business Intelligence, Data Warehouse, OLAP et Data
Mining\
**Algorithme de Data Mining :** K-Means\
**Langue des libellés métier :** Français

------------------------------------------------------------------------

*Ce README décrit le processus et les résultats connus du projet. Pour
une reproduction complète, conserver dans le dépôt les scripts de
génération, les fichiers sources nécessaires, les jobs Talend, les
scripts ou sauvegardes SQL, la solution SSAS, les rapports Power BI et
les exports WEKA, en respectant les droits de partage et la taille des
fichiers.*
