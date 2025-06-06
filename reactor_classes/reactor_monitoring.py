import numpy as np
import matplotlib.pyplot as plt

class ReactorMonitoring:
    def __init__(self, nb_groups):
        """
        Initialise les structures de données pour enregistrer l'évolution de l'état du réacteur
        pendant la simulation. Utilise des listes dynamiques pour permettre une accumulation
        continue sur plusieurs appels à `solve()`.

        Args:
            nb_groups (int): Nombre de groupes de précurseurs de neutrons retardés.
        """
        self.time = []              # Liste des instants de simulation (s)
        self.power = []             # Puissance neutronique (W)
        self.rho = []               # Réactivité instantanée
        self.temperature = []       # Température du cœur (°C)
        self.demand = []            # Demande de puissance (W)
        self.alpha_t = []           # Coefficient de réactivité thermique (pcm/°C)
        self.heat_capacity = []     # Capacité thermique du cœur (J/K)

        # Précurseurs : liste de nb_groups listes, chaque sous-liste contient l'évolution temporelle d'un groupe
        self.C = [[] for _ in range(nb_groups)]
        
    def append(self, state):
        """
        Ajoute un vecteur d'état du réacteur à l'historique.
        On utilise pas numpy car les array numPy sont de taille fixe, ce qui n'est pas adapté,
        à une simulation où l'on ne connaît pas à l'avance le nombre d'itérations car on peut la lancer,
        modifier des paramètres, puis la relancer, etc.

        Args:
            state (np.ndarray): Vecteur d'état complet à un instant t, au format :
                                [t, P, ρ, T, D, α_T, C_th, C₁, ..., Cₙ]
        """
        self.time.append(state[0])
        self.power.append(state[1])
        self.rho.append(state[2])
        self.temperature.append(state[3])
        self.demand.append(state[4])
        self.alpha_t.append(state[5])
        self.heat_capacity.append(state[6])
        for i in range(len(self.C)):
            self.C[i].append(state[7 + i])
            
    def to_numpy(self):
        """
        Convertit toutes les listes en tableaux NumPy pour faciliter l'analyse vectorielle.

        Returns:
            dict: Dictionnaire contenant les tableaux NumPy des variables physiques.
                'C' est un tableau 2D de forme (nb_groups, n_steps)
        """
        return {
            "time": np.array(self.time),
            "power": np.array(self.power),
            "rho": np.array(self.rho),
            "temperature": np.array(self.temperature),
            "demand": np.array(self.demand),
            "alpha_t": np.array(self.alpha_t),
            "heat_capacity": np.array(self.heat_capacity),
            "precursors": np.array(self.C)
        }
        
    def plot(self, varname, ylabel=None, ylog=False, title=None):
        """
        Trace une variable scalaire du réacteur en fonction du temps.

        Args:
            varname (str): nom de la variable à tracer ("power", "rho", etc.)
            ylabel (str): nom de l'axe Y (si différent du nom de variable)
            ylog (bool): affiche l'axe Y en échelle logarithmique
        """
        # Récupération des données
        data = self.to_numpy()
        values = data[varname]

        # Création de la figure
        plt.figure(figsize=(12, 9))
        plt.plot(data["time"], values, label=varname)
        plt.xlabel("Temps (s)")
        plt.ylabel(ylabel or varname)
        plt.title(f"Évolution de {ylabel or varname} dans le temps")
        
        # Échelle logarithmique si demandée
        plt.yscale('log' if ylog else 'linear')
        
        plt.legend()
        plt.grid()
        plt.tight_layout()
        plt.show()

    def plot_precursors(self):
        """
        Trace tous les groupes de précurseurs en fonction du temps (échelle log).
        """
        data = self.to_numpy()
        T = data["time"]
        C = data["precursors"]

        plt.figure(figsize=(10, 6))
        for i, c in enumerate(C):
            plt.semilogy(T, c, label=f"Groupe {i+1}")

        plt.xlabel("Temps (s)")
        plt.ylabel("Nombre de précurseurs")
        plt.title("Variation du nombre de précurseurs de neutrons retardés en fonction du temps (log)")
        plt.legend()
        plt.grid()
        plt.tight_layout()
        plt.show()