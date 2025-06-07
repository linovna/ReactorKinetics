import numpy as np
import time as time
from collections import deque

from reactor_classes.reactor_constants import ReactorConstants
from reactor_classes.reactor_model import ReactorModel
from reactor_classes.reactor_state import ReactorState
from reactor_classes.reactor_monitoring import ReactorMonitoring

from numerical_methods.setup import setup_numerical_solver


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
        method (str) : nom de la méthode numérique à utiliser (par défaut 'Explicit_Euler').
    """

    def __init__(self, constants=None, method='Explicit_Euler'):
        # Initialisation des constantes si non spécifiées
        self.constants = constants or ReactorConstants()

        # Nombre de groupes de neutrons retardés
        self.nb_groups = constants.nb_groups

        # Modèle mathématique à utiliser
        self.model = ReactorModel(constants)

        # État initial du système (puissance, température, précurseurs, etc.)
        self.state = ReactorState(constants.nb_groups)

        # Monitoring pour enregistrer les données de simulation
        self.monitoring = ReactorMonitoring(self.state.nb_groups)

        # Initialisation à une puissance nulle (peut être modifiée ensuite)
        self.set_power(0.0)

        # Méthode de résolution : Euler explicite ou Runge-Kutta 4
        self.method = setup_numerical_solver(method, lambda vector: self.model.compute_state_derivatives(vector))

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

        ATTENTION : le tableau fourni doit avoir la même longueur que self.nb_groups
        """
        if len(precursors) != len(self.state.precursors):
            raise ValueError("Wrong vector length for set_precursors operation.")
        
        self.state.precursors = np.array(precursors)

    def set_default_params(self):
        """
        Charge des paramètres thermiques réalistes.

        Basé sur :
        - Température de 300°C,
        - Masse équivalente à 334.5 m³ d'eau,
        - Capacité thermique de l'eau à 4.1813 J/g/K,
        - α_T estimé à -2.5e-4,
        - Puissance demandée de 3500 MW thermiques,
        - Puissance de départ = demande (équilibre)
        """

        self.set_temperature(300.0)
        self.set_heat_capacity(334.5 * 1e6 * 4.1813)  # J/K
        self.set_alpha_t(-2.5e-4)
        self.set_demand(3500.0e6)
        self.set_power(3500.0e6)
        self.set_rho(0.0)

    # -------------------------------
    # Résolution numérique
    # -------------------------------

    def simulate(self, duration, time_step, log=True):
        """
        Fait évoluer le système pendant un temps donné (duration), 
        en enregistrant les données à intervalles réguliers.

        Args:
            duration (float): durée de simulation (en secondes)
            time_step (float): pas de temps utilisé pour la résolution numérique et l'enregistrement
                des valeurs négatives indiquent un enregistrement unique à la fin
            log (bool): active/désactive la journalisation
        """

        time_stop = self.state.get_t() + duration

        if time_step <= 0.0:
            time_step = time_stop  # un seul point à la fin

        while self.state.get_t() <= time_stop:

            if log:
                # Enregistrement de l'état actuel
                self.monitoring.append(self.state.vectorise())

            # Calcul du nouvel état avec la méthode numérique choisie
            new_state = self.method.solve(self.state.vectorise(),
                                          self.state.get_t() + time_step)

            # Chargement de ce nouvel état
            self.state.load_vector(new_state)

    def settle(self, duration=300, verbose=False):
        """
        Permet de faire tourner le réacteur à vide pendant un certain temps
        pour atteindre un régime permanent (sans journalisation).
        """
        self.simulate(duration, 0, log=False)
        self.state.zero_t()  # remise à zéro du temps

    def settle_dynamic(self, max_duration=500, time_step=0.1, window=10.0, tolerance=0.01):
        """
        Simule le réacteur jusqu'à ce que les variables clés soient stables :
        - puissance,
        - température,
        - concentrations de tous les groupes de précurseurs.
        
        Cette méthode ne semble pas être significativement plus rapide que settle(), plus de tests sont nécessaires.
        Elle permet néanmoins de trouver le temps de stabilisation optimal du réacteur en fonction de la précision souhaitée.

        Args:
            max_duration (float): durée max de la phase de stabilisation (en secondes).
            time_step (float): pas de temps (aussi utilisé comme time_step).
            window (float): taille de la fenêtre glissante pour la stabilité (en secondes).
            tolerance (float): tolérance relative (%).
            verbose (bool): affiche les diagnostics.
        """
        start_time = time.time()
        
        window_size = int(window / time_step)

        buffer_power = deque(maxlen=window_size)
        buffer_temp = deque(maxlen=window_size)
        buffer_precursors = [deque(maxlen=window_size) for _ in range(self.state.nb_groups)]

        t = 0.0
        while t < max_duration:
            self.simulate(duration=time_step, time_step=time_step)
            vect = self.state.vectorise()

            power = vect[1]
            temp = vect[3]
            heat_capacity = vect[6]

            buffer_power.append(power)
            if heat_capacity > 0:
                buffer_temp.append(temp)
            for i in range(self.state.nb_groups):
                buffer_precursors[i].append(vect[7 + i])

            t += time_step

            if len(buffer_power) == window_size:
                # Puissance et température
                var_power = np.ptp(buffer_power) / np.mean(buffer_power)
                var_temp = np.ptp(buffer_temp) / np.mean(buffer_temp) if heat_capacity > 0 else 0.0

                # Précurseurs
                precursor_vars = [
                    np.ptp(buf) / np.mean(buf) if np.mean(buf) > 0 else 0.0
                    for buf in buffer_precursors
                ]
                max_precursor_var = max(precursor_vars)
                
                if var_power < tolerance and var_temp < tolerance and max_precursor_var < tolerance:
                    elapsed = time.time() - start_time
                    print(f"✅ Système stabilisé après {t:.1f} s. Temps écoulé : {elapsed:.1f} s.")
                    break
        else:
            print(f"⚠️ Stabilisation non atteinte après {max_duration} s.")
        
        # Réinitialisation du temps et du monitoring à zéro pour la suite des simulations
        self.state.zero_t()
        self.monitoring = self.monitoring.__class__(self.state.nb_groups)
