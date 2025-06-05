import matplotlib.pyplot as plt
import numpy as np

from reactor.reactor_solver import ReactorSolver
from reactor.reactor_constants import ReactorConstants
from visualizer import Visualizer

class Reactor:
    """
    Classe de haut niveau représentant un réacteur nucléaire simulé.

    Cette classe encapsule :
    - la configuration du réacteur (constants, solveur, logger, visualisation),
    - l'interface simplifiée pour manipuler un solveur de cinétique (ReactorSolver),
    - les fonctions de visualisation des résultats.
    """

    def __init__(self, method='F_Euler', constants=None):
        """
        Initialise un réacteur avec les constantes et la méthode d'intégration souhaitée.

        Args:
            method (str): nom de la méthode d'intégration temporelle ('F_Euler', 'RK4', etc.).
            constants (ReactorConstants, optional): constantes physiques utilisées pour la simulation.
        """
        self.constants = constants or ReactorConstants()  # Si aucune constante n'est fournie, utilise les valeurs par défaut
        self.solver = ReactorSolver(self.constants, method)  # Crée un solveur pour la cinétique du réacteur
        self.logger = self.solver.logger  # Récupère le logger interne du solveur
        self.visualizer = Visualizer(self.logger, self.constants.ndg)  # Initialise un visualiseur des résultats
        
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
            reactor.configure(power=1e8, rho=1e-3)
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
        self.logger.plot(["power"], xlabel="Time(s)", ylabel="Power", ylog=True,
                         title="Variation de la puissance du cœur en fonction du temps")

    def plot_rho(self):
        """Trace la réactivité du cœur en fonction du temps."""
        self.logger.plot(["rho"], xlabel="Time(s)", ylabel=r"$\rho$",
                         title="Variation de la réactivité en fonction du temps")

    def plot_temperature(self):
        """Trace la température du cœur au cours du temps."""
        self.logger.plot(["temperature"], xlabel="Time(s)", ylabel="Temperature",
                         title="Variation de la température du cœur en fonction du temps")

    def plot_demand(self):
        """Trace la puissance de vapeur demandée dans le temps."""
        self.logger.plot(["demand"], xlabel="Time(s)", ylabel="Steam Demand (J)",
                         title="Variation de la demande de vapeur en fonction du temps")

    def plot_alpha_t(self):
        """Trace le coefficient de réactivité thermique α_T au cours du temps."""
        self.logger.plot(["alpha_t"], xlabel="Time(s)", ylabel=r"$\alpha_{T}$",
                         title=r"Variation du coefficient de température $\alpha_{T}$ en fonction du temps")

    def plot_heat_capacity(self):
        """Trace la capacité thermique du système au cours du temps."""
        self.logger.plot(["heat_capacity"], xlabel="Time(s)", ylabel="Heat Capacity",
                         title="Variation de la capacité thermique du corps en fonction du temps")

    def plot_precursors(self):
        """Trace les concentrations des groupes de précurseurs de neutrons retardés."""
        self.logger.plot([f"precursor{i}" for i in range(self.ndg)],
                         xlabel="Time(s)", ylabel="Number in Group", ylog=True,
                         title="Variation du nombre de précurseurs de neutrons retardés en fonction du temps")

    def plot_all(self, save_as=None):
        """
        Affiche quatre graphes dans une figure unique :
        - réactivité
        - puissance neutronique
        - température
        - concentrations des précurseurs

        Args:
            save_as (str, optional): nom de fichier pour sauvegarder l'image (sinon juste affichée).
        """
        fig, axs = plt.subplots(2, 2, figsize=(14, 10))

        # Réactivité
        t_rho = np.asarray(self.logger.data["rho"][0])
        rho = np.asarray(self.logger.data["rho"][1])
        axs[0, 0].plot(t_rho, rho, label="Réactivité")
        axs[0, 0].set_title("Réactivité dans le temps")
        axs[0, 0].set_xlabel("Temps (s)")
        axs[0, 0].set_ylabel("ρ")
        axs[0, 0].grid()

        # Puissance (échelle log)
        t_power = np.asarray(self.logger.data["power"][0])
        power = np.asarray(self.logger.data["power"][1])
        axs[0, 1].semilogy(t_power, power, label="Puissance")
        axs[0, 1].set_title("Puissance neutronique (log)")
        axs[0, 1].set_xlabel("Temps (s)")
        axs[0, 1].set_ylabel("Puissance")
        axs[0, 1].grid()

        # Température
        t_temp = np.asarray(self.logger.data["temperature"][0])
        temp = np.asarray(self.logger.data["temperature"][1])
        axs[1, 0].plot(t_temp, temp, label="Température")
        axs[1, 0].set_title("Température du cœur")
        axs[1, 0].set_xlabel("Temps (s)")
        axs[1, 0].set_ylabel("Température (°C)")
        axs[1, 0].grid()

        # Précurseurs
        for i in range(self.ndg):
            t_c = np.asarray(self.logger.data[f"precursor{i}"][0])
            c_i = np.asarray(self.logger.data[f"precursor{i}"][1])
            axs[1, 1].semilogy(t_c, c_i, label=f"Groupe {i+1}")
        axs[1, 1].set_title("Concentrations des précurseurs (log)")
        axs[1, 1].set_xlabel("Temps (s)")
        axs[1, 1].set_ylabel("Concentration")
        axs[1, 1].legend()
        axs[1, 1].grid()

        plt.tight_layout()

        # Sauvegarde si un nom de fichier est donné
        if save_as is not None:
            plt.savefig(save_as, dpi=300)
        plt.show()
