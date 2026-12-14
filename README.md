# ReactorKinetics

**ReactorKinetics** est un simulateur pédagogique de la cinétique d'un réacteur nucléaire à l'aide des équations de Nordheim.

Le programme modélise l'évolution de la puissance neutronique, des concentrations en précurseurs de neutrons retardés, et intègre des effets thermiques comme le retour Doppler. Il s'appuie sur différentes méthodes numériques (Euler explicite, Runge-Kutta 4ᵉ ordre) pour l'intégration temporelle des équations différentielles.

Pour modéliser l'évolution de la température, on prend en compte la puissance du réacteur, la demande en vapeur du coeur représentant la chaleur évacuée à chaque instant et la capacité thermique de celui-ci.
L'effet Doppler dépend ensuite directement de la température du coeur.

## Installation

Python 3.8 ou supérieur, puis :

```bash
pip install -r requirements.txt
```

## Structure du projet

```text
.
├── reactor_classes/               # Modules principaux de simulation
│   ├── reactor_model.py           # Modèle mathématique (cinétique ponctuelle)
│   ├── reactor_constants.py       # Constantes physiques (groupes β et λ)
│   ├── reactor_state.py           # État dynamique du cœur
│   ├── reactor_monitoring.py      # Enregistrement des données et visualisation
│   ├── reactor_solver.py          # Intégration temporelle et logique de simulation
│   └── reactor.py                 # Classe principale Reactor (interface utilisateur)
│
├── numerical_methods/             # Méthodes numériques d'intégration
│   ├── setup.py                   # Choix de la méthode numérique
│   ├── euler_explicit.py          # Euler explicite
│   └── runge_kutta_4th_order.py   # Runge-Kutta d'ordre 4
│
├── tools/                         # Fonctions utilitaires
│   ├── unit_doubling_test.py      # Temps de doublement pour une réactivité donnée
│   ├── batch_doubling_tests.py    # Temps de doublement pour toutes les réactivités du CSV
│   ├── comparison_doubling.py     # Tracé et comparaison aux valeurs de référence
│   └── compare_methods.py         # Comparaison Euler / Runge-Kutta 4
│
├── data/                          # Données externes
│   ├── doubling_tests.csv         # Temps de doublement de référence (132 réactivités)
│   └── physics_constants.py       # Constantes physiques
│
├── scenarios/                     # Scénarios de simulation à lancer
├── saved_results/                 # Résultats des calculs longs et figures
└── requirements.txt
```

## Scénarios

Les scénarios se lancent depuis la racine du dépôt, comme modules Python. Ce sont des
simulations commentées qui affichent leurs courbes, pas des tests automatiques.

### Scénario 0 : temps de doublement et comparaison aux données de référence

```bash
python -m scenarios.scenario0_temps_doublement
```

Injecte une réactivité fixe dans un réacteur en régime permanent, sans effet Doppler, et mesure
le temps que met la puissance à doubler. Le scénario compare ensuite les temps obtenus pour les
132 réactivités de `data/doubling_tests.csv` aux valeurs de référence du dossier d'essais
physiques d'EDF. Par défaut, il charge les résultats déjà calculés dans `saved_results/` ; le
calcul complet, commenté dans le script, prend 20 à 30 minutes.

**Résultat** : la simulation donne des temps de doublement plus courts que la référence, de 2,0
à 4,9 % (4,4 % en moyenne), pour des réactivités de 8,9 à 346,4 pcm.

### Scénario 1 : déplacement des barres de contrôle, sans rétroaction thermique

```bash
python -m scenarios.scenario1_barre_controle
```

Injection de réactivité dans un cœur isotherme, effet Doppler désactivé. Permet d'atteindre un
nouvel équilibre de puissance après réinsertion de la barre de contrôle et d'observer
l'influence des précurseurs sur la puissance.

### Scénario 2 : ajout de réactivité avec rétroaction thermique

```bash
python -m scenarios.scenario2_nouvel_eq_thermique
```

Échange réactivité ↔ température. Ajoute l'effet Doppler et permet d'étudier
l'auto-stabilisation de la puissance après une augmentation de réactivité. Contrairement au
scénario 1, on ne réinsère pas la barre de contrôle : l'effet Doppler stabilise la réactivité.

La puissance subit un pic momentané avant de revenir à sa valeur initiale, tandis que la
température augmente durablement.

Insertion de réactivité → pic de puissance et de température → stabilisation de la température
à un nouvel équilibre et retour de la puissance à sa valeur initiale.

### Scénario 3 : hausse de la demande en vapeur

```bash
python -m scenarios.scenario3_nouvel_eq_puissance
```

Échange réactivité ↔ puissance. Observe la réponse du réacteur à une demande en vapeur variable.
Pour augmenter la puissance du réacteur, on commence par faire baisser sa température, ce qui
diminue l'effet Doppler et augmente la réactivité. Finalement, la température revient à sa
valeur initiale tandis que la puissance augmente durablement.

Hausse de la demande en vapeur → plus de chaleur évacuée, chute de la température → effet
Doppler affaibli → augmentation de la puissance.

### Scénario 4 : comparaison Euler explicite / Runge-Kutta 4

```bash
python -m scenarios.scenario4_comparaison_Euler_RK4
```

Simule le même transitoire avec les deux méthodes et compare les courbes.

## Méthodes numériques

Deux méthodes explicites sont implémentées :

- **Euler explicite** (`ExplicitEulerMethod`) : ordre 1, une évaluation par pas ; simple et
  rapide, mais demande un petit pas de temps pour rester précise et stable.
- **Runge-Kutta d'ordre 4** (`RK4`) : ordre 4, quatre évaluations par pas ; bien plus précise à
  pas égal. Comme toute méthode explicite, elle n'est pas adaptée aux systèmes raides, qui
  demandent une méthode implicite.

Sur ce modèle, avec les pas de temps utilisés, les deux méthodes donnent des résultats très
proches (scénario 4) : Euler explicite suffit, et le surcoût de Runge-Kutta 4 n'est pas justifié.

Le choix se fait via le paramètre `method` lors de la création d'un objet `Reactor` :

```python
reactor = Reactor(method="RK4")
reactor = Reactor(method="Explicit_Euler")
```
