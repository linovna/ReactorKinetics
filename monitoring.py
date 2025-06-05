class Monitoring:
    def __init__(self, T, P, rho, Temp, demand, alpha_T, Cth, C):
        """Initialisation des vecteurs pour stocker les résultats de la simulation à chaque pas de temps.

        Args:
            T (ndarray): Vecteur temps.
            P (ndarray): Vecteur puissance (W).
            rho (ndarray): Vecteur réactivité instantanée.
            Temp (ndarray): Vecteur température du cœur (°C).
            demand (ndarray): Vecteur puissance vapeur demandée.
            alpha_T (float): Coefficient de réactivité thermique.
            Cth (float): Capacité thermique.
            C (ndarray): Vecteur concentrations des groupes de précurseurs. Chaque pas de temps est un vecteur de taille `ndg` stockant les concentrations des précurseurs.
        """
        self.time = T             # Temps (s)
        self.power = P            # Puissance (W)
        self.rho = rho            # Réactivité instantanée
        self.temperature = Temp   # Température du cœur (°C)
        self.demand = demand      # Puissance vapeur demandée
        self.alpha_T = alpha_T    # Coeff de réactivité thermique
        self.heat_capacity = Cth  # Capacité thermique
        self.C = C                # Concentrations des groupes de précurseurs
