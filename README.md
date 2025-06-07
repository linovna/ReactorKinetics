# 🚀 ReactorKinetics

**ReactorKinetics** est un simulateur pédagogique de la cinétique d’un réacteur nucléaire à l’aide des équations de Nordheim.

Le programme modélise l’évolution de la puissance neutronique, des concentrations en précurseurs de neutrons retardés, et intègre des effets thermiques comme le retour Doppler. Il s’appuie sur différentes méthodes numériques (Euler explicite, Runge-Kutta 4ᵉ ordre) pour l’intégration temporelle des équations différentielles.

Pour modéliser l'évolution de la température, on prend en compte la puissance du réacteur, la demande en vapeur du coeur représentant la chaleur évacuée à chaque instant et la capcité thermique de celui-ci.
L'effet Doppler dépend ensuite directement de la température du coeur.

## 📦 Installation

### Bibliothèques nécessaires

Installe les dépendances suivantes (via pip) :

```bash
pip install numpy matplotlib pandas scipy
```

Les bibliothèques suivantes font partie de la bibliothèque standard de Python et ne nécessitent pas d’installation :

- `collections`
- `time`

Assure-toi d’utiliser **Python 3.8 ou supérieur**.

## 🧠 Structure du projet

```markdown
.
├── reactor_classes/               # Modules principaux de simulation
│   ├── reactor_model.py           # Modèle mathématique (cinétique ponctuelle)
│   ├── reactor_constants.py       # Constantes physiques (groupes β et λ)
│   ├── reactor_state.py           # Représentation de l’état dynamique du cœur
│   ├── reactor_monitoring.py      # Enregistrement des données et visualisation
│   ├── reactor_solver.py          # Méthode d’intégration + logique de simulation
│   └── reactor.py                 # Classe principale Reactor (interface utilisateur)
│
├── numerical_methods/             # Méthodes numériques pour l'intégration
│   ├── setup.py                   # Choix de la méthode numérique
│   ├── euler_explicit.py          # Méthode d’Euler explicite
│   └── runge_kutta_4th_order.py   # Méthode de Runge-Kutta d’ordre 4
│
├── tools/                         # Fonctions utilitaires
│   ├── batch_doubling_tests.py    # Test groupé de doublement de puissance
│   ├── unit_doubling_test.py      # Test unitaire de doublement de puissance
│   ├── compare_methods.py         # Compare Euler et Runge-Kutta d'ordre 4
│   └── comparison_doubling.py     # Tracé et comparaison des résultats
|
├── data/                          # Informations externes
│   ├── doubling_tests.csv         # Résultats attendus pour le test de doublement
│   └── physics_constants.py       # Constantes physiques
|
├── saved_results/                 # Stockage des résultats des tests coûteux en calcul
│
├── test0_temps_doublement.py      # Simulation avec injection de réactivité sans effet thermique
├── test1_barre_controle.py        # Simulation avec feedback thermique (effet Doppler)
├── test2_nouvel_eq_thermique.py   # Simulation avec variation de demande vapeur
├── test3_nouvel_eq_puissance.py   # Calcul du temps de doublement de la puissance
├── test4_comparaison_Euler_RK4.py # Comparaison automatique avec valeurs de référence
├── TODO.md                        # Liste TODO
└── README.md                      # Ce fichier
```

## 🧪 Exemples de tests à lancer

### 🔹 Déplacement des barres de contrôle sans rétroaction thermique, effet Doppler désactivé

```bash
python test1_barre_controle
```

Injection de réactivité dans un cœur isotherme.
Permet d'atteindre un nouvel équilibre de puissance après réinsertion de la barre de controle et d'observer l'influence des précurseurs sur la puissance.

### 🔹 Addition de reactivité avec rétroaction thermique

```bash
python test2_nouvel_eq_thermique
```

Echange réactivité <-> température

Ajoute l’effet Doppler et permet d’étudier l’auto-stabilisation de la puissance après une augmentation de réactivité.
Contrairement au test 1, on ne réinsert pas la barre de controle : on utilise l'effet Doppler pour stabiliser la r€activité.

La puissance subit un pic momentané avant de revenir à sa valeur initiale tandis que la température augmente durablement.

Insertion de réactivité -> Pic de puissance et de température -> Stabilisation de la température à un nouvel équilibre et retour de la puissance à sa valeur initiale

### 🔹 Simulation avec hausse de demande en vapeur

```bash
python test3_nouvel_eq_puissance
```

Echange réactivité <-> puissance

Observe la réponse du réacteur à une demande vapeur variable (régulation par température).
Pour augmenter la puissance du réacteur, on commence par faire baisser sa température, ce qui diminue l'effet doppler et augmente la réactivité.
Finialement la température revient à sa valeur initiale tandis que la puissance augmente durablement.

Hausse de la demande en vapeur -> Plus de chaleur évacuée, chute de la température -> Effet Doppler affaibli -> Augmentation de la puissance

### 🔹 Temps de doublement de la puissance

```bash
python temps_doublement.py
```

Mesure le temps que met la puissance à doubler suite à une réactivité injectée.

### 🔹 Comparaison à des données de référence (CSV)

```bash
python batch_doubling_tests.py
```

Compare les temps de doublement mesurés à des valeurs attendues et affiche les erreurs.

## ⚙️ Méthodes numériques disponibles

Deux méthodes sont implémentées :

- **Euler explicite** (`ExplicitEulerMethod`) : méthode simple et rapide, mais peu adaptée aux systèmes raides.
- **Runge-Kutta d’ordre 4** (`RK4`) : méthode plus précise, adaptée aux systèmes raides et simulations longues.

Le choix se fait via le paramètre `method` lors de la création d’un objet `Reactor` :

```python
reactor = Reactor(method="RK4")
reactor = Reactor(method="Explicit_Euler")
```
