# Autonomous Mobile Robot Navigation

## Overview
This project simulates an autonomous mobile robot navigating through a 2D grid environment. The robot finds the shortest path from the start position to the goal while avoiding obstacles using the A* path planning algorithm. It also includes a simple LiDAR simulation and path visualization.

## Features
- 2D Grid Map
- Obstacle Detection
- A* Path Planning
- LiDAR Scan Simulation
- Path Visualization using Matplotlib

## Project Structure
```
autonomous-mobile-robot-navigation/
│── main.py
│── grid.py
│── obstacle.py
│── astar.py
│── lidar.py
│── visualization.py
│── requirements.txt
│── README.md
```

## Requirements
- Python 3.x
- numpy
- matplotlib

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

## Output
- Displays the grid map
- Finds the shortest path
- Shows path visualization
- Performs LiDAR scan

## Future Improvements
- Dynamic obstacle avoidance
- Real-time robot navigation
- ROS integration
- Sensor fusion
- Dijkstra and RRT algorithms

## Author

**Syeda Malaika**

BS Robotics & Intelligence Systems