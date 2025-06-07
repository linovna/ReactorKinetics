import time as t

from reactor_classes.reactor import Reactor

# Paramètres du test
initial_power = 1e7     # Puissance de départ (en Watts)
target_rho = 40.2e-5    # Réactivité injectée
t_max = 300             # Durée max de simulation
time_step = 0.3         # Fréquence d'enregistrement

## ----------- Simulation du réacteur -----------

start_time = t.time()  # Enregistrement du temps de début

# Crée un réacteur et initialise sa puissance
reactor = Reactor()

# Configure le réacteur avec la puissance initiale et la réactivité cible
reactor.configure(power=initial_power, rho=0.0)

# Assure que le réacteur est en régime permanent avant de commencer la simulation
reactor.settle()  

reactor.configure(rho=target_rho)  # Injecte la réactivité positive

# Simule pendant t_max secondes
reactor.simulate(duration=t_max, time_step=time_step)

sim_duration = t.time() - start_time  # Durée de la simulation

## ----------- Recherche du temps de doublement -----------

# Données de la simulation
data = reactor.monitoring.to_numpy()
time = data["time"]
power = data["power"]

# Initialisation
target_power = 2*power[0]
saved_time = time[0]
doublings = 0
max_doublings = 5

# Boucle pour détecter les instants où la puissance double successivement
while doublings <= max_doublings:
    # Récupération des temps où la puissance est supérieure ou égale à la puissance cible, fonctionne grâce à numpy
    doubling_candidates = time[power >= target_power]
    
    # Si aucun doublement n'est détecté, on sort de la boucle
    if not len(doubling_candidates):
        break
    
    # On prend le premier instant où la puissance a doublé
    double_time = doubling_candidates[0]
    
    # Calcul du temps écoulé depuis le précédent doublement
    delta_t = double_time - saved_time
    
    # Affichage du temps de doublement pour la réactivité courante
    print(f"⏱ Temps de doublement mesuré pour ρ = {target_rho*1e5:.1f} pcm à t = {double_time:.1f} s : {delta_t:.3f} s")

    # Mise à jour des références pour le prochain cycle
    saved_time = double_time        # Nouveau point de départ temporel
    target_power *= 2               # Nouvelle puissance cible = double de la précédente
    doublings += 1                  # Incrément du nombre de doublements détectés

if doublings == 0:
    print("⚠️ La puissance n'a pas doublé dans le temps imparti.")

treat_time = t.time() - (start_time + sim_duration)  # Temps total de traitement

print(f"✅ Simulation terminée en {sim_duration:.2f} s")
print(f"⏳ Temps total de traitement : {treat_time:.2f} s")


### Methodologie :

# -> Instanciation du réacteur avec des parametres quelconques et sans prendre compte de l'effet Doppler

# -> Attente du régime permanent, pour atteindre des populations de précurseurs et une puissance stables

# -> Insertion d'une réactivité rho fixe donnée 

# -> Prise de plusieurs mesures du temps de doublement de la puissance
