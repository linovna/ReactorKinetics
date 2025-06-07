import pandas as pd

from tools.unit_doubling_test import run_doubling_test
from tools.batch_doubling_tests import run_batch_doubling_tests
from tools.compare_sim_to_data import draw_comparison_graphs

### Exemple d'utilisation de la fonction de test de doublement pour une réactivité donnée, ici 37.6 pcm
# Résultats prints dans la console
run_doubling_test(rho_pcm=37.6, expected_double_time=106, initial_power=1E4, time_step=0.1, num_doublings=4, ignore_first=1, verbose=True)


### Méthodologie pour le calcul des temps de doublement:

# -> Instanciation du réacteur en utilisant le temps de génération neutronique du dossier d'essais physiques d'EDF et sans prendre compte de l'effet Doppler

# -> Attente du régime permanent, pour atteindre des populations de précurseurs et une puissance stables

# -> Insertion d'une réactivité rho fixe donnée 

# -> Prise de plusieurs mesures du temps de doublement de la puissance, puis établissement de la moyenne et contrôle de la précision par l'écart-type

# -> Comparaison avec les données attendues fournies par le dossier d'essais physiques d'EDF


### Calcul de tous les temps de doublement associés à chaque réactivité
# -> ATTENTION : ce calcul est long et précis, compter 20 à 30 minutes avec ces paramètres.
'''
df = run_batch_doubling_tests("data/doubling_tests.csv", time_step=0.1, ignore_first=-1, num_doublings=4)
'''

### OU Chargement des résultats préalablement calculés depuis le fichier CSV
df = pd.read_csv("saved_results/results_doubling_tests_archive.csv")

### Affichage des résultats et comparaison avec les données expérimentales
draw_comparison_graphs(df)