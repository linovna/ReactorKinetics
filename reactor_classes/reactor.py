import matplotlib.pyplot as plt

from reactor_classes.reactor_solver import ReactorSolver
from reactor_classes.reactor_constants import ReactorConstants

class Reactor:
    """
    Classe de haut niveau représentant un réacteur nucléaire simulé.

    Cette classe encapsule :
    - la configuration du réacteur (constants, solveur, monitoring, visualisation),
    - l'interface simplifiée pour manipuler un solveur de cinétique (ReactorSolver),
    - les fonctions de visualisation des résultats.
    """

    def __init__(self, constants=None, method='Explicit_Euler'):
        """
        Initialise un réacteur avec les constantes et la méthode d'intégration souhaitée.

        Args:
            method (str): nom de la méthode d'intégration temporelle ('Explicit_Euler', 'RK4', etc.).
            constants (ReactorConstants, optional): constantes physiques utilisées pour la simulation.
        """
        self.constants = constants or ReactorConstants()     # Si aucune constante n'est fournie, utilise les valeurs par défaut
        self.solver = ReactorSolver(self.constants, method)  # Crée un solveur pour la cinétique du réacteur
        
    def __getattr__(self, name):
        """
        Redirige automatiquement les appels vers les méthodes ou attributs non définis ici vers le solveur.

        Permet d'appeler directement reactor.set_power(...) au lieu de reactor.solver.set_power(...).
        """
        return getattr(self.solver, name)
    
    def configure(self, power=None, rho=None, temperature=None, demand=None,
                  alpha_t=None, heat_capacity=None):
        """
        Met à jour l'état du réacteur à partir de paramètres fournis.

        Paramètres acceptés :
            - power (float)         : Puissance initiale du cœur (en Watts)
            - rho (float)           : Réactivité instantanée
            - temperature (float)   : Température du cœur (en °C)
            - demand (float)        : Demande vapeur en sortie (en Watts)
            - alpha_t (float)       : Coefficient de réactivité thermique (α_T, en 1/°C)
            - heat_capacity (float) : Capacité thermique du cœur (en J/K)

        Tout paramètre non spécifié est laissé inchangé.

        Exemple :
            reactor.configure(power=1e8, rho=10e-5)
        """
        if power is not None:
            self.solver.set_power(power)
        if rho is not None:
            self.solver.set_rho(rho)
        if temperature is not None:
            self.solver.set_temperature(temperature)
        if demand is not None:
            self.solver.set_demand(demand)
        if alpha_t is not None:
            self.solver.set_alpha_t(alpha_t)
        if heat_capacity is not None:
            self.solver.set_heat_capacity(heat_capacity)

    # ----------------------------
    # Méthodes de visualisation
    # ----------------------------

    def plot_power(self):
        """Trace la puissance neutronique en fonction du temps (échelle logarithmique)."""
        self.solver.monitoring.plot("power", ylabel="Puissance", ylog=True,
                                    title="Variation de la puissance du cœur en fonction du temps")
    def plot_rho(self):
        """Trace la réactivité du cœur en fonction du temps."""
        self.solver.monitoring.plot("rho", ylabel=r"$\rho$",
                                    title="Variation de la réactivité en fonction du temps")

    def plot_temperature(self):
        """Trace la température du cœur au cours du temps."""
        self.solver.monitoring.plot("temperature", ylabel="Temperature",
                                    title="Variation de la température du cœur en fonction du temps")

    def plot_demand(self):
        """Trace la puissance de vapeur demandée dans le temps."""
        self.solver.monitoring.plot("demand", ylabel="Steam Demand (J)",
                                    title="Variation de la demande de vapeur en fonction du temps")

    def plot_alpha_t(self):
        """Trace le coefficient de réactivité thermique α_T au cours du temps."""
        self.solver.monitoring.plot("alpha_t", ylabel=r"$\alpha_{T}$",
                                    title=r"Variation du coefficient de température $\alpha_{T}$ en fonction du temps")

    def plot_heat_capacity(self):
        """Trace la capacité thermique du système au cours du temps."""
        self.solver.monitoring.plot("heat_capacity", ylabel="Heat Capacity",
                                    title="Variation de la capacité thermique du corps en fonction du temps")

    def plot_precursors(self):
        """Trace les concentrations des groupes de précurseurs de neutrons retardés."""
        self.solver.monitoring.plot_precursors()

    def plot_overview(self):
        """
        Affiche quatre graphes dans une figure unique :
        - réactivité
        - puissance neutronique
        - température
        - concentrations des précurseurs

        Args:
            save_as (str, optional): nom de fichier pour sauvegarder l'image (sinon juste affichée).
        """
        data = self.solver.monitoring.to_numpy()
        
        fig, axs = plt.subplots(2, 2, figsize=(14, 9))

        # Réactivité
        axs[0, 0].plot(data["time"], data["rho"]*1e5, label="Réactivité")
        axs[0, 0].set_title("Réactivité dans le temps")
        axs[0, 0].set_xlabel("Temps (s)")
        axs[0, 0].set_ylabel("ρ (pcm)")
        axs[0, 0].grid()

        # Puissance (échelle log)
        axs[0, 1].semilogy(data["time"], data["power"]*1e-6, label="Puissance")
        axs[0, 1].set_title("Puissance neutronique (log)")
        axs[0, 1].set_xlabel("Temps (s)")
        axs[0, 1].set_ylabel("Puissance (MW)")
        axs[0, 1].grid()

        # Température
        axs[1, 0].plot(data["time"], data["temperature"], label="Température")
        axs[1, 0].set_title("Température du cœur")
        axs[1, 0].set_xlabel("Temps (s)")
        axs[1, 0].set_ylabel("Température (°C)")
        axs[1, 0].grid()

        # Précurseurs
        for i, c_i in enumerate(data["precursors"]):
            axs[1, 1].semilogy(data["time"], c_i, label=f"Groupe {i+1}")
        axs[1, 1].set_title("Nombre de précurseurs (log)")
        axs[1, 1].set_xlabel("Temps (s)")
        axs[1, 1].set_ylabel("Nombre de précurseurs")
        axs[1, 1].legend(loc='upper right')
        axs[1, 1].grid()

        plt.tight_layout()
            
        plt.show()