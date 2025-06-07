import time
from reactor_classes.reactor import Reactor


"""Test 1 - Déplacement des barres de contrôle sans rétroaction thermique, effet Doppler désactivé"""


# Création d'un réacteur avec les constantes par défaut et méthode d'intégration Euler
core = Reactor()

# Initialisation à une puissance donnée
core.configure(power=10e9)

# Mesurer le temps de calcul
start_time = time.time()

# Étape 1 : attendre un régime permanent et lancer la simulation
core.settle()
core.simulate(duration=30, time_step=0.1)

# Étape 2 : injection de réactivité positive
core.configure(rho=100e-5)
core.simulate(duration=70, time_step=0.1)

# Étape 3 : attendre un régime permanent
core.configure(rho=0.0)
core.simulate(duration=200, time_step=0.1)

# Étape 4 : injection de réactivité négative
core.configure(rho=-100e-5)
core.simulate(duration=100, time_step=0.1)

# Étape 5 : attendre un régime permanent
core.configure(rho=0.0)
core.simulate(duration=200, time_step=0.1)

# Mesurer le temps écoulé
sim_time = time.time()

# Tracé des résultats
core.plot_overview()

# Mesurer le temps d'affichage
plot_time = time.time()

# Affichage du temps de calcul
print(f"Temps de calcul : {sim_time - start_time:.2f} secondes")
print(f"Temps d'affichage : {plot_time - sim_time:.2f} secondes")
