import numpy as np

from data.physics_constants import BETA_GROUPS, LAMBDA_GROUPS, N_GEN_TIME_TEST

class ReactorConstants:
    """
    Conteneur des constantes physiques utilisées par le modèle de cinétique ponctuelle.

    Ce sont principalement les paramètres associés aux neutrons retardés :
    - les fractions β_i de neutrons retardés pour chaque groupe,
    - les constantes de désintégration λ_i associées à chaque groupe,
    - le temps de génération neutronique Λ.

    Ces constantes sont utilisées dans les équations différentielles décrivant
    l'évolution de la puissance du réacteur et des concentrations en précurseurs.
    
    Ces constantes sont valables pour tous les réacteurs nucléaires à fission thermique.
    """

    def __init__(self, beta_groups=BETA_GROUPS, lambda_groups=LAMBDA_GROUPS,
                 n_gen_time=N_GEN_TIME_TEST):
        """
        Initialise les constantes physiques, avec possibilité de les redéfinir.

        Args:
            beta_groups (list of float): fractions de neutrons retardés β_i
            lambda_groups (list of float): constantes de décroissance λ_i
            n_gen_time (float): temps moyen de génération des neutrons (Λ)
        """
        self.beta_groups = np.array(beta_groups, dtype=float)
        self.lambda_groups = np.array(lambda_groups, dtype=float)
        self.n_gen_time = float(n_gen_time)
        
        # β total = somme de toutes les fractions de neutrons retardés
        self.beta_tot = np.sum(self.beta_groups)

        # Nombre de groupes de retard = longueur des tableaux β ou λ
        self.nb_groups = len(self.lambda_groups)

        #print(f"Initialisation des constantes du réacteur terminée. β_total = {self.beta_tot*1e5} pcm")
