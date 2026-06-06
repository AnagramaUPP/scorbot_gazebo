# Scorbot Simulator using Gazebo Harmonic and ROS 2 Jazzy
<img width="1888" height="1048" alt="image" src="https://github.com/user-attachments/assets/2a46f4d3-b691-4329-ae5f-1225330670bd" />

A complete simulation environment of the Scorbot robotic manipulator using ROS 2 Jazzy, Gazebo Harmonic, and ros2_control.

The project includes:

- Scorbot URDF model.
- Gazebo Harmonic simulation.
- ros2_control integration.
- Joint trajectory controller.
- Cartesian trajectory generator.
- Inverse kinematics solver.
- Joint-space tracking validation.
- Cartesian tracking validation.
- Real-time visualization and plotting tools.

---

## Overview

The objective of this project is to evaluate the tracking performance of a Scorbot manipulator in simulation by comparing:

- Desired Cartesian trajectory.
- Real Cartesian trajectory.
- Joint-space tracking errors.

The end-effector follows a Cartesian lemniscate (∞) trajectory generated in the Y-Z plane.

---

## Software Requirements

### Operating System

- Ubuntu 24.04 LTS

### ROS

- ROS 2 Jazzy Jalisco

### Simulation

- Gazebo Harmonic

### Packages

Required ROS packages:

```bash
sudo apt install ros-jazzy-ros-gz
sudo apt install ros-jazzy-ros2-control
sudo apt install ros-jazzy-ros2-controllers
sudo apt install ros-jazzy-joint-state-broadcaster
sudo apt install ros-jazzy-joint-trajectory-controller
sudo apt install ros-jazzy-robot-state-publisher
sudo apt install ros-jazzy-xacro
```

### Python Dependencies

```bash
pip install matplotlib
pip install numpy
```

---

## Workspace Build

Clone the repository into your ROS 2 workspace:

```bash
cd ~/ros2_ws/src
git clone <repository_url>
```

Build:

```bash
cd ~/ros2_ws
colcon build --packages-select scorbot_description scorbot_gazebo
```

Source the workspace:

```bash
source ~/ros2_ws/install/setup.bash
```

---

# Package Structure

```text
scorbot_gazebo/
│
├── config/
│   └── controllers.yaml
│
├── launch/
│   └── gazebo.launch.py
│
├── scripts/
│   ├── scorbot_trajectory_publisher.py
│   ├── scorbot_ik_publisher.py
│   ├── scorbot_joint_error_monitor.py
│   ├── cartesian_tracking_logger.py
│   └── cartesian_tracking_plotter.py
│
├── worlds/
│   └── empty.world
│
└── README.md
```

---

## Build and Source the Workspace

Before launching the simulation, build and source the workspace:

```bash
cd ~/ros2_ws
colcon build --packages-select scorbot_description scorbot_gazebo
source install/setup.bash
```

---

# Running the Simulation

## Terminal 1 – Launch Gazebo

```bash
cd ~/ros2_ws
source install/setup.bash

ros2 launch scorbot_gazebo gazebo.launch.py
```

This launches:

- Gazebo Harmonic
- Robot State Publisher
- ros2_control
- Joint State Broadcaster
- Joint Trajectory Controller

---

## Terminal 2 – Cartesian Trajectory Generator

```bash
cd ~/ros2_ws
source install/setup.bash

ros2 run scorbot_gazebo scorbot_trajectory_publisher.py
```

Publishes the desired Cartesian trajectory:

```text
/scorbot/desired_pose
```

---

## Terminal 3 – Inverse Kinematics

```bash
cd ~/ros2_ws
source install/setup.bash

ros2 run scorbot_gazebo scorbot_ik_publisher.py
```

Computes the inverse kinematics and sends joint references to:

```text
/scorbot_arm_controller/joint_trajectory
```

---

## Terminal 4 – Joint Error Monitor

```bash
cd ~/ros2_ws
source install/setup.bash

ros2 run scorbot_gazebo scorbot_joint_error_monitor.py
```

Displays:

```text
j1
j2
j3
j4
j5
||e||
```

for real-time joint tracking validation.

---

## Terminal 5 – Cartesian Tracking Logger

```bash
cd ~/ros2_ws
source install/setup.bash

ros2 run scorbot_gazebo cartesian_tracking_logger.py
```

Logs the desired and real Cartesian trajectories into:

```text
~/ros2_ws/scorbot_tracking.csv
```

---

## Terminal 6 – Cartesian Tracking Plotter

```bash
cd ~/ros2_ws
source install/setup.bash

MPLBACKEND=TkAgg ros2 run scorbot_gazebo cartesian_tracking_plotter.py
```

Displays the desired and real end-effector trajectories in real time.

---

# Validation

Verify that controllers are active:

```bash
ros2 control list_controllers
```

Expected output:

```text
joint_state_broadcaster active
scorbot_arm_controller active
```

Verify the initial joint configuration:

```bash
ros2 topic echo /joint_states --once
```

Expected output:

```text
position:
- 0.0
- -0.35
- 0.65
- -0.30
- 1.57
```

Verify the desired Cartesian trajectory:

```bash
ros2 topic echo /scorbot/desired_pose
```

Verify the inverse kinematics output:

```bash
ros2 topic echo /scorbot_arm_controller/joint_trajectory
```

Verify that the tracking file was generated:

```bash
ls ~/ros2_ws/scorbot_tracking.csv
```

---

# Current Features

✔ URDF-based Scorbot model

✔ Gazebo Harmonic simulation environment

✔ ROS 2 Jazzy integration

✔ ros2_control support

✔ Joint trajectory controller

✔ Configurable initial joint configuration

✔ Cartesian lemniscate trajectory generator

✔ Analytical inverse kinematics solver

✔ Joint-space error monitoring

✔ Cartesian tracking logger

✔ CSV-based trajectory recording

✔ Real-time Cartesian trajectory visualization

✔ End-effector tracking validation

---

# Author

Dr. Mitchell Angel Gómez Ortega

Universidad Politécnica de Pachuca (UPP)

