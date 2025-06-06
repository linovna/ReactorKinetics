from reactor.reactor import Reactor


"""Lesson 1 - Reactivity bump without thermal feedback"""


# Création d'un réacteur avec les constantes par défaut et méthode d'intégration Euler
reactor = Reactor()

# Initialisation à une puissance donnée
reactor.configure(power=1E7)

# Étape 1 : attendre un régime permanent
reactor.simulate(duration=120, time_step=0.1)

# Étape 2 : injection de réactivité positive
reactor.configure(rho=1E-3)
reactor.simulate(duration=60, time_step=0.1)

# Étape 3 : retour à réactivité négative
reactor.configure(rho=-1E-3)
reactor.simulate(duration=60, time_step=0.1)

# Étape 4 : retour à réactivité nulle
reactor.configure(rho=0.0)
reactor.simulate(duration=60, time_step=0.1)

# Tracé des résultats
reactor.plot_all()
