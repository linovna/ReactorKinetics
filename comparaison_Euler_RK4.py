import matplotlib.pyplot as plt
from reactor.reactor import Reactor

reactor_euler = Reactor(method='Explicit_Euler')
reactor_rk4 = Reactor(method='RK4')

# Réacteur avec Euler
reactor_euler.configure(power=1E7)
reactor_euler.simulate(duration=120, time_step=0.1)
reactor_euler.configure(rho=1E-3)
reactor_euler.simulate(duration=60, time_step=0.1)
reactor_euler.configure(rho=-1E-3)
reactor_euler.simulate(duration=60, time_step=0.1)
reactor_euler.configure(rho=0.0)
reactor_euler.simulate(duration=60, time_step=0.1)

# Réacteur avec RK4
reactor_rk4.configure(power=1E7)
reactor_rk4.simulate(duration=120, time_step=0.1)
reactor_rk4.configure(rho=1E-3)
reactor_rk4.simulate(duration=60, time_step=0.1)
reactor_rk4.configure(rho=-1E-3)
reactor_rk4.simulate(duration=60, time_step=0.1)
reactor_rk4.configure(rho=0.0)
reactor_rk4.simulate(duration=60, time_step=0.1)


data_euler = reactor_euler.solver.monitoring.to_numpy()
data_rk4 = reactor_rk4.solver.monitoring.to_numpy()

# Tracé de la puissance pour les deux méthodes
plt.figure(figsize=(10, 6))
plt.semilogy(data_euler["time"], data_euler["power"], label="Euler")
plt.semilogy(data_rk4["time"], data_rk4["power"], label="RK4", linestyle='--')
plt.xlabel("Temps (s)")
plt.ylabel("Puissance")
plt.title("Comparaison de la puissance - Euler vs RK4")
plt.legend()
plt.grid()
plt.tight_layout()
plt.show()

# Tracé de la réactivité pour les deux méthodes
plt.figure(figsize=(10, 6))
plt.plot(data_euler["time"], data_euler["rho"] * 1E5, label="Euler (pcm)")
plt.plot(data_rk4["time"], data_rk4["rho"] * 1E5, label="RK4 (pcm)", linestyle='--')
plt.xlabel("Temps (s)")
plt.ylabel("Réactivité (pcm)")
plt.title("Comparaison de la réactivité - Euler vs RK4")
plt.legend()
plt.grid()
plt.tight_layout()
plt.show()

# Tracé de la température pour les deux méthodes
plt.figure(figsize=(10, 6))
plt.plot(data_euler["time"], data_euler["temperature"], label="Euler")
plt.plot(data_rk4["time"], data_rk4["temperature"], label="RK4", linestyle='--')
plt.xlabel("Temps (s)")
plt.ylabel("Température (°C)")
plt.title("Comparaison de la température - Euler vs RK4")
plt.legend()
plt.grid()
plt.tight_layout()
plt.show()

# Tracé des précurseurs pour les deux méthodes
plt.figure(figsize=(10, 6))
for i in range(data_euler["precursors"].shape[0]):
    plt.semilogy(data_euler["time"], data_euler["precursors"][i], label=f"Euler Groupe {i+1}")
    plt.semilogy(data_rk4["time"], data_rk4["precursors"][i], label=f"RK4 Groupe {i+1}", linestyle='--')
plt.xlabel("Temps (s)")
plt.ylabel("Concentration des précurseurs")
plt.title("Comparaison des précurseurs - Euler vs RK4")
plt.legend()
plt.grid()
plt.tight_layout()
plt.show()





