import numpy as np

class ExplicitEulerMethod:
    """Méthode d'Euler explicite avec opérations vectorielles via NumPy.
    
    Cette méthode progresse l'état du système avec un pas fixe `dt` en utilisant 
    l'approximation suivante :
        y_{n+1} = y_n + dt * (dy/dt)_n
        
    où :
        - y_n est le vecteur d'état au temps t_n,
        - (dy/dt)_n est le vecteur des dérivées évalué à y_n,
        - dt est le pas de temps.
    """

    def __init__(self, derivatives_func, dt=1e-3):
        """
        Args:
            derivatives_func : fonction qui calcule dy/dt à partir du vecteur d'état.
            dt : pas de temps.
        """
        self.derivatives_func = derivatives_func
        self.dt = dt

    def solve(self, state_vect, t_target):
        """
        Résout l'équation différentielle jusqu'à t_target.

        Args:
            state_vect (list ou ndarray): état initial [t, y1, y2, ...].
            t_target (float): instant final de l'intégration.

        Returns:
            np.ndarray: état final à t_target.
        """
        # Etat initial
        current_vect = np.array(state_vect, dtype=float)

        while current_vect[0] <= t_target:
            grad_vect = np.array(self.derivatives_func(current_vect), dtype=float)
            # Mise à jour de l'état par Euler explicite
            current_vect += self.dt * grad_vect

        return current_vect
