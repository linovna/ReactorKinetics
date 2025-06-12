"""Test 2 - Addition de reactivité avec rétroaction thermique

Ce test ajoute un effet de rétroaction thermique pour simuler l'auto-stabilisation
du cœur après une injection de réactivité.

Contrairement au Test 1, on n'agit pas sur les barres de contrôle après l'injection initiale :
la stabilisation est assurée par l'effet Doppler (dépendance de la réactivité à la température).

Scénario :
- On insère une petite quantité de réactivité.
- La puissance augmente fortement, entraînant une élévation de température.
- Cette hausse de température génère une contre-réactivité (effet Doppler).
- Le système se stabilise : la puissance revient à sa valeur initiale, mais la température reste élevée.
"""

from reactor_classes.reactor import Reactor

# Création d'un cœur de réacteur
core = Reactor()

# Température initiale du cœur (isotherme) à 300 °C
core.set_temperature(300.0)

# Capacité thermique équivalente à un volume d'eau de 334,5 m³ (circuit primaire)
# Capacité thermique massique de l'eau ≈ 4,1813 J/g/K ; densité ≈ 1 g/cm³
volume_cm3 = 334.5 * 1e6
c_eau = 4.1813  # J/g/K
core.set_heat_capacity(volume_cm3 * c_eau)

# Coefficient de rétroaction de température (effet Doppler) [Δρ/ΔT]
# Valeur typique estimée : -2.5×10⁻⁴ /K
core.set_alpha_t(-2.5e-4)

# Puissance demandée par la turbine vapeur (3500 MW)
core.set_demand(3500.0e6)

# Puissance nucléaire initiale = demande vapeur
core.set_power(3500.0e6)

# Réactivité initiale nulle
core.set_rho(0.0)

# Équilibrage initial du système (régime permanent)
core.settle()

# Simulation d'amorçage de 30 secondes
core.simulate(duration=30, time_step=0.1)

# Insertion ponctuelle de réactivité (≃ +100 pcm)
# On n'intervient plus ensuite : seule la température influence la suite
core.add_rho(100e-5)

# Simulation de 100 secondes pour observer la réponse transitoire
core.simulate(duration=100, time_step=0.1)

# Visualisation des grandeurs physiques : puissance, température, réactivité, etc.
core.plot_overview()