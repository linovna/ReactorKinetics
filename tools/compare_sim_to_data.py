import numpy as np
import matplotlib.pyplot as plt

from tools.batch_doubling_tests import run_batch_doubling_tests

def compare_simulation_to_data(csv_path="doubling_tests.csv", time_step=0.1, ignore_first=-1, num_doublings=4):
    """
    Compare les temps de doublement mesurés via simulation avec les temps attendus.
    Utilise la fonction batch_doubling_tests pour exécuter les simulations.

    Args:
        csv_path (str): Chemin vers le fichier CSV contenant les données.
        ignore_first (int): Nombre de doublements à ignorer (ou -1 pour auto).
        num_doublings (int): Nombre de doublements à conserver.
    """
    # Récupération des résultats de la simulation
    df = run_batch_doubling_tests(csv_path, time_step=time_step, ignore_first=ignore_first, num_doublings=num_doublings)

    # Nettoyage des résultats (retrait des mesures manquantes)
    clean_df = df.dropna(subset=["measured_t_double"])

    # Calcul du coefficient de corrélation de Pearson
    correlation = np.corrcoef(clean_df["expected_t_double"], clean_df["measured_t_double"])[0, 1]
    
    print(f"\n⭐ Corrélation Pearson : {correlation}")

    # Tracé comparatif
    plt.figure(figsize=(12, 6))
    plt.plot(df["rho_pcm"], df["expected_t_double"], label="Données expérimentales", marker='o')
    plt.plot(df["rho_pcm"], df["measured_t_double"], label="Simulation", marker='x')
    plt.xlabel("Réactivité ρ (pcm)")
    plt.ylabel("Temps de doublement neutronique (s)")
    plt.title(f"Comparaison Simulation vs Données expérimentales\nCorrélation = {correlation:.7f}")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


