import numpy as np
import matplotlib.pyplot as plt

def draw_comparison_graphs(df):
    """
    Trace les graphes de comparaison entre les résultats de simulation et les données expérimentales à partir d'un fichier CSV de résultats de tests de doublement.
    
    Args:
        df (pd.DataFrame): DataFrame contenant les résultats des tests de doublement avec les colonnes "rho_pcm", "expected_t_double", "measured_t_double" et "error".
    """    
    # Nettoyage des résultats (retrait des mesures manquantes si présentes)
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
    plt.title(f"Comparaison Simulation vs Données expérimentales\ncoefficient de corrélation de Pearson : {correlation:.7f}")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
