
# Liste des tâches pour ReactorKinetics

utiliser nos valeurs pour les constantes
renommer n_gen_time, BETA_GROUPS, LAMBDA_GROUPS

rename/remake set_example_thermal_params

refaire la fonction settle pour qu'elle détecte elle meme si on est en régime permanent

enforce_min_ylim non utilisé (pas nécessaire tant qu'on affiche pas des régimes permanents)

plot reactivité en pcm dans des 2 affichages différentes
unité pour alpha_t ? (pcm/°C ?)

initialiser le monitoring dans la classe Reactor ? pareil pour reactor_state et reacot_model

fonction plot_all()

Retracer la courbe des temps de doublement

demander a gpt d ameliorer le readme

## Graphs a faire

comparaison des deux méthodes num :

- sur des scenarios plus complexes, avec effet doppler
- sur temps longs

-> fonction qui return un pourcentage de corrélation

temps de doublement avec reactivité fixe
-> fonction qui detecte le temps de doublement

(optionnel et non physique donc mid) corrélation de la puissance avec une solution analytique exponentielle si on retire les précurseurs
-> deja vérifier que ça devrait etre exponentiel sans précurseurs et sans effet doppler
