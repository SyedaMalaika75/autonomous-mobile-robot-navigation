from grid import Grid
from obstacle import Obstacle
from astar import AStar
from visualization import Visualizer
from lidar import Lidar

# Create Grid
maze = Grid()

# Add Obstacles
obs = Obstacle(maze.get_grid())

obs.add_obstacle(2, 2)
obs.add_obstacle(3, 3)
obs.add_obstacle(4, 4)

# Create A* Object
planner = AStar(obs.get_grid())

# Find Path
path = planner.find_path(maze.start, maze.goal)

# Print Result
print("Grid:")
for row in obs.get_grid():
    print(row)

print("\nStart:", maze.start)
print("Goal :", maze.goal)

print("\nShortest Path:")
print(path)

visual = Visualizer(obs.get_grid())
visual.show(path)

# LiDAR Scan
lidar = Lidar(obs.get_grid())

print("\nLiDAR Scan from Start Position:")
scan = lidar.scan(maze.start)

for direction, distance in scan.items():
    print(f"{direction}: {distance}")