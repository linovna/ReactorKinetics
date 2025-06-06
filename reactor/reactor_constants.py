import numpy as np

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

    # Liste des fractions de fission β_i (rapport entre les neutrons retardés et la totalité)
    BETA_GROUPS = [0.000215,  # Groupe 1
                   0.001424,  # Groupe 2
                   0.001274,  # Groupe 3
                   0.002568,  # Groupe 4
                   0.000748,  # Groupe 5
                   0.000273]  # Groupe 6

    # Liste des constantes de désintégration λ_i (en s⁻¹) pour chaque groupe de précurseurs
    LAMBDA_GROUPS = [0.0124,  # Groupe 1
                     0.0305,  # Groupe 2
                     0.111,   # Groupe 3
                     0.301,   # Groupe 4
                     1.14,    # Groupe 5
                     3.01]    # Groupe 6

    # Temps moyen de génération des neutrons (Λ), typiquement ~10⁻³ secondes pour un réacteur rapide
    N_GEN_TIME = 1E-3

    def __init__(self, beta_groups=BETA_GROUPS, lambda_groups=LAMBDA_GROUPS,
                 n_gen_time=N_GEN_TIME):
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
