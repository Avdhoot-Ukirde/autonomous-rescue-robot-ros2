# Autonomous Rescue Robot using ROS 2

A ROS 2 and Gazebo-based autonomous rescue robot featuring SLAM, Nav2 navigation, YOLOv8 person detection, RGB-D distance estimation and safety-aware motion control.
# Autonomous Rescue Robot using ROS 2

A simulation-based Autonomous Mobile Robot (AMR) prototype for rescue and victim-search scenarios.

## Features
- ROS 2 Jazzy and Gazebo simulation
- Autonomous navigation using Nav2
- Environment mapping using SLAM Toolbox
- YOLOv8-based person detection
- RGB-D camera-based distance estimation
- Safety-aware velocity control
- Custom robot model and rescue simulation environment

## System Architecture
1. Gazebo simulates the robot and environment.
2. SLAM Toolbox supports environment mapping.
3. Nav2 handles autonomous navigation.
4. YOLOv8 processes camera images to detect people.
5. RGB-D depth data estimates distance to detected people.
6. Safety logic gates velocity commands when a potential victim is detected.

## ROS 2 Packages

| Package | Description |
|---|---|
| amr_base | Base driver and communication protocol |
| amr_bringup | Launch files and configuration |
| amr_description | Robot URDF/Xacro model |
| amr_perception | Detection, distance estimation and safety logic |
| amr_sim | Gazebo simulation and navigation |

## Technology Stack
ROS 2 Jazzy, Gazebo, Nav2, SLAM Toolbox, Python, OpenCV, YOLOv8, RViz and Docker.

## Repository Structure
- `docker/` – Container configuration
- `ros2_ws/maps/` – Rescue environment map
- `ros2_ws/src/` – ROS 2 packages

## Scope and Limitations
This is a simulation-focused prototype. Person detection indicates a potential victim, not a confirmed emergency or medical condition. Distance estimates have not been calibrated against physical hardware. Real-world deployment and rescue validation are not claimed.

## Attribution
This project includes code adapted from [autonomous-mobile-robot](https://github.com/hassaballa1/autonomous-mobile-robot) by Eslam Habashy. See [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE).
