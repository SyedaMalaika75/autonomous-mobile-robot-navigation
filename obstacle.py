class Obstacle:
    def __init__(self, grid):
        self.grid = grid

    def add_obstacle(self, row, col):
        # Do not overwrite start or goal
        if self.grid[row][col] == 0:
            self.grid[row][col] = 1

    def remove_obstacle(self, row, col):
        if self.grid[row][col] == 1:
            self.grid[row][col] = 0

    def get_grid(self):
        return self.grid