import matplotlib.pyplot as plt
from scipy.stats import pearsonr
import numpy as np

from reactor_classes.reactor import Reactor

def compare_methods(time_step=0.1, duration=250, demand_change=500e6):
    # Initialisation des deux réacteurs
    reactor_euler = Reactor(method='Explicit_Euler')
    reactor_rk4 = Reactor(method='RK4')

    # Scénario de test
    def run_sequence(core):
        core.set_default_params()
        core.settle()  # Mise en régime permanent
        core.simulate(duration=30, time_step=time_step)
        core.add_demand(demand=demand_change)
        core.simulate(duration=duration, time_step=time_step)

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
        return c * 100

    fig, axs = plt.subplots(2, 2, figsize=(14, 10))

    # Puissance (échelle log)
    axs[0, 0].semilogy(T, data_euler["power"], label="Euler")
    axs[0, 0].semilogy(T, data_rk4["power"], label="RK4", linestyle='--')
    axs[0, 0].set_title(f"Puissance (corr: {correlation_label(data_euler['power'], data_rk4['power'], 'puissance'):.3f}%)")
    axs[0, 0].set_xlabel("Temps (s)")
    axs[0, 0].set_ylabel("Puissance")
    axs[0, 0].legend()
    axs[0, 0].grid()

    # Réactivité
    axs[0, 1].plot(T, data_euler["rho"] * 1e5, label="Euler (pcm)")
    axs[0, 1].plot(T, data_rk4["rho"] * 1e5, label="RK4 (pcm)", linestyle='--')
    axs[0, 1].set_title(f"Réactivité (corr: {correlation_label(data_euler['rho'], data_rk4['rho'], 'rho'):.3f}%)")
    axs[0, 1].set_xlabel("Temps (s)")
    axs[0, 1].set_ylabel("Réactivité (pcm)")
    axs[0, 1].legend()
    axs[0, 1].grid()

    # Température
    axs[1, 0].plot(T, data_euler["temperature"], label="Euler")
    axs[1, 0].plot(T, data_rk4["temperature"], label="RK4", linestyle='--')
    axs[1, 0].set_title(f"Température (corr: {correlation_label(data_euler['temperature'], data_rk4['temperature'], 'température'):.3f}%)")
    axs[1, 0].set_xlabel("Temps (s)")
    axs[1, 0].set_ylabel("Température (°C)")
    axs[1, 0].legend()
    axs[1, 0].grid()

    # Précurseurs
    for i in range(data_euler["precursors"].shape[0]):
        axs[1, 1].semilogy(T, data_euler["precursors"][i], label=f"Euler G{i+1}")
        axs[1, 1].semilogy(T, data_rk4["precursors"][i], label=f"RK4 G{i+1}", linestyle='--')
        correlation_label(data_euler["precursors"][i], data_rk4["precursors"][i], f"précurseurs G{i+1}")
    axs[1, 1].set_title("Comparaison des groupes de précurseurs")
    axs[1, 1].set_xlabel("Temps (s)")
    axs[1, 1].set_ylabel("Concentration")
    axs[1, 1].legend(loc='upper right')
    axs[1, 1].grid()

    plt.tight_layout()
    plt.show()