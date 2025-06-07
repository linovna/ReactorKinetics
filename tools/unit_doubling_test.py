import numpy as np
import time as t

from reactor_classes.reactor import Reactor
from reactor_classes.reactor_constants import ReactorConstants
from data.physics_constants import N_GEN_TIME_EDF

def run_doubling_test(rho_pcm, expected_double_time, initial_power=1E7, time_step=0.1,
                      num_doublings=4, ignore_first=0, tolerance=0.05, verbose=False):
    """
    Simule un réacteur et mesure les temps de doublement de puissance après une injection de réactivité fixe.

    Args:
        rho_pcm (float): Réactivité injectée en pcm.
        expected_double_time (float): Temps de doublement attendu (en secondes).
        initial_power (float): Puissance initiale du cœur (W).
        time_step (float): Pas de temps pour la simulation.
        num_doublings (int): Nombre de doublements à conserver pour le calcul.
        ignore_first (int): Nombre de doublements à ignorer au début (par ex. saut initial).

    Returns:
        float or None: Temps de doublement moyen (en s), ou None si pas assez de données.
    """
    # Enregistrement du temps de début
    if verbose:
        start_time = t.time()

    # Conversion de la réactivité en unité fractionnaire (pcm -> fraction)
    rho = rho_pcm * 1e-5

    # Nombre de doublements à calculer
    total_doublings_needed = num_doublings + ignore_first

    # Durée totale de simulation (avec marge de 5%)
    t_max = expected_double_time * total_doublings_needed * 1.05

    # Création et initialisation du réacteur sans effet Doppler
    constants = ReactorConstants(n_gen_time=N_GEN_TIME_EDF)
    reactor = Reactor(constants=constants)
    reactor.configure(power=initial_power, rho=0.0)
    
    # Mise en régime permanent (précalcule les précurseurs)
    if verbose:
        t0 = t.time()
        reactor.settle(duration=160)
        elapsed_time = t.time() - t0
        print(f"✅ Système stabilisé. Temps écoulé : {elapsed_time:.1f} s.")
    else:
        reactor.settle(duration=160)
    
    # Injection de la réactivité
    reactor.configure(rho=rho)
    reactor.simulate(duration=t_max, time_step=time_step)

    # Extraction des données
    data = reactor.monitoring.to_numpy()
    time = data["time"]
    power = data["power"]

    # Mesure des temps de doublement
    target_power = 2 * power[0]
    saved_time = time[0]
    doublings = 0
    all_double_times = []

    if verbose:
        print(f"\n📊 Test pour ρ = {rho_pcm:.0f} pcm (t_double attendu ≈ {expected_double_time:.1f}s)\n")

    while doublings < total_doublings_needed:
        doubling_candidates = time[power >= target_power]
        if not len(doubling_candidates):
            break

        double_time = doubling_candidates[0]
        delta_t = double_time - saved_time
        all_double_times.append(delta_t)

        if verbose:
            print(f"⏱ Doublement #{doublings+1} à t = {double_time:.1f} s : Δt = {delta_t:.3f} s")
        
        # Mise à jour des références pour le prochain cycle
        saved_time = double_time
        target_power *= 2
        doublings += 1

    # Vérifie qu'on a bien assez de mesures pour la moyenne
    if len(all_double_times) < total_doublings_needed:
        raise RuntimeError("⚠️ Doublements insuffisants pour une moyenne fiable.")

    # Extrait les doublements à conserver (ignore les premiers si nécessaire)
    kept_doublings = all_double_times[ignore_first:]
        
    # Calcul de la moyenne des temps de doublement conservés
    avg_dt = np.mean(kept_doublings)
    std_dt = np.std(kept_doublings)
    
    # Critère de stabilité : si un écart-type > 10% de la moyenne, on considère l'ensemble peu fiable
    if std_dt > tolerance * avg_dt:
        raise RuntimeError(
            f"\n⚠️  Mesures instables : écart-type élevé ({std_dt:.2f}s, soit {100*std_dt/avg_dt:.1f} % de la moyenne).\n"
            "L'erreur provient probablement des fluctuations de puissance initiales. "
            "Recommencez avec un paramètre ignore_first plus élevé."
        )
    
    if verbose:
        total_processing_time = t.time() - start_time
        print(f"\n📈 Moyenne sur les {len(kept_doublings)} doublements conservés : {avg_dt:.3f} s")
        print(f"Temps de traitement : {total_processing_time:.1f}s | Ecart-type : {std_dt:.3f} s ({100*std_dt/avg_dt:.1f} % de la moyenne).\n")

    return avg_dt