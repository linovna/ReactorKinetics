"""Test 3 – Échange réactivité <-> puissance via la régulation thermique (effet Doppler)

Ce test illustre la réponse du réacteur à une **variation de la demande en vapeur**.

Lorsqu'on augmente la demande de chaleur (puissance vapeur), le réacteur réagit automatiquement
grâce à un **mécanisme de rétroaction négative** basé sur la température et l'effet Doppler :

1. Une hausse de la demande entraîne une **augmentation de la chaleur extraite** → chute de température.
2. La baisse de température **réduit l’effet Doppler** (qui était négatif).
3. Moins d’effet Doppler = **augmentation de la réactivité** → augmentation de la puissance nucléaire.
4. Finalement, la température revient à sa valeur initiale, mais la puissance reste élevée.

Ce mécanisme permet au réacteur de s’adapter automatiquement à une variation de charge
sans nécessiter d’intervention sur les barres de contrôle.
"""

from reactor_classes.reactor import Reactor

# Création du cœur de réacteur
core = Reactor()

# Paramètres par défaut : contient les propriétés physiques du cœur (température, puissance, etc.)
core.set_default_params()

# Mise à l'équilibre initial (état stationnaire)
core.settle()

# Simulation de 30 secondes pour établir l'état initial
core.simulate(duration=30, time_step=0.1)

# Augmentation de la demande vapeur à 4000 MW
# Cela va extraire plus de chaleur, faire baisser la température du cœur
# → affaiblir l’effet Doppler → augmenter la réactivité → augmenter la puissance
core.set_demand(4000.0e6)

# Simulation de 5 minutes pour observer le retour à l’équilibre
core.simulate(duration=300, time_step=0.1)

# Tracé de la puissance demandée au cours du temps
core.plot_demand()

# Tracé global de l’évolution du cœur (puissance, température, réactivité, etc.)
core.plot_overview()
