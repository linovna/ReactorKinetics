import matplotlib.pyplot as plt
from reactor_classes.reactor import Reactor
from scipy.stats import pearsonr
import numpy as np

def compare_methods(time_step=0.1, verbose=True):
    # Initialisation des deux réacteurs
    reactor_euler = Reactor(method='Explicit_Euler')
    reactor_rk4 = Reactor(method='RK4')

    # Scénario de test
    def run_sequence(reactor):
        reactor.configure(power=1E7)
        reactor.simulate(duration=120, time_step=time_step)
        reactor.configure(rho=1E-3)
        reactor.simulate(duration=60, time_step=time_step)
        reactor.configure(rho=-1E-3)
        reactor.simulate(duration=60, time_step=time_step)
        reactor.configure(rho=0.0)
        reactor.simulate(duration=60, time_step=time_step)

    run_sequence(reactor_euler)
    run_sequence(reactor_rk4)

    # Récupération des données
    data_euler = reactor_euler.solver.monitoring.to_numpy()
    data_rk4 = reactor_rk4.solver.monitoring.to_numpy()

    # Alignement sur la même base temporelle
    assert np.allclose(data_euler["time"], data_rk4["time"]), "Les timelines sont désynchronisées."
    T = data_euler["time"]

    def correlation_label(a, b, name):
        c, _ = pearsonr(a, b)
        if verbose:
            print(f"Corrélation {name} : {c*100:.4f}%")
        return c * 100

    # Affichage des figures
    plt.figure(figsize=(10, 6))
    plt.semilogy(T, data_euler["power"], label="Euler")
    plt.semilogy(T, data_rk4["power"], label="RK4", linestyle='--')
    plt.title(f"Puissance (corr: {correlation_label(data_euler['power'], data_rk4['power'], 'puissance'):.2f}%)")
    plt.xlabel("Temps (s)")
    plt.ylabel("Puissance")
    plt.legend()
    plt.grid()
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(10, 6))
    plt.plot(T, data_euler["rho"] * 1E5, label="Euler (pcm)")
    plt.plot(T, data_rk4["rho"] * 1E5, label="RK4 (pcm)", linestyle='--')
    plt.title(f"Réactivité (corr: {correlation_label(data_euler['rho'], data_rk4['rho'], 'rho'):.2f}%)")
    plt.xlabel("Temps (s)")
    plt.ylabel("Réactivité (pcm)")
    plt.legend()
    plt.grid()
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(10, 6))
    plt.plot(T, data_euler["temperature"], label="Euler")
    plt.plot(T, data_rk4["temperature"], label="RK4", linestyle='--')
    plt.title(f"Température (corr: {correlation_label(data_euler['temperature'], data_rk4['temperature'], 'température'):.2f}%)")
    plt.xlabel("Temps (s)")
    plt.ylabel("Température (°C)")
    plt.legend()
    plt.grid()
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(12, 7))
    for i in range(data_euler["precursors"].shape[0]):
        plt.semilogy(T, data_euler["precursors"][i], label=f"Euler G{i+1}")
        plt.semilogy(T, data_rk4["precursors"][i], label=f"RK4 G{i+1}", linestyle='--')
        correlation_label(data_euler["precursors"][i], data_rk4["precursors"][i], f"précurseurs G{i+1}")
    plt.xlabel("Temps (s)")
    plt.ylabel("Concentration des précurseurs")
    plt.title("Comparaison des groupes de précurseurs")
    plt.legend()
    plt.grid()
    plt.tight_layout()
    plt.show()

# Utilisation
compare_methods()
