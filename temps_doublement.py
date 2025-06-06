from reactor.reactor import Reactor
import numpy as np

# Paramètres du test
initial_power = 1E7  # Puissance de départ
target_rho = 100e-5   # Réactivité injectée
t_max = 400          # Durée max de simulation
time_step = 0.1       # Fréquence d’enregistrement

# Crée un réacteur et initialise sa puissance
reactor = Reactor()

# Configure le réacteur avec la puissance initiale et la réactivité cible
reactor.configure(power=initial_power, rho=target_rho)

# Simule pendant t_max secondes
reactor.simulate(duration=t_max, time_step=time_step)

# Données enregistrées
data = reactor.get_monitoring().to_numpy()
time = data["time"]
power = data["power"]

# Recherche du temps de doublement
p0 = initial_power
p2 = p0 * 2

# Trouve le premier instant où la puissance atteint ou dépasse 2 * P0
doubling_times = time[power >= p2]
if len(doubling_times) == 0:
    print("⚠️ La puissance n’a pas doublé dans le temps imparti.")
else:
    td = doubling_times[0]
    print(f"⏱ Temps de doublement mesuré pour ρ = {target_rho} : {td:.2f} s")

# Tracé des résultats
reactor.plot_all()
