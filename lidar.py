class Lidar:

    def __init__(self, grid):
        self.grid = grid

    def scan(self, position):
        row, col = position

        directions = {
            "Up": (-1, 0),
            "Down": (1, 0),
            "Left": (0, -1),
            "Right": (0, 1)
        }

        result = {}

        for direction, (dr, dc) in directions.items():

            distance = 0
            r, c = row, col

            while True:

                r += dr
                c += dc

                if r < 0 or r >= len(self.grid) or c < 0 or c >= len(self.grid[0]):
                    break

                if self.grid[r][c] == 1:
                    break

                distance += 1

            result[direction] = distance

        return result