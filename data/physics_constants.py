# Valeurs récupérées dans le dossier spécifique d'essais physiques de la Centrale Nucléaire de Cruas-Meysse (EDF)
# Informations généreusement fournies par Franck LECAMUS (Ingénieur à la direction technique du Département Physique des Réacteurs de EDF) lors de notre interview.

# Liste des fractions de fission β_i (rapport entre les neutrons retardés et la totalité)
BETA_GROUPS = [0.000167,  # Groupe 1
               0.001208,  # Groupe 2
               0.001090,  # Groupe 3
               0.002245,  # Groupe 4
               0.000795,  # Groupe 5
               0.000271]  # Groupe 6

# Liste des constantes de désintégration λ_i (en s⁻¹) pour chaque groupe de précurseurs
LAMBDA_GROUPS = [0.0126,  # Groupe 1
                 0.0308,  # Groupe 2
                 0.1176,  # Groupe 3
                 0.3156,  # Groupe 4
                 1.2476,  # Groupe 5
                 3.2935]  # Groupe 6

# Temps moyen de génération des neutrons (Λ)

# -> Valeur donnée par EDF, utilisée pour vérifier la validité de notre modèle avec le temps de doublement neutronique
N_GEN_TIME_EDF = 19.36e-6

# -> Valeur adaptée pour les démonstrations pédagogiques, rendant les variations plus marquées, utilisée dans nos tests
N_GEN_TIME_TEST = 1E-3