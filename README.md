# AURA Basic Workspace

ROS 2 Humble training workspace for Labs 1–12. Use Ubuntu 22.04.

## Install

```bash
git clone https://github.com/Saff-glich/aura-basic-ws.git ~/basic_ws
cd ~/basic_ws
bash ros2setup.sh
bash check_setup.sh
```

The installer sets up ROS, dependencies, Gazebo, RViz and Terminator and builds the packages. Colcon generates the `build/`, `install/` and `log/` directories locally.

## Run

Source Humble and this workspace from each new terminal pane.

```bash
cd ~/basic_ws
source /opt/ros/humble/setup.bash
source install/local_setup.bash
```

Run `ros2 run basic_examples hello_basic` to check the workspace. For the robot lab, use a separate sourced pane for each command:

```bash
ros2 launch basic_sim sim.launch.py
ros2 launch basic_sim rviz.launch.py
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r cmd_vel:=/basic/cmd_vel
```

Open a fresh terminal when switching to the [AURA Simulation Workspace](https://github.com/Saff-glich/aura-sim-ws).
