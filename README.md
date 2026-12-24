# 🤖 Autonomous Mobile Rescue Robot | ROS 2

**A ROS 2-based Autonomous Mobile Robot (AMR) simulation designed for search-and-rescue scenarios, combining autonomous navigation, SLAM, computer vision, and safety-aware motion control.**

[![ROS 2](https://img.shields.io/badge/ROS_2-Jazzy-blue?logo=ros)](https://docs.ros.org/en/jazzy/)
[![Gazebo](https://img.shields.io/badge/Simulation-Gazebo-orange)](https://gazebosim.org/)
[![Navigation](https://img.shields.io/badge/Navigation-Nav2-green)](https://navigation.ros.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🎥 Project Demo

**Watch the robot simulation in action:**

<!-- Replace VIDEO_ID with your YouTube video ID -->
[![Autonomous Rescue Robot Demo](https://img.youtube.com/vi/VIDEO_ID/maxresdefault.jpg)](https://www.youtube.com/watch?v=VIDEO_ID)

*Click the thumbnail to watch the demonstration.*

> Video demonstration coming soon.

---

## 📸 Simulation Gallery

<!-- Add your actual screenshots to docs/images/ -->

| Gazebo Simulation | RViz Visualization |
|---|---|
| ![Gazebo Simulation](docs/images/gazebo-simulation.png) | ![RViz Visualization](docs/images/rviz-navigation.png) |
| Robot operating in the simulated rescue environment. | Robot navigation and sensor visualization. |

| SLAM Mapping | Person Detection |
|---|---|
| ![SLAM Map](docs/images/slam-map.png) | ![Person Detection](docs/images/person-detection.png) |
| Environment mapping using SLAM Toolbox. | YOLO-based person detection. |

---

## 🚀 Project Overview

The Autonomous Mobile Rescue Robot is a simulation-focused robotics project developed using ROS 2. It explores how an autonomous robot can navigate an environment, build a map, detect people, estimate their distance, and apply safety-aware motion control.

The system integrates autonomous navigation, simultaneous localization and mapping (SLAM), computer vision, depth-based distance estimation, and velocity safety filtering.

The objective is to demonstrate how multiple robotics subsystems can work together in a simulated search-and-rescue environment.

## ✨ Key Features

- **Autonomous Navigation:** Navigation using ROS 2 Nav2.
- **SLAM:** Environment mapping and localization using SLAM Toolbox.
- **Person Detection:** YOLOv8-based person detection through the perception pipeline.
- **Distance Estimation:** Approximate distance estimation using RGB-D depth information.
- **Safety-Aware Motion Control:** Velocity gating to stop robot motion when a detected person triggers the safety condition.
- **Gazebo Simulation:** Simulated robot and rescue environment.
- **RViz Visualization:** Visualization of robot state, maps, sensors, and navigation.

## 🧠 System Architecture

```text
             RGB-D Camera
                  |
                  v
          YOLOv8 Detection
                  |
                  v
         Person Detection Node
                  |
          Detection + Distance
                  |
                  v
          Safety Guard Node
                  |
                  v
       Velocity Safety Filtering
                  |
                  v
              Gazebo
                  
       LiDAR / Odometry
                  |
                  v
           SLAM Toolbox
                  |
                  v
          Map / Localization
                  |
                  v
             Nav2 Stack
                  |
                  v
          Navigation Commands
```

The perception and navigation pipelines are integrated through ROS 2 topics and nodes. The safety guard filters velocity commands before they reach the simulated robot.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Robotics Middleware | ROS 2 Jazzy |
| Simulation | Gazebo |
| Navigation | Nav2 |
| Mapping | SLAM Toolbox |
| Visualization | RViz2 |
| Computer Vision | OpenCV, YOLOv8 |
| Programming | Python, C++ |
| Robot Modeling | URDF, Xacro |
| Development | Ubuntu, Docker |

## 📂 Repository Structure

```text
autonomous-rescue-robot-ros2/
│
├── docker/
│   ├── Dockerfile
│   └── compose.yaml
│
├── ros2_ws/
│   ├── maps/
│   └── src/
│       ├── amr_base/
│       ├── amr_bringup/
│       ├── amr_description/
│       ├── amr_perception/
│       └── amr_sim/
│
├── README.md
├── LICENSE
└── NOTICE.md
```

## ⚙️ Core ROS 2 Packages

| Package | Responsibility |
|---|---|
| `amr_base` | Base robot control and safety-related functionality |
| `amr_bringup` | Launch and system integration |
| `amr_description` | Robot URDF/Xacro description |
| `amr_perception` | Person detection and distance estimation |
| `amr_sim` | Gazebo simulation environment and configurations |

## 🎯 Project Objectives

1. Integrate multiple ROS 2 packages into a unified AMR system.
2. Implement autonomous navigation in a simulated environment.
3. Generate environment maps using SLAM.
4. Explore computer vision-based person detection.
5. Estimate the distance of detected people using depth information.
6. Implement safety-aware velocity control.

## 🔬 Current Scope and Limitations

This project is currently a simulation-based prototype.

- Person detection identifies people in camera input; it does not establish their medical condition or confirm that they need rescue.
- Distance estimation depends on simulated RGB-D sensor data and is not calibrated for real-world operation.
- Physical robot deployment and hardware testing have not been completed.
- Real-world obstacle, hazard, and drop-off detection require further validation.

## 🔮 Future Improvements

- Integrate LiDAR-based obstacle and hazard detection.
- Implement improved victim localization and tracking.
- Develop multi-goal autonomous search strategies.
- Add thermal imaging and additional environmental sensors.
- Deploy the system on a physical mobile robot.
- Evaluate navigation and perception performance under more realistic conditions.

## 🚀 Getting Started

This repository contains a ROS 2 workspace and Docker configuration.

For installation and launch instructions, see the project setup documentation and the configuration files in the repository.

## 👨‍💻 Developer

**Avdhoot Ukirde**

B.Tech – Robotics & Artificial Intelligence | Minor in Data Science

- GitHub: [@Avdhoot-Ukirde](https://github.com/Avdhoot-Ukirde)
- LinkedIn: [Avdhoot Ukirde](https://www.linkedin.com/in/avdhoot-ukirde/)

## 📜 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) for details, including original project attribution.

---

*Developed as a robotics engineering project exploring autonomous navigation, perception, and safety-aware control using ROS 2.*
