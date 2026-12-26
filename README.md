# Autonomous Search & Rescue Robot | ROS 2

A simulation-focused Autonomous Mobile Robot (AMR) project exploring autonomous mapping, navigation, person detection, depth-based distance estimation, and safety-aware motion control in a search-and-rescue environment.

[![ROS 2 Jazzy](https://img.shields.io/badge/ROS_2-Jazzy-22314E?logo=ros)](https://docs.ros.org/en/jazzy/)
[![Gazebo](https://img.shields.io/badge/Simulation-Gazebo-orange)](https://gazebosim.org/)
[![Nav2](https://img.shields.io/badge/Navigation-Nav2-2E8B57)](https://navigation.ros.org/)
[![SLAM Toolbox](https://img.shields.io/badge/Mapping-SLAM%20Toolbox-blue)](https://github.com/SteveMacenski/slam_toolbox)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **Project type:** ROS 2 simulation prototype  
> **Focus:** Autonomous systems, mobile robotics, perception, and safe navigation

---

## Demo

**A recorded demonstration will be added here.** The planned walkthrough will show the robot in Gazebo, map/navigation visualization in RViz, person detection, and the velocity safety behavior.

<!-- After uploading a demo to YouTube, replace YOUTUBE_VIDEO_ID below and uncomment:
[![Watch the Autonomous Rescue Robot demo](https://img.youtube.com/vi/YOUTUBE_VIDEO_ID/maxresdefault.jpg)](https://www.youtube.com/watch?v=YOUTUBE_VIDEO_ID)
-->

---

## Visual Walkthrough

Add real screenshots captured from this repository's running simulation to `docs/images/`. Suggested filenames:

| Screenshot | What it should demonstrate |
|---|---|
| `gazebo-world.png` | Robot and simulated rescue environment in Gazebo |
| `rviz-navigation.png` | Robot pose, map, LiDAR and navigation view in RViz |
| `slam-map.png` | Occupancy-grid map generated using SLAM Toolbox |
| `person-detection.png` | Actual perception output with person bounding box |
| `safety-stop.png` | Evidence of the safety guard stopping the robot |

<!-- Once the image files have been committed, add them with:
![Gazebo simulation](docs/images/gazebo-world.png)
![RViz navigation](docs/images/rviz-navigation.png)
![SLAM map](docs/images/slam-map.png)
![Person detection](docs/images/person-detection.png)
![Safety stop](docs/images/safety-stop.png)
-->

*Only screenshots from the actual project should be placed in this gallery; do not use illustrative images as evidence of system behavior.*

---

## Overview

The project integrates several robotics subsystems into a ROS 2-based AMR simulation. The robot can be used to explore a mapped environment and test navigation and perception workflows relevant to search-and-rescue scenarios.

The main engineering focus is the integration between:

- **Mapping and localization:** SLAM Toolbox and the navigation stack.
- **Autonomous navigation:** Nav2-based planning and movement in simulation.
- **Perception:** YOLOv8 person detection using camera input.
- **Distance estimation:** Approximate range estimation using RGB-D depth data.
- **Safety-aware control:** A velocity guard that can suppress motion commands when the person-detection safety condition is active.
- **Simulation and visualization:** Gazebo and RViz.

## Key Features

- ROS 2 package-based system organization.
- Simulated mobile robot and rescue environment in Gazebo.
- Environment mapping using SLAM Toolbox.
- Navigation stack integration with Nav2.
- YOLOv8-based person detection pipeline.
- Approximate person distance estimation from RGB-D depth data.
- Velocity safety gating before commands are sent to the simulated robot.
- RViz-based visualization and debugging.
- Docker-based development environment.

## System Architecture

```text
                         PERCEPTION PIPELINE
 RGB-D Camera ──> YOLOv8 Person Detection ──> Detection + Depth Estimate
                                                     |
                                                     v
                                               Safety Guard
                                                     |
                                                     v
                                              Safe Velocity
                                                     |
                                                     v
                                                Gazebo Robot

                         NAVIGATION PIPELINE
 LiDAR + Odometry ──> SLAM / Localization ──> Map + Robot Pose
                                                     |
                                                     v
                                                   Nav2
                                                     |
                                                     v
                                            Navigation Velocity
                                                     |
                                                     v
                                               Safety Guard
```

The safety guard sits between motion commands and the simulated robot. It applies the configured safety condition before forwarding velocity commands. The navigation and perception pipelines are ROS 2 components connected through topics.

## Technology Stack

| Area | Tools |
|---|---|
| Middleware | ROS 2 Jazzy |
| Simulation | Gazebo |
| Navigation | Nav2 |
| Mapping | SLAM Toolbox |
| Visualization | RViz2 |
| Perception | YOLOv8, OpenCV |
| Depth sensing | Simulated RGB-D data |
| Robot model | URDF / Xacro |
| Languages | Python, C++ |
| Environment | Ubuntu, Docker, colcon |

## ROS 2 Workspace

| Package | Responsibility |
|---|---|
| `amr_base` | Base-level robot control and safety-related nodes |
| `amr_bringup` | Launch and system integration |
| `amr_description` | Robot model and description files |
| `amr_perception` | Person detection and distance-estimation pipeline |
| `amr_sim` | Gazebo simulation assets and configuration |

## Repository Layout

```text
autonomous-rescue-robot-ros2/
├── docker/
│   ├── Dockerfile
│   └── compose.yaml
├── ros2_ws/
│   ├── maps/
│   └── src/
│       ├── amr_base/
│       ├── amr_bringup/
│       ├── amr_description/
│       ├── amr_perception/
│       └── amr_sim/
├── LICENSE
├── NOTICE.md
└── README.md
```

## Run the Development Environment

### Prerequisites

- Git
- Docker Engine
- Docker Compose plugin
- A browser to access the noVNC desktop

### 1. Clone the repository

```bash
git clone https://github.com/Avdhoot-Ukirde/autonomous-rescue-robot-ros2.git
cd autonomous-rescue-robot-ros2
```

### 2. Build and start the container

```bash
docker compose -f docker/compose.yaml up -d --build
```

### 3. Open the desktop

Open [http://localhost:6080](http://localhost:6080) in your browser to access the container's noVNC desktop.

### 4. Build the ROS 2 workspace

Open a terminal inside the container and run:

```bash
source /opt/ros/jazzy/setup.bash
cd /home/ubuntu/ros2_ws
colcon build
source install/setup.bash
```

The Docker Compose configuration mounts the repository's `ros2_ws` directory into the container at `/home/ubuntu/ros2_ws`.

> **Launch note:** The workspace includes multiple launch files for description, simulation, SLAM, navigation, and RViz. Use the launch file appropriate to the stage you want to run. Refer to the package launch files and configuration before starting individual nodes; launch arguments and startup order may depend on the selected workflow.

## Validation Notes

The following behaviors were tested during development:

- Hazard-guard unit tests passed.
- The person-detection pipeline published a detection state and an approximate depth-derived distance in the simulated scene.
- The safety guard was integrated with the person-detection state.
- When the person-detection safety condition was active, the safe velocity output was observed at zero.
- Navigation and simulation components were brought up for integration testing.

A complete end-to-end evaluation of every navigation, perception, and safety scenario has not yet been established. Performance figures are therefore not claimed.

## Scope and Limitations

This is a **simulation-based prototype**, not a field-ready rescue robot.

- Person detection identifies a person-like object in camera input; it does not determine medical condition or confirm that someone requires rescue.
- Depth-based distance is an approximate estimate from simulated sensor data and is not calibrated for real-world measurements.
- Physical robot deployment and hardware testing have not been completed.
- Real-world reliability, dynamic obstacle handling, hazardous terrain, stairs, drop-offs, and rescue performance require further design and validation.

## Future Work

- Improve victim/person localization and tracking.
- Add systematic search patterns and multi-goal exploration.
- Expand obstacle and hazard detection.
- Evaluate navigation and perception across repeatable test scenarios.
- Integrate additional sensors, such as thermal imaging, where appropriate.
- Port and validate the system on a physical mobile robot.

## Developer

**Avdhoot Ukirde**  
B.Tech, Robotics & Artificial Intelligence | Minor in Data Science

- GitHub: [@Avdhoot-Ukirde](https://github.com/Avdhoot-Ukirde)
- LinkedIn: [Avdhoot Ukirde](https://www.linkedin.com/in/avdhoot-ukirde/)

## Attribution and License

This repository includes work adapted from [hassaballa1/autonomous-mobile-robot](https://github.com/hassaballa1/autonomous-mobile-robot). Original attribution and license notices are retained; see [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE).

---

*Built to explore the integration of ROS 2 navigation, mapping, perception, and safety-aware control in a simulated autonomous mobile robot.*
