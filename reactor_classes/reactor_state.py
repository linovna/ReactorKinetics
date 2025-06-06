import numpy as np

class ReactorState:
    """
    Représente l'état dynamique du système à un instant donné.

    Cette classe sert à :
    - stocker toutes les variables physiques pertinentes (puissance, ρ, T, etc.),
    - convertir cet état en vecteur pour les solveurs numériques (et inversement),
    - manipuler le temps d'évolution.

    Utilise des `np.ndarray` pour les vecteurs de précurseurs et pour les échanges avec les solveurs.
    """

    def __init__(self, nb_groups):
        """
        Initialise les variables d'état à des valeurs par défaut.

        Args:
            nb_groups (int): nombre de groupes de neutrons retardés
        """
        self.nb_groups = nb_groups

        # -----------------------
        # Variables physiques
        # -----------------------

        self.power = 0.0              # puissance neutronique (W)
        self.rho = 0.0                # réactivité instantanée
        self.temperature = 0.0        # température du cœur (°C)
        self.demand = 0.0             # puissance de vapeur demandée (W)
        self.alpha_t = 0.0            # coefficient de réactivité thermique, utilisé pour modéliser l'effet Doppler (α_T)
        self.heat_capacity = 0.0      # capacité thermique du système (J/K)

        # Vecteur des concentrations de précurseurs (sous forme de np.ndarray)
        self.precursors = np.zeros(nb_groups)

        # Temps d'évolution (s)
        self.time = 0.0

        # Taille totale du vecteur d'état utilisé pour les solveurs
        self.vectorLen = 7 + nb_groups

    def vectorise(self):
        """
        Regroupe l'état complet du système sous forme d'un vecteur NumPy.

        Returns:
            np.ndarray : vecteur d'état de taille nb_groups + 7
                         [t, P, ρ, T, D, α_T, C_th, C₁, ..., Cₙ]
        """
        return np.concatenate((
            np.array([
                self.time,
                self.power,
                self.rho,
                self.temperature,
                self.demand,
                self.alpha_t,
                self.heat_capacity
            ]),
            self.precursors
        ))

    def load_vector(self, vector):
        """
        Recharge l'état du système à partir d'un vecteur NumPy.

        Args:
            vector (np.ndarray): vecteur d'état à importer

        Raises:
            ValueError : si la taille du vecteur ne correspond pas à celle attendue
        """
        if len(vector) != self.vectorLen:
            raise ValueError("Wrong vector length for vector load operation.")

        self.time = vector[0]
        self.power = vector[1]
        self.rho = vector[2]
        self.temperature = vector[3]
        self.demand = vector[4]
        self.alpha_t = vector[5]
        self.heat_capacity = vector[6]
        self.precursors = vector[7:]  # reste du tableau = C₁ à Cₙ

    def get_t(self):
        """Retourne le temps courant de la simulation."""
        return self.time

    def zero_t(self):
        """Réinitialise le temps à zéro (utile après une phase de stabilisation)."""
        self.time = 0.0
