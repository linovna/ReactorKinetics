import matplotlib.pyplot as plt
from scipy.stats import pearsonr

from reactor_classes.reactor import Reactor

def run_doppler_feedback(core, time_step, duration):
    """
    Scénario du test 2 : rétroaction thermique + effet Doppler.
    """
    core.set_temperature(300.0)
    volume_cm3 = 334.5 * 1e6
    c_eau = 4.1813  # J/g/K
    core.set_heat_capacity(volume_cm3 * c_eau)
    core.set_alpha_t(-2.5e-4)
    core.set_demand(3500.0e6)
    core.set_power(3500.0e6)
    core.set_rho(0.0)
    core.settle()
    core.simulate(duration=30, time_step=time_step)
    core.add_rho(100e-5)
    core.simulate(duration=duration, time_step=time_step)
    
def run_demand_response(core, time_step, duration, demand_change):
    """
    Scénario du test 3 : variation de la demande vapeur.
    """
    core.set_default_params()
    core.settle()
    core.simulate(duration=30, time_step=time_step)
    core.add_demand(demand=demand_change)
    core.simulate(duration=duration, time_step=time_step)

def compare_methods(time_step=0.1, duration=250, demand_change=500e6, scenario="demand"):
    # Initialisation des deux réacteurs
    reactor_euler = Reactor(method='Explicit_Euler')
    reactor_rk4 = Reactor(method='RK4')

    # Scénario de test
    if scenario == "demand":
        run_demand_response(reactor_euler, time_step, duration, demand_change)
        run_demand_response(reactor_rk4, time_step, duration, demand_change)
    elif scenario == "doppler":
        run_doppler_feedback(reactor_euler, time_step, duration)
        run_doppler_feedback(reactor_rk4, time_step, duration)
    else:
        raise ValueError("Scénario inconnu. Utilise 'demand' ou 'doppler'.")

    # Récupération des données
    data_euler = reactor_euler.solver.monitoring.to_numpy()
    data_rk4 = reactor_rk4.solver.monitoring.to_numpy()

    # Récupération des temps
    T = data_euler["time"]

    def correlation_label(a, b):
        c, _ = pearsonr(a, b)
        return f"{c*100:.2f}%"

    fig, axs = plt.subplots(2, 2, figsize=(14, 9))

    # Réactivité
    axs[0, 0].plot(T, data_euler["rho"] * 1e5, label="Euler")
    axs[0, 0].plot(T, data_rk4["rho"] * 1e5, label="RK4", linestyle='--')
    axs[0, 0].set_title(f"Réactivité (corrélation : {correlation_label(data_euler['rho'], data_rk4['rho'])})")
    axs[0, 0].set_xlabel("Temps (s)")
    axs[0, 0].set_ylabel("ρ (pcm)")
    axs[0, 0].grid()
    axs[0, 0].legend()

    # Puissance
    axs[0, 1].semilogy(T, data_euler["power"] * 1e-6, label="Euler")
    axs[0, 1].semilogy(T, data_rk4["power"] * 1e-6, label="RK4", linestyle='--')
    axs[0, 1].set_title(f"Puissance neutronique (corrélation : {correlation_label(data_euler['power'], data_rk4['power'])})")
    axs[0, 1].set_xlabel("Temps (s)")
    axs[0, 1].set_ylabel("Puissance (MW)")
    axs[0, 1].grid()
    axs[0, 1].legend()

    # Température
    axs[1, 0].plot(T, data_euler["temperature"], label="Euler")
    axs[1, 0].plot(T, data_rk4["temperature"], label="RK4", linestyle='--')
    axs[1, 0].set_title(f"Température du cœur (corrélation : {correlation_label(data_euler['temperature'], data_rk4['temperature'])})")
    axs[1, 0].set_xlabel("Temps (s)")
    axs[1, 0].set_ylabel("Température (°C)")
    axs[1, 0].grid()
    axs[1, 0].legend()

    # Précurseurs
    for i in range(data_euler["precursors"].shape[0]):
        axs[1, 1].semilogy(T, data_euler["precursors"][i], label=f"Euler G{i+1}")
        axs[1, 1].semilogy(T, data_rk4["precursors"][i], label=f"RK4 G{i+1}", linestyle='--')
    axs[1, 1].set_title("Précurseurs de neutrons retardés")
    axs[1, 1].set_xlabel("Temps (s)")
    axs[1, 1].set_ylabel("Concentration")
    axs[1, 1].grid()
    axs[1, 1].legend(ncol=2, fontsize='small', loc='upper right')

    plt.tight_layout()
    plt.show()