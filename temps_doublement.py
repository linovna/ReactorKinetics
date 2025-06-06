from reactor_classes.reactor import Reactor

# Paramètres du test
initial_power = 1E7  # Puissance de départ
target_rho = 183.4e-5   # Réactivité injectée
t_max = 500          # Durée max de simulation
time_step = 0.1       # Fréquence d’enregistrement

# Crée un réacteur et initialise sa puissance
reactor = Reactor()

# Configure le réacteur avec la puissance initiale et la réactivité cible
reactor.configure(power=initial_power, rho=0)

# Simule pendant t_max secondes
reactor.settle()  # Assure que le réacteur est en régime permanent avant de commencer la simulation

reactor.simulate(duration=30, time_step=time_step)

saved_power = reactor.solver.state.power
saved_time = reactor.solver.state.time
print(f"saved power : {saved_power}, saved time : {saved_time}")

reactor.configure(rho=target_rho)  # Injecte la réactivité positive

reactor.simulate(duration=t_max, time_step=time_step)

## Recherche du temps de doublement

# Données enregistrées
data = reactor.get_monitoring().to_numpy()
time = data["time"]
power = data["power"]

# Initialisation
target_power = power[0]
saved_time = time[0]

# Boucle pour trouver les temps de doublement successsifs
i = 0
doubling_times = time[power >= target_power]  # COMMENT CA FONCTIONNE
while len(doubling_times) != 0 and i < 5: # peut pas faire plus clean?
    double_time = doubling_times[0]
    print(f"⏱ Temps de doublement mesuré pour ρ = {target_rho*1e5:.0f} pcm : {double_time - saved_time} s")
    #print(f"target power : {target_power:.2f}, double time : {double_time}, saved time : {saved_time}")
    saved_time = double_time
    target_power *= 2
    doubling_times = time[power >= target_power]
    i += 1

if i == 0:
    print("⚠️ La puissance n’a pas doublé dans le temps imparti.")

# Tracé des résultats
# reactor.plot_overview()

### Methodologie :

# -> Instanciation du réacteur avec des parametres quelconques et sans prendre compte de l'effet Doppler

# -> Attente du régime permanent, pour atteindre des populations de précurseurs et une puissance stables

# -> Insertion d'une réactivité rho fixe donnée 

# -> Prise de plusieurs mesures du temps de doublement de la puissance