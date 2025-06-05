from numerical_methods.euler_explicit import ExplicitEulerMethod
from numerical_methods.runge_kutta_4th_order import RK4

def builder(method, ddt, h=1E-3):
    """
    Fabrique et retourne une instance de la méthode numérique demandée.

    Arguments :
        method (str) : nom de la méthode (par exemple 'F_Euler', 'F_Euler_PC', 'RK4')
        ddt (fonction) : fonction retournant les dérivées du système (fonction du vecteur d'état)
        h (float) : pas de temps pour l'intégration (valeur par défaut : 1 ms)

    Retourne :
        Instance de la classe de méthode numérique correspondante
    """

    # Liste des méthodes disponibles, en minuscules pour comparaison insensible à la casse
    available_methods = {
        'f_euler': ExplicitEulerMethod,
        'rk4': RK4
    }

    method_key = method.lower()

    if method_key not in available_methods:
        print("[Avertissement] Méthode non reconnue : '{}'.".format(method))
        print("Méthode par défaut utilisée : 'Forward-Euler'")
        method_key = 'f_euler'

    # Affichage utilisateur de la méthode utilisée
    method_names = {
        'f_euler': "Méthode d'Euler explicite",
        'rk4': "Méthode de Runge-Kutta d'ordre 4"
    }
    print(f"Utilisation de : {method_names[method_key]}")

    return available_methods[method_key](ddt, h)
