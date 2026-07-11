import matplotlib.pyplot as plt
import numpy as np


class Visualizer:

    def __init__(self, grid):
        self.grid = np.array(grid)

    def show(self, path=None):

        display = self.grid.copy()

        if path:
            for r, c in path:
                if display[r][c] == 0:
                    display[r][c] = 3

        plt.figure(figsize=(6,6))
        plt.imshow(display, cmap="viridis")

        plt.title("Autonomous Mobile Robot Navigation")
        plt.grid(True)

        plt.show()