import matplotlib.pyplot as plt
import numpy as np

def enforce_min_ylim(ax, min_range=1.0):
    """
    Force un écart vertical minimal sur l'axe Y du subplot spécifié.
    """
    ymin, ymax = ax.get_ylim()
    current_range = ymax - ymin
    if current_range < min_range:
        center = (ymax + ymin) / 2
        half_range = min_range / 2
        ax.set_ylim(center - half_range, center + half_range)

class Visualizer:
    def __init__(self, logger, ndg):
        self.logger = logger
        self.ndg = ndg

    
        
    