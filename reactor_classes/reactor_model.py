import numpy as np

class ReactorModel:
    """
    Modèle de cinétique ponctuelle (de dimension 0) utilisant des opérations vectorielles via NumPy.

    Ce modèle calcule les dérivées temporelles des variables d'état du réacteur :
    puissance neutronique, réactivité, température, demande vapeur, etc.
    """

    def __init__(self, constants):
        """
        Initialise le modèle avec les constantes physiques.

        Args:
            constants (ReactorConstants): contient β_i, λ_i, temps de génération, etc.
        """
        self.constants = constants
        self.beta_groups = constants.beta_groups
        self.lambda_groups = constants.lambda_groups
        self.beta_tot = constants.beta_tot
        self.nb_groups = constants.nb_groups
        self.n_gen_time = constants.n_gen_time

    def compute_state_derivatives(self, vector):
        """
        Calcule les dérivées temporelles de toutes les variables d'état.
        Si heat_capacity <= 0, on ne calcule pas la variation de température et on ne modélise pas l'effet de rétroaction Doppler.

        Args:
            vector (np.ndarray): vecteur d'état [t, P, ρ, T, demande, α_T, C_th, C₁...Cₙ]

        Returns:
            np.ndarray: dérivées temporelles [1, dP/dt, dρ/dt, dT/dt, ..., dCₙ/dt]
        """

        # Extraction des paramètres d'état
        power = vector[1]          # Puissance instantanée (proportionnelle au flux neutronique)
        rho = vector[2]            # Réactivité instantanée
        temperature = vector[3]    # Température (non utilisée directement ici, mais gardée pour clarté)
        demand = vector[4]         # Puissance demandée (puissance de vapeur)
        alpha_t = vector[5]        # Coefficient de température de la réactivité (α_T)
        heat_capacity = vector[6]  # Capacité calorifique du système
        precursors = vector[7:]    # Concentrations des précurseurs de neutrons retardés (groupes β)

        # Dérivée temporelle triviale du temps
        dt_dt = 1.0

        # Calcul vectoriel du terme dP/dt
        dp_dt_prompt = ((rho - self.beta_tot) / self.n_gen_time) * power
        dp_dt_delayed = np.dot(self.lambda_groups, precursors)
        dp_dt = dp_dt_prompt + dp_dt_delayed

        # Variation de température : feedback thermique simple, désactivé si heat_capacity <= 0
        if heat_capacity <= 0:
            dtemp_dt = 0.0
        else:
            dtemp_dt = (power - demand) / heat_capacity

        # Variation de la réactivité liée à la température
        drho_dt = dtemp_dt * alpha_t

        # Les autres paramètres sont supposés constants dans le temps
        ddemand_dt = 0.0
        dalpha_t_dt = 0.0
        dheat_capacity_dt = 0.0

        # Équation vectorielle des précurseurs : dC/dt = β_i * P / Λ - λ_i * C_i
        dprecursor_dt = (self.beta_groups / self.n_gen_time) * power - self.lambda_groups * precursors

        # Construction du vecteur des dérivées
        return np.concatenate((
            np.array([dt_dt, dp_dt, drho_dt, dtemp_dt, ddemand_dt, dalpha_t_dt, dheat_capacity_dt]),
            dprecursor_dt
        ))
