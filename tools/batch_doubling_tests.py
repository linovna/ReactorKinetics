import csv
import pandas as pd
import time

from tools.unit_doubling_test import run_doubling_test

def run_batch_doubling_tests(input_path="data/doubling_tests.csv", output_path="saved_results/results_doubling_tests.csv", time_step=0.1, ignore_first=-1, num_doublings=4):
    """
    Lance une série de tests de doublement de puissance à partir d'un fichier CSV,
    compare les résultats simulés aux données attendues, et les enregistre dans un fichier CSV.

    Args:
        input_path (str): Chemin du fichier CSV contenant les données d'entrée (ρ, t_double).
        output_path (str): Chemin du fichier où sauvegarder les résultats.
        ignore_first (int): Nombre de doublements à ignorer (transitoires, sauts initiaux...).
            Une valeur négative active le choix dynamique en fonction du temps de doublement.
        num_doublings (int): Nombre de doublements à conserver pour le calcul moyen.

    Returns:
        pd.DataFrame: Tableau contenant les résultats comparés (rho, t_attendu, t_mesuré, erreur).
    """
    results = []  # Stockera les résultats ligne par ligne
    start_time = time.time()  # Enregistrement du temps de début

    # Ouverture du fichier CSV
    with open(input_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)  # Lit chaque ligne comme un dictionnaire
        for row in reader:
            try:
                # Extraction des valeurs et conversion en float
                rho_pcm = float(row["rho_pcm"])
                expected_td = float(row["expected_double_time"])
            except (KeyError, ValueError):
                # Gestion d'erreur si les colonnes ne sont pas présentes ou mal formatées
                print(f"❌ Ligne invalide : {row}")
                continue

            print(f"\n--- Test pour ρ = {rho_pcm:.1f} pcm ---")
            
            # Choix de la valeur de ignore_first
            if ignore_first < 0:
                if expected_td < 20:
                    ignore_first = 4
                elif expected_td < 100:
                    ignore_first = 2
                else:
                    ignore_first = 1

            # Appel de la fonction principale pour ce jeu de paramètres
            measured_td = run_doubling_test(
                rho_pcm=rho_pcm,
                expected_double_time=expected_td,
                time_step=time_step,
                ignore_first=ignore_first,
                num_doublings=num_doublings
            )

            # Calcul de l'erreur si la mesure est disponible
            error = None if measured_td is None else measured_td - expected_td

            # Ajout d'une ligne de résultat
            results.append({
                "rho_pcm": rho_pcm,
                "expected_t_double": expected_td,
                "measured_t_double": measured_td,
                "error": error
            })

    # Création d'un DataFrame à partir de la liste des résultats
    df = pd.DataFrame(results)

    # Enregistrement des résultats dans un fichier CSV
    df.to_csv(output_path, index=False)
    
    # Affichage du temps total de simulation
    total_time = time.time() - start_time
    print(f"\nTemps total de la batterie de tests : {total_time:.2f} secondes")

    # Affichage final du tableau de résultats, arrondi pour plus de lisibilité
    print("\n📊 Résumé des résultats :")
    print(df.round(3))

    return df
