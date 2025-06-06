# Implémentation des équations de Nordheim pour la cinétique des électrons

# utiliser nos valeurs pour les constantes

# rename la fonction d_by_dt
# renommer n_gen_time, BETA_GROUPS, LAMBDA_GROUPS
# rename self.beta en self.betatot
# rename self.ndg en self.nb_groups (ndg apparait dans les commentaires attention)
# renommer toutes les instances de F_Euler
# rename t_change en dt (t_change apparait dans les commentaires)
# rename log_freq en dt (log_freq apparait dans les commentaires)
# rename ddt dans le builder en fonction_derivation ou quoi
# rename la classe Builder
# rename/remake set_example_thermal_params

# unites de la reactivite en pcm ?? (non) -> unité pour alpha_t ? (pcm/°C ?)

# Supprimer la redondance entre reactor et reactor solver

# refaire la fonction settle pour qu'elle détecte elle meme si on est en régime permanent

# tester l'export en csv

# supprimer fig =  dans logger ? 

# Refonte de la vizualisation des données -> choix 1 par 1 ou 4 graphes

# enforce_min_ylim non utilisé

# plot reactivité en pcm dans des 2 affichages différentes

# initialiser le monitoring dans la classe Reactor ? pareil pour reactor_state et reacot_model