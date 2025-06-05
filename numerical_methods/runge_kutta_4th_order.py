import numpy as np

class RK4:
    """
    Méthode de Runge-Kutta d'ordre 4 (RK4) pour l'intégration d'équations différentielles.

    Elle avance la solution par le schéma :

        y_{n+1} = y_n + (h/6) * (k1 + 2k2 + 2k3 + k4)

    où :
        - k1 = f(y_n)
        - k2 = f(y_n + h/2 * k1)
        - k3 = f(y_n + h/2 * k2)
        - k4 = f(y_n + h * k3)

    Ce schéma est d'ordre 4 : il offre une excellente précision pour un pas de temps donné.
    """

    def __init__(self, ddt, h=1e-3):
        """
        Initialise la méthode RK4.

        Args:
            ddt (function) : fonction retournant dy/dt à partir d'un vecteur d'état.
            h (float) : pas de temps.
        """
        self.ddt = ddt
        self.h = h

    def solve(self, state_vect, t_target):
        """
        Résout l'équation différentielle jusqu'à t_target en utilisant RK4.

        Args:
            state_vect (list ou np.ndarray) : vecteur d'état initial [t, y1, y2, ...].
            t_target (float) : instant final de l'intégration.

        Returns:
            np.ndarray : vecteur d'état final à t_target.
        """
        current_vect = np.array(state_vect, dtype=float)

        # Boucle d'intégration jusqu'à dépasser le temps cible
        while current_vect[0] <= t_target:
            # Calcul des 4 pentes intermédiaires
            k1 = np.array(self.ddt(current_vect))
            k2 = np.array(self.ddt(current_vect + self.h * k1 / 2))
            k3 = np.array(self.ddt(current_vect + self.h * k2 / 2))
            k4 = np.array(self.ddt(current_vect + self.h * k3))

            # Combinaison pondérée des pentes
            delta = (self.h / 6) * (k1 + 2*k2 + 2*k3 + k4)

            # Mise à jour de l'état
            current_vect += delta

        return current_vect