# Chapter 3.1: Gazebo Fundamentals

**Module 3: Gazebo & Unity**

---

## Introduction to Robot Simulation

Simulation is essential for robotics development, enabling safe testing, rapid iteration, and algorithm validation before deploying to physical hardware. Gazebo is the industry-standard open-source robot simulator, offering physics-based simulation, sensor modeling, and seamless ROS 2 integration. Understanding Gazebo is crucial for developing and testing humanoid robots in virtual environments.

## What is Gazebo?

### Gazebo Overview

Gazebo (now Ignition Gazebo / Gazebo Sim) is a 3D robot simulator:

- **Physics Simulation**: Realistic dynamics and collision detection
- **Sensor Simulation**: Cameras, LiDAR, IMU, force/torque sensors
- **ROS 2 Integration**: Native support through ros_gz_bridge
- **Visual Rendering**: High-quality 3D graphics using Ogre
- **Plugin System**: Extensible architecture for custom behaviors
- **Distributed Simulation**: Multi-robot and multi-world support

### Why Gazebo?

Simulation accelerates robotics development:

- **Safety**: Test dangerous scenarios without risk
- **Cost**: Reduce hardware wear and component replacement
- **Speed**: Iterate faster than real-time
- **Scale**: Test hundreds of scenarios automatically
- **Reproducibility**: Consistent, deterministic testing
- **Early Development**: Start before hardware availability

### Gazebo vs Ignition

**Gazebo Classic** (gazebo11 and earlier):
- Stable, mature codebase
- Wide community support
- Limited to single physics engine

**Ignition Gazebo** (now Gazebo Sim):
- Modern architecture
- Multiple physics engines (DART, Bullet, ODE)
- Better performance and scalability
- Recommended for new ROS 2 projects

## Installation and Setup

### Installing Gazebo with ROS 2 Humble

```bash
# Install Gazebo (Fortress recommended for ROS 2 Humble)
sudo apt-get update
sudo apt-get install ros-humble-ros-gz

# Verify installation
gz sim --version

# Install ROS-Gazebo bridge
sudo apt-get install ros-humble-ros-gz-bridge ros-humble-ros-gz-sim
```

### Environment Setup

```bash
# Add to ~/.bashrc
source /opt/ros/humble/setup.bash

# Source Gazebo if installed separately
export GZ_VERSION=fortress
```

### Verifying Installation

```bash
# Launch Gazebo GUI
gz sim

# Launch with ROS 2 bridge
ros2 launch ros_gz_sim gz_sim.launch.py gz_args:="empty.sdf"
```

## Gazebo Architecture

### Core Components

1. **Server (gzserver)**: Physics simulation engine
2. **Client (gzclient)**: GUI for visualization
3. **Plugins**: Extend functionality
4. **Transport**: Inter-process communication
5. **Sensors**: Simulated sensor models
6. **Rendering**: Graphics engine

### SDF (Simulation Description Format)

SDF is Gazebo's XML-based scene description:

- **Worlds**: Complete simulation environments
- **Models**: Robots, objects, and actors
- **Plugins**: Custom behaviors
- **Scenes**: Lighting and rendering configuration
- **Physics**: Engine configuration

## Creating Your First World

### Minimal World File

```xml
<?xml version="1.0" ?>
<sdf version="1.8">
  <world name="my_first_world">

    <!-- Physics engine configuration -->
    <physics name="1ms" type="ignored">
      <max_step_size>0.001</max_step_size>
      <real_time_factor>1.0</real_time_factor>
    </physics>

    <!-- Lighting -->
    <light type="directional" name="sun">
      <cast_shadows>true</cast_shadows>
      <pose>0 0 10 0 0 0</pose>
      <diffuse>0.8 0.8 0.8 1</diffuse>
      <specular>0.2 0.2 0.2 1</specular>
      <attenuation>
        <range>1000</range>
        <constant>0.9</constant>
        <linear>0.01</linear>
        <quadratic>0.001</quadratic>
      </attenuation>
      <direction>-0.5 0.1 -0.9</direction>
    </light>

    <!-- Ground plane -->
    <model name="ground_plane">
      <static>true</static>
      <link name="link">
        <collision name="collision">
          <geometry>
            <plane>
              <normal>0 0 1</normal>
              <size>100 100</size>
            </plane>
          </geometry>
        </collision>
        <visual name="visual">
          <geometry>
            <plane>
              <normal>0 0 1</normal>
              <size>100 100</size>
            </plane>
          </geometry>
          <material>
            <ambient>0.8 0.8 0.8 1</ambient>
            <diffuse>0.8 0.8 0.8 1</diffuse>
            <specular>0.8 0.8 0.8 1</specular>
          </material>
        </visual>
      </link>
    </model>

  </world>
</sdf>
```

### Launching the World

```bash
# Launch the world file
gz sim my_first_world.sdf

# Or using ROS 2 launch
ros2 launch ros_gz_sim gz_sim.launch.py gz_args:="my_first_world.sdf"
```

## Basic Model Creation

### Simple Box Model

```xml
<?xml version="1.0" ?>
<sdf version="1.8">
  <model name="simple_box">
    <pose>0 0 0.5 0 0 0</pose>
    <link name="box_link">

      <!-- Inertial properties -->
      <inertial>
        <mass>1.0</mass>
        <inertia>
          <ixx>0.166667</ixx>
          <ixy>0</ixy>
          <ixz>0</ixz>
          <iyy>0.166667</iyy>
          <iyz>0</iyz>
          <izz>0.166667</izz>
        </inertia>
      </inertial>

      <!-- Collision geometry -->
      <collision name="collision">
        <geometry>
          <box>
            <size>1 1 1</size>
          </box>
        </geometry>
      </collision>

      <!-- Visual geometry -->
      <visual name="visual">
        <geometry>
          <box>
            <size>1 1 1</size>
          </box>
        </geometry>
        <material>
          <ambient>0 0 1 1</ambient>
          <diffuse>0 0 1 1</diffuse>
          <specular>0.1 0.1 0.1 1</specular>
        </material>
      </visual>

    </link>
  </model>
</sdf>
```

### Model with Mesh

```xml
<model name="custom_robot">
  <link name="body">
    <visual name="visual">
      <geometry>
        <mesh>
          <uri>model://my_robot/meshes/body.dae</uri>
          <scale>1 1 1</scale>
        </mesh>
      </geometry>
    </visual>
    <collision name="collision">
      <geometry>
        <!-- Use simplified collision mesh -->
        <box>
          <size>0.5 0.3 0.2</size>
        </box>
      </geometry>
    </collision>
  </link>
</model>
```

## Joints and Articulation

### Revolute Joint Example

```xml
<model name="articulated_arm">

  <!-- Base link -->
  <link name="base">
    <pose>0 0 0 0 0 0</pose>
    <inertial>
      <mass>2.0</mass>
      <inertia>
        <ixx>0.01</ixx>
        <iyy>0.01</iyy>
        <izz>0.01</izz>
      </inertia>
    </inertial>
    <visual name="visual">
      <geometry>
        <cylinder>
          <radius>0.1</radius>
          <length>0.2</length>
        </cylinder>
      </geometry>
    </visual>
    <collision name="collision">
      <geometry>
        <cylinder>
          <radius>0.1</radius>
          <length>0.2</length>
        </cylinder>
      </geometry>
    </collision>
  </link>

  <!-- Upper arm link -->
  <link name="upper_arm">
    <pose>0 0 0.4 0 0 0</pose>
    <inertial>
      <mass>1.0</mass>
      <inertia>
        <ixx>0.02</ixx>
        <iyy>0.02</iyy>
        <izz>0.001</izz>
      </inertia>
    </inertial>
    <visual name="visual">
      <geometry>
        <box>
          <size>0.08 0.08 0.4</size>
        </box>
      </geometry>
    </visual>
    <collision name="collision">
      <geometry>
        <box>
          <size>0.08 0.08 0.4</size>
        </box>
      </geometry>
    </collision>
  </link>

  <!-- Shoulder joint -->
  <joint name="shoulder_joint" type="revolute">
    <parent>base</parent>
    <child>upper_arm</child>
    <axis>
      <xyz>0 1 0</xyz>
      <limit>
        <lower>-1.57</lower>
        <upper>1.57</upper>
        <effort>10</effort>
        <velocity>1.0</velocity>
      </limit>
      <dynamics>
        <damping>0.1</damping>
        <friction>0.1</friction>
      </dynamics>
    </axis>
  </joint>

</model>
```

### Joint Types

- **Revolute**: Rotating joint with limits
- **Continuous**: Rotating joint without limits
- **Prismatic**: Sliding/linear joint
- **Fixed**: Rigidly connects two links
- **Ball**: 3-DOF spherical joint
- **Universal**: 2-DOF universal joint

## Gazebo Plugins

### Model Plugin for Joint Control

```xml
<plugin
  filename="gz-sim-joint-position-controller-system"
  name="gz::sim::systems::JointPositionController">
  <joint_name>shoulder_joint</joint_name>
  <topic>/model/articulated_arm/cmd_pos</topic>
  <p_gain>20</p_gain>
  <i_gain>0.1</i_gain>
  <d_gain>1.0</d_gain>
</plugin>
```

### Velocity Control Plugin

```xml
<plugin
  filename="gz-sim-diff-drive-system"
  name="gz::sim::systems::DiffDrive">
  <left_joint>left_wheel_joint</left_joint>
  <right_joint>right_wheel_joint</right_joint>
  <wheel_separation>0.5</wheel_separation>
  <wheel_radius>0.1</wheel_radius>
  <odom_publish_frequency>50</odom_publish_frequency>
  <topic>cmd_vel</topic>
</plugin>
```

## ROS 2 - Gazebo Integration

### ROS-Gazebo Bridge

The bridge connects Gazebo topics to ROS 2:

```python
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():

    # Path to world file
    world_file = os.path.join(
        get_package_share_directory('my_simulation'),
        'worlds',
        'my_world.sdf'
    )

    # Launch Gazebo
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            os.path.join(
                get_package_share_directory('ros_gz_sim'),
                'launch',
                'gz_sim.launch.py'
            )
        ]),
        launch_arguments={'gz_args': f'-r {world_file}'}.items()
    )

    # Bridge for cmd_vel (ROS -> Gazebo)
    bridge_cmd_vel = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist'
        ],
        output='screen'
    )

    # Bridge for odometry (Gazebo -> ROS)
    bridge_odom = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/odom@nav_msgs/msg/Odometry@gz.msgs.Odometry'
        ],
        output='screen'
    )

    # Bridge for laser scan (Gazebo -> ROS)
    bridge_scan = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/scan@sensor_msgs/msg/LaserScan@gz.msgs.LaserScan'
        ],
        output='screen'
    )

    return LaunchDescription([
        gazebo,
        bridge_cmd_vel,
        bridge_odom,
        bridge_scan
    ])
```

### Spawning Models from ROS 2

```python
from ros_gz_sim.actions import SpawnEntity

def generate_launch_description():
    # ... gazebo launch code ...

    # Spawn robot model
    spawn_robot = SpawnEntity(
        name='my_robot',
        topic='robot_description',
        x=0.0,
        y=0.0,
        z=0.5
    )

    return LaunchDescription([
        gazebo,
        spawn_robot
    ])
```

## Physics Configuration

### Physics Engines

Gazebo supports multiple physics engines:

```xml
<!-- DART Physics (default, recommended) -->
<physics name="dart_physics" type="dart">
  <max_step_size>0.001</max_step_size>
  <real_time_factor>1.0</real_time_factor>
</physics>

<!-- Bullet Physics -->
<physics name="bullet_physics" type="bullet">
  <max_step_size>0.001</max_step_size>
  <real_time_factor>1.0</real_time_factor>
</physics>
```

### Contact Properties

```xml
<collision name="collision">
  <geometry>
    <box>
      <size>1 1 1</size>
    </box>
  </geometry>
  <surface>
    <friction>
      <ode>
        <mu>0.8</mu>
        <mu2>0.8</mu2>
      </ode>
    </friction>
    <contact>
      <ode>
        <kp>1000000.0</kp>
        <kd>100.0</kd>
        <max_vel>0.01</max_vel>
        <min_depth>0.001</min_depth>
      </ode>
    </contact>
  </surface>
</collision>
```

## GUI and Visualization

### Gazebo GUI Tools

- **Entity Tree**: Hierarchical view of world entities
- **Component Inspector**: View/edit component properties
- **Scene Manager**: Lighting and rendering settings
- **Transform Control**: Move, rotate, scale objects
- **View Angle**: Orthographic and perspective views
- **Grid Config**: Customize reference grid

### Keyboard Shortcuts

- **T**: Translation mode
- **R**: Rotation mode
- **S**: Scale mode
- **Ctrl+R**: Reset view
- **Ctrl+G**: Toggle grid
- **Space**: Pause/resume simulation

## Debugging and Troubleshooting

### Verbose Output

```bash
# Run with verbose logging
gz sim -v 4 my_world.sdf

# Check specific systems
GZ_PARTITION=debug gz sim my_world.sdf
```

### Common Issues

**Model Not Loading**:
- Check SDF syntax with `gz sdf --check model.sdf`
- Verify file paths are correct
- Check Gazebo model path: `echo $GZ_SIM_RESOURCE_PATH`

**Poor Performance**:
- Reduce physics update rate
- Simplify collision meshes
- Disable shadows or reduce quality
- Use headless mode (gzserver only)

**Physics Instability**:
- Decrease max_step_size
- Increase constraint solver iterations
- Adjust contact parameters (kp, kd)
- Check for interpenetrating geometries

## Best Practices

### Model Organization

```
my_robot/
├── model.sdf         # Main model file
├── model.config      # Metadata
├── meshes/           # Visual meshes
│   ├── body.dae
│   └── wheel.stl
├── materials/        # Textures
│   └── scripts/
└── thumbnails/       # Preview images
```

### Performance Tips

- Use simple collision geometries (boxes, cylinders)
- Avoid very small or very large masses
- Limit number of active constraints
- Use fixed joints instead of high-stiffness springs
- Disable physics for static decorative objects

### Simulation Fidelity

- Match sensor update rates to real hardware
- Include sensor noise models
- Simulate communication delays
- Model actuator dynamics (not instantaneous)
- Include realistic friction and contact

## Humanoid Robot Simulation

### Humanoid-Specific Considerations

Simulating humanoid robots requires attention to:

- **Balance**: Accurate COM and inertia
- **Contact**: Foot-ground interaction
- **Compliance**: Joint flexibility
- **Sensors**: IMU, force/torque sensors
- **Actuation**: Motor limits and dynamics

### Example Humanoid Configuration

```xml
<!-- IMU sensor -->
<sensor name="imu_sensor" type="imu">
  <always_on>1</always_on>
  <update_rate>100</update_rate>
  <imu>
    <angular_velocity>
      <x>
        <noise type="gaussian">
          <mean>0.0</mean>
          <stddev>0.009</stddev>
        </noise>
      </x>
      <!-- y, z similar -->
    </angular_velocity>
    <linear_acceleration>
      <x>
        <noise type="gaussian">
          <mean>0.0</mean>
          <stddev>0.017</stddev>
        </noise>
      </x>
      <!-- y, z similar -->
    </linear_acceleration>
  </imu>
</sensor>

<!-- Force/Torque sensor at ankle -->
<sensor name="ankle_ft" type="force_torque">
  <always_on>true</always_on>
  <update_rate>100</update_rate>
  <force_torque>
    <frame>child</frame>
    <measure_direction>child_to_parent</measure_direction>
  </force_torque>
</sensor>
```

## Summary

Gazebo provides a powerful, physics-based simulation environment essential for robotics development. From basic world creation to complex multi-robot systems, Gazebo enables safe testing and validation before hardware deployment. Understanding SDF model creation, physics configuration, ROS 2 integration, and best practices is fundamental for developing humanoid robots and other robotic systems. Simulation accelerates development, reduces costs, and enables testing scenarios impossible or dangerous with real hardware.

---

**Previous**: [Module 2 Capstone](../module-2-ros2/08-capstone.md) | **Next**: [Chapter 3.2: World Building](./02-world-building.md)

:::info
This chapter was generated using the robotics-textbook-writer agent with a focus on technical accuracy and ROS 2 Humble compatibility for intermediate-level learners in humanoid robotics.
:::
