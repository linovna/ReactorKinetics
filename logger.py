import matplotlib.pyplot as plt
import numpy as np


class Logger:
    """Classe utilisée pour enregistrer et tracer les données d'une simulation de cinétique ponctuelle."""

    def __init__(self):
        # Dictionnaire contenant les jeux de données enregistrés.
        # Chaque clé correspond à un nom de variable, et sa valeur est un tuple de deux listes : (temps, valeur).
        self.data = {}

    def log(self, dataset, x, y):
        """Ajoute une donnée dans un jeu de données.

        Args:
            dataset (str) : nom du jeu de données (ex : 'power', 'rho', 'precursor0'...).
            x (float) : valeur sur l'axe des abscisses (généralement le temps).
            y (float) : valeur sur l'axe des ordonnées (ex : puissance, température...).

        Cette méthode crée un nouveau jeu de données si le nom donné n'existe pas encore.
        Elle ajoute ensuite les valeurs (x, y) aux listes associées.
        """
        if dataset not in self.data:
            self.data[dataset] = [[], []]  # initialisation du jeu de données

        self.data[dataset][0].append(x)  # ajout du temps
        self.data[dataset][1].append(y)  # ajout de la valeur mesurée
        
        
    def export_csv(self, filename):
        for name, data in self.data.items():
            np.savetxt(f"saved_results/{filename}_{name}.csv", data, delimiter=",", header="t,value", comments='')


    def plot(self, datasets, xlabel=None, ylabel=None, title=None, grid=True, xlog=False, ylog=False):
        """Trace un ou plusieurs jeux de données.

        Args:
            datasets (list[str]) : noms des jeux de données à tracer.
            xlabel (str) : étiquette de l'axe des abscisses.
            ylabel (str) : étiquette de l'axe des ordonnées.
            title (str) : titre du graphique.
            grid (bool) : active ou non la grille.
            xlog (bool) : échelle logarithmique sur l'axe X.
            ylog (bool) : échelle logarithmique sur l'axe Y.

        Chaque jeu de données est représenté par une courbe. On utilise matplotlib pour afficher le tout.
        """
        fig = plt.figure(figsize=(12, 9))

        for dataset in datasets:
            x = np.asarray(self.data[dataset][0])  # conversion en array pour compatibilité matplotlib
            y = np.asarray(self.data[dataset][1])
            plt.plot(x, y, label=dataset)

        plt.legend()
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.title(title)
        plt.grid(grid)

        # Choix de l'échelle pour chaque axe
        plt.xscale('log' if xlog else 'linear')
        plt.yscale('log' if ylog else 'linear')

        plt.show()
