
from tools.compare_methods import compare_methods


"""Test 4 - Comparaison des méthodes d'intégration Euler explicite et RK4"""


# Lance la comparaison des méthodes d'intégration
compare_methods(time_step=0.1, duration=250, demand_change=500e6)

# A nouveau avec des valeurs extremes pour time_step et demand_change.
compare_methods(time_step=4.0, duration=250, demand_change=10_000e6)

# On observe que le système n'est pas suffisamment raide pour que Euler soit instable, et que même si on utilise des valeurs extrêmes de time_step, duration et demand_change, les résultats sont très proches entre les deux méthodes.
# Le schéma d'Euler explicite est donc suffisamment précis et le coût de calcul supplémentaire de RK4 n'est pas justifié.
