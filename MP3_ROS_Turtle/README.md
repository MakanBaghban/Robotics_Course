# ROS Turtlesim: Character Drawing and Motion Control

This project uses ROS and Python to form two characters, "b" and "{", from multiple turtles in turtlesim, and then rotate all turtles simultaneously through a node named `rotating_node`, using their velocity topics. A launch file runs the complete sequence until it is stopped with Ctrl+C. The bonus task adds arrow-key control of a turtle.

![Characters formed by turtles](images/spawn.png)
![Node graph](images/rotate_graph.png)

Run with `roslaunch makan_pkg rotate_launch.launch`. For arrow-key control, run `roslaunch makan_pkg bonus_launch.launch` in a second terminal.
