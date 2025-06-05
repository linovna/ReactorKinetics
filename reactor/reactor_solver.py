import numpy as np

from reactor.reactor_constants import ReactorConstants
from reactor.reactor_model import ReactorModel
from reactor.reactor_state import ReactorState
from numerical_methods.builder import builder
from logger import Logger

class ReactorSolver:
    """
    Solveur de cinétique ponctuelle.

    Cette classe encapsule l'évolution du réacteur dans le temps :
    - elle initialise les paramètres physiques,
    - elle permet de configurer l'état initial,
    - elle applique une méthode numérique pour résoudre les équations différentielles du modèle.

    Args :
        constants (ReactorConstants, optional) : constantes physiques du modèle.
            Si aucune instance n'est fournie, une instance par défaut est créée.
        method (str) : nom de la méthode numérique à utiliser (par défaut 'F_Euler').
    """

    def __init__(self, constants=None, method='F_Euler'):
        # Initialisation des constantes si non spécifiées
        self.constants = constants or ReactorConstants()

        # Logger pour enregistrer les variables au cours du temps (à des fins de visualisation)
        self.logger = Logger()

        # Nombre de groupes de neutrons retardés
        self.ndg = constants.ndg

        # Modèle mathématique à utiliser
        self.model = ReactorModel(constants)

        # État initial du système (puissance, température, précurseurs, etc.)
        self.state = ReactorState(constants.ndg)

        # Initialisation à une puissance nulle (peut être modifiée ensuite)
        self.set_power(0.0)

        # Méthode de résolution : Euler explicite
        self.method = builder(method, lambda vector: self.model.d_by_dt(vector))

    # -------------------------------
    # Fonctions de configuration
    # -------------------------------

    def set_power(self, power):
        """Définit la puissance initiale du cœur (en Watts)"""
        self.state.power = power

    def set_rho(self, rho):
        """Définit la réactivité à l'instant courant (valeur absolue)"""
        self.state.rho = rho

    def add_rho(self, rho):
        """Ajoute une perturbation de réactivité à la valeur actuelle"""
        self.state.rho += rho

    def set_temperature(self, temperature):
        """Définit la température du cœur (approche isotherme)"""
        self.state.temperature = temperature

    def set_demand(self, demand):
        """Définit la puissance vapeur demandée (en Watts)"""
        self.state.demand = demand

    def add_demand(self, demand):
        """Ajoute une augmentation de la demande de puissance vapeur"""
        self.state.demand += demand

    def set_alpha_t(self, alpha_t):
        """Définit le coefficient de réactivité thermique (α_T)"""
        self.state.alpha_t = alpha_t

    def set_heat_capacity(self, heat_capacity):
        """Définit la capacité thermique du système (J/K)"""
        self.state.heat_capacity = heat_capacity

    def set_precursors(self, precursors):
        """
        Force de nouvelles valeurs pour les groupes de précurseurs.

        ATTENTION : le tableau fourni doit avoir la même longueur que self.ndg
        """
        if len(precursors) != len(self.state.precursors):
            raise ValueError("Wrong vector length for set_precursors operation.")
        
        self.state.precursors = np.array(precursors)

    def set_example_thermal_params(self):
        """
        Charge des paramètres thermiques réalistes (exemple pour Sizewell B).

        Basé sur :
        - Température de 300°C,
        - Masse équivalente à 334.5 m³ d'eau,
        - Capacité thermique de l'eau à 4.1813 J/g/K,
        - α_T estimé à -2.5e-4,
        - Puissance demandée de 3500 MW,
        - Puissance de départ = demande (équilibre)
        """

        self.set_temperature(300.0)
        self.set_heat_capacity(334.5 * 1E6 * 4.1813)  # J/K
        self.set_alpha_t(-2.5E-4)
        self.set_demand(3500.0E6)
        self.set_power(3500.0E6)
        self.set_rho(0.0)

    # -------------------------------
    # Résolution numérique
    # -------------------------------

    def solve(self, t_change, log_freq, log=True):
        """
        Fait évoluer le système pendant un temps donné (t_change), 
        en enregistrant les données à intervalles réguliers.

        Args:
            t_change (float): durée de simulation (en secondes)
            log_freq (float): intervalle de temps entre les enregistrements, 
                des valeurs négatives indiquent un enregistrement unique à la fin
            log (bool): active/désactive la journalisation
        """

        t_stop = self.state.get_t() + t_change

        if log_freq <= 0.0:
            log_freq = t_stop  # un seul point à la fin

        while self.state.get_t() <= t_stop:

            if log:
                # Journalisation des variables d'intérêt
                self.logger.log("power", self.state.get_t(), self.state.power)
                self.logger.log("rho", self.state.get_t(), self.state.rho)
                self.logger.log("temperature", self.state.get_t(), self.state.temperature)
                self.logger.log("demand", self.state.get_t(), self.state.demand)
                self.logger.log("alpha_t", self.state.get_t(), self.state.alpha_t)
                self.logger.log("heat_capacity", self.state.get_t(), self.state.heat_capacity)

                for i in range(self.ndg):
                    self.logger.log(f"precursor{i}", self.state.get_t(), self.state.precursors[i])

            # Calcul du nouvel état avec la méthode numérique choisie
            new_state = self.method.solve(self.state.vectorise(),
                                          self.state.get_t() + log_freq)

            # Chargement de ce nouvel état
            self.state.load_vector(new_state)

    def settle(self):
        """
        Permet de faire tourner le réacteur à vide pendant un certain temps
        pour atteindre un régime permanent (sans journalisation).
        """
        self.solve(300, 0, log=False)
        self.state.zero_t()  # remise à zéro du temps