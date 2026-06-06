# Scorbot Gazebo Simulation for ROS 2 Jazzy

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

The objective of this project is to validate the kinematic performance of the Scorbot manipulator in simulation by comparing:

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

# Running the Simulation

## Step 1 – Launch Gazebo

Open a terminal:

```bash
cd ~/ros2_ws
source install/setup.bash

ros2 launch scorbot_gazebo gazebo.launch.py
```

Expected result:

- Gazebo starts.
- The Scorbot robot appears in the world.
- Controllers are automatically loaded.

---

## Step 2 – Verify Controllers

Open another terminal:

```bash
cd ~/ros2_ws
source install/setup.bash

ros2 control list_controllers
```

Expected output:

```text
joint_state_broadcaster   active
scorbot_arm_controller    active
```

---

## Step 3 – Verify Initial Joint Configuration

Check the current robot configuration:

```bash
ros2 topic echo /joint_states --once
```

Example:

```text
position:
- 0.0
- -0.35
- 0.65
- -0.3
- 1.57
```

These values correspond to the initial configuration defined in the URDF.

---

## Step 4 – Start the Cartesian Trajectory Generator

Open a new terminal:

```bash
cd ~/ros2_ws
source install/setup.bash

ros2 run scorbot_gazebo scorbot_trajectory_publisher.py
```

This node publishes:

```text
/scorbot/desired_pose
```

containing:

```text
[x, y, z, delta]
```

---

## Step 5 – Start the Inverse Kinematics Node

Open another terminal:

```bash
cd ~/ros2_ws
source install/setup.bash

ros2 run scorbot_gazebo scorbot_ik_publisher.py
```

This node:

1. Receives the Cartesian pose.
2. Computes inverse kinematics.
3. Sends joint references to:

```text
/scorbot_arm_controller/joint_trajectory
```

---

## Step 6 – Monitor Joint Tracking Error

Open another terminal:

```bash
cd ~/ros2_ws
source install/setup.bash

ros2 run scorbot_gazebo scorbot_joint_error_monitor.py
```

Example output:

```text
Error articular:
j1=-0.005
j2=-0.016
j3=0.002
j4=0.005
j5=0.000

||e||=0.018
```

The Euclidean norm represents the overall joint tracking error.

---

## Step 7 – Log Cartesian Tracking Data

Open another terminal:

```bash
cd ~/ros2_ws
source install/setup.bash

ros2 run scorbot_gazebo cartesian_tracking_logger.py
```

A CSV file is generated:

```text
~/ros2_ws/scorbot_tracking.csv
```

The file contains:

```text
time,
desired_y,
desired_z,
real_y,
real_z
```

---

## Step 8 – Plot Cartesian Tracking

Open another terminal:

```bash
cd ~/ros2_ws
source install/setup.bash

MPLBACKEND=TkAgg ros2 run scorbot_gazebo cartesian_tracking_plotter.py
```

The plot compares:

- Desired trajectory.
- Real trajectory.

allowing visual evaluation of tracking performance.

---

# Useful ROS Commands

## Available Topics

```bash
ros2 topic list
```

---

## Desired Cartesian Pose

```bash
ros2 topic echo /scorbot/desired_pose
```

---

## Joint Trajectory Commands

```bash
ros2 topic echo /scorbot_arm_controller/joint_trajectory
```

---

## Joint States

```bash
ros2 topic echo /joint_states
```

---

## Controller Status

```bash
ros2 control list_controllers
```

---

## Hardware Interfaces

```bash
ros2 control list_hardware_interfaces
```

---

# Validation Procedure

The following validation sequence is recommended:

1. Launch Gazebo.
2. Verify controllers are active.
3. Verify initial joint configuration.
4. Start trajectory generator.
5. Start inverse kinematics node.
6. Monitor joint errors.
7. Log Cartesian data.
8. Visualize Cartesian tracking.

Performance is evaluated by:

- Joint-space tracking error.
- Cartesian tracking error.
- Similarity between desired and real trajectories.

---

# Current Features

✔ URDF-based Scorbot model

✔ Gazebo Harmonic integration

✔ ros2_control support

✔ Joint trajectory controller

✔ Cartesian lemniscate generator

✔ Analytical inverse kinematics

✔ Joint-space error monitoring

✔ Cartesian trajectory logging

✔ Real-time Cartesian visualization

✔ Configurable initial robot posture

---

# Author

Mitchell Angel Gómez Ortega

Doctoral Research Project

Robotics Education and ROS 2 Based Simulation Environments

Centro de Bachillerato Tecnológico No. 2 Bicentenario
