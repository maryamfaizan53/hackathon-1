# Chapter 2.5: TF2 and URDF

**Module 2: ROS 2**

---

## Introduction to Coordinate Frames and Robot Description

Understanding coordinate transformations and robot modeling is fundamental to robotics. TF2 (Transform Library 2) provides a powerful system for tracking coordinate frames over time, while URDF (Unified Robot Description Format) enables precise robot modeling. Together, they form the foundation for perception, manipulation, and navigation in humanoid robotics.

## The Coordinate Frame Problem

### Why Multiple Coordinate Frames?

Robotic systems require multiple coordinate frames:

- **World Frame**: Global reference frame for the environment
- **Robot Base Frame**: Fixed to the robot's base
- **Sensor Frames**: Camera, LiDAR, IMU coordinate systems
- **End-Effector Frames**: Hand, gripper, or tool frames
- **Joint Frames**: Individual joint coordinate systems

### The Transform Tree

All coordinate frames form a tree structure:

- **Single Root**: Typically the world or map frame
- **Parent-Child Relationships**: Each frame has exactly one parent
- **Chain Composition**: Transforms compose along the tree
- **Dynamic Updates**: Transforms change with robot motion

## TF2 Library

### What is TF2?

TF2 is the second generation transform library:

- **Time-Varying Transforms**: Track how frames move over time
- **Automatic Interpolation**: Query transforms at any time
- **Buffer Management**: Maintains transform history
- **Efficient Lookup**: Fast transform chain resolution
- **Distributed System**: Works across multiple nodes

### TF2 vs. TF (Original)

TF2 improvements over the original TF:

- **Better Performance**: Reduced CPU usage and latency
- **More Accurate**: Improved interpolation algorithms
- **Simplified API**: Cleaner, more intuitive interface
- **Static Transforms**: Optimized handling of fixed transforms
- **ROS 2 Native**: Built for ROS 2 from the ground up

## Broadcasting Transforms

### Static Transform Publisher

For fixed transforms that never change:

```python
from geometry_msgs.msg import TransformStamped
from rclpy.node import Node
from tf2_ros import StaticTransformBroadcaster

class StaticFramePublisher(Node):
    def __init__(self):
        super().__init__('static_frame_publisher')

        self.tf_static_broadcaster = StaticTransformBroadcaster(self)

        # Publish static transform
        self.publish_static_transforms()

    def publish_static_transforms(self):
        static_transform = TransformStamped()

        static_transform.header.stamp = self.get_clock().now().to_msg()
        static_transform.header.frame_id = 'base_link'
        static_transform.child_frame_id = 'camera_link'

        # Translation: camera is 0.1m forward, 0.05m up from base
        static_transform.transform.translation.x = 0.1
        static_transform.transform.translation.y = 0.0
        static_transform.transform.translation.z = 0.05

        # Rotation: camera pitched down 15 degrees
        from tf_transformations import quaternion_from_euler
        import math
        quat = quaternion_from_euler(0, math.radians(-15), 0)
        static_transform.transform.rotation.x = quat[0]
        static_transform.transform.rotation.y = quat[1]
        static_transform.transform.rotation.z = quat[2]
        static_transform.transform.rotation.w = quat[3]

        self.tf_static_broadcaster.sendTransform(static_transform)
        self.get_logger().info('Published static transform')
```

### Dynamic Transform Broadcaster

For transforms that change over time:

```python
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
import math

class DynamicFramePublisher(Node):
    def __init__(self):
        super().__init__('dynamic_frame_publisher')

        self.tf_broadcaster = TransformBroadcaster(self)

        # Publish transforms at 50 Hz
        self.timer = self.create_timer(0.02, self.broadcast_timer_callback)
        self.angle = 0.0

    def broadcast_timer_callback(self):
        t = TransformStamped()

        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'world'
        t.child_frame_id = 'robot_base'

        # Robot moving in a circle
        t.transform.translation.x = math.cos(self.angle)
        t.transform.translation.y = math.sin(self.angle)
        t.transform.translation.z = 0.0

        # Robot facing tangent to circle
        from tf_transformations import quaternion_from_euler
        quat = quaternion_from_euler(0, 0, self.angle + math.pi/2)
        t.transform.rotation.x = quat[0]
        t.transform.rotation.y = quat[1]
        t.transform.rotation.z = quat[2]
        t.transform.rotation.w = quat[3]

        self.tf_broadcaster.sendTransform(t)

        # Update angle
        self.angle += 0.01
```

### C++ Transform Broadcasting

```cpp
#include "rclcpp/rclcpp.hpp"
#include "tf2_ros/transform_broadcaster.h"
#include "geometry_msgs/msg/transform_stamped.hpp"
#include "tf2/LinearMath/Quaternion.h"

class FrameBroadcaster : public rclcpp::Node
{
public:
  FrameBroadcaster() : Node("frame_broadcaster")
  {
    tf_broadcaster_ = std::make_shared<tf2_ros::TransformBroadcaster>(this);

    timer_ = this->create_wall_timer(
      std::chrono::milliseconds(20),
      std::bind(&FrameBroadcaster::broadcastTransform, this));
  }

private:
  void broadcastTransform()
  {
    geometry_msgs::msg::TransformStamped t;

    t.header.stamp = this->get_clock()->now();
    t.header.frame_id = "world";
    t.child_frame_id = "robot_base";

    t.transform.translation.x = 0.0;
    t.transform.translation.y = 0.0;
    t.transform.translation.z = 0.0;

    tf2::Quaternion q;
    q.setRPY(0, 0, 0);
    t.transform.rotation.x = q.x();
    t.transform.rotation.y = q.y();
    t.transform.rotation.z = q.z();
    t.transform.rotation.w = q.w();

    tf_broadcaster_->sendTransform(t);
  }

  std::shared_ptr<tf2_ros::TransformBroadcaster> tf_broadcaster_;
  rclcpp::TimerBase::SharedPtr timer_;
};
```

## Listening to Transforms

### Transform Listener in Python

```python
from rclpy.node import Node
from tf2_ros import TransformException
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener

class FrameListener(Node):
    def __init__(self):
        super().__init__('frame_listener')

        # Create TF2 buffer and listener
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        # Query transforms periodically
        self.timer = self.create_timer(1.0, self.on_timer)

    def on_timer(self):
        from_frame = 'camera_link'
        to_frame = 'base_link'

        try:
            # Look up transform at current time
            now = self.get_clock().now()
            transform = self.tf_buffer.lookup_transform(
                to_frame,
                from_frame,
                now,
                timeout=rclpy.duration.Duration(seconds=1.0))

            self.get_logger().info(
                f'Transform from {from_frame} to {to_frame}:\n'
                f'  Translation: ({transform.transform.translation.x:.3f}, '
                f'{transform.transform.translation.y:.3f}, '
                f'{transform.transform.translation.z:.3f})\n'
                f'  Rotation: ({transform.transform.rotation.x:.3f}, '
                f'{transform.transform.rotation.y:.3f}, '
                f'{transform.transform.rotation.z:.3f}, '
                f'{transform.transform.rotation.w:.3f})')

        except TransformException as ex:
            self.get_logger().warn(f'Could not transform: {ex}')
```

### Transform Lookup with Time Travel

```python
def lookup_transform_at_time(self, target_frame, source_frame, time):
    """Look up transform at a specific time in the past."""
    try:
        # Query transform at specific time
        transform = self.tf_buffer.lookup_transform(
            target_frame,
            source_frame,
            time,
            timeout=rclpy.duration.Duration(seconds=1.0))

        return transform

    except TransformException as ex:
        self.get_logger().error(f'Transform lookup failed: {ex}')
        return None
```

### C++ Transform Listener

```cpp
#include "rclcpp/rclcpp.hpp"
#include "tf2_ros/transform_listener.h"
#include "tf2_ros/buffer.h"
#include "geometry_msgs/msg/transform_stamped.hpp"

class FrameListener : public rclcpp::Node
{
public:
  FrameListener() : Node("frame_listener")
  {
    tf_buffer_ = std::make_shared<tf2_ros::Buffer>(this->get_clock());
    tf_listener_ = std::make_shared<tf2_ros::TransformListener>(*tf_buffer_);

    timer_ = this->create_wall_timer(
      std::chrono::seconds(1),
      std::bind(&FrameListener::onTimer, this));
  }

private:
  void onTimer()
  {
    std::string from_frame = "camera_link";
    std::string to_frame = "base_link";

    try {
      auto transform = tf_buffer_->lookupTransform(
        to_frame, from_frame, tf2::TimePointZero);

      RCLCPP_INFO(this->get_logger(),
        "Transform from %s to %s: [%.3f, %.3f, %.3f]",
        from_frame.c_str(), to_frame.c_str(),
        transform.transform.translation.x,
        transform.transform.translation.y,
        transform.transform.translation.z);

    } catch (tf2::TransformException &ex) {
      RCLCPP_WARN(this->get_logger(), "Could not transform: %s", ex.what());
    }
  }

  std::shared_ptr<tf2_ros::Buffer> tf_buffer_;
  std::shared_ptr<tf2_ros::TransformListener> tf_listener_;
  rclcpp::TimerBase::SharedPtr timer_;
};
```

## Transforming Points and Vectors

### Point Transformation

```python
from geometry_msgs.msg import PointStamped
import tf2_geometry_msgs

class PointTransformer(Node):
    def __init__(self):
        super().__init__('point_transformer')
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

    def transform_point(self):
        # Create a point in camera frame
        point_in_camera = PointStamped()
        point_in_camera.header.frame_id = 'camera_link'
        point_in_camera.header.stamp = self.get_clock().now().to_msg()
        point_in_camera.point.x = 1.0
        point_in_camera.point.y = 0.5
        point_in_camera.point.z = 0.3

        try:
            # Transform point to base_link frame
            point_in_base = self.tf_buffer.transform(
                point_in_camera,
                'base_link',
                timeout=rclpy.duration.Duration(seconds=1.0))

            self.get_logger().info(
                f'Point in base_link: '
                f'({point_in_base.point.x:.3f}, '
                f'{point_in_base.point.y:.3f}, '
                f'{point_in_base.point.z:.3f})')

            return point_in_base

        except TransformException as ex:
            self.get_logger().error(f'Transform failed: {ex}')
            return None
```

### Pose Transformation

```python
from geometry_msgs.msg import PoseStamped

def transform_pose(self, pose_stamped, target_frame):
    """Transform a pose to a different coordinate frame."""
    try:
        # Transform the entire pose (position and orientation)
        transformed_pose = self.tf_buffer.transform(
            pose_stamped,
            target_frame,
            timeout=rclpy.duration.Duration(seconds=1.0))

        return transformed_pose

    except TransformException as ex:
        self.get_logger().error(f'Pose transformation failed: {ex}')
        return None
```

## URDF - Unified Robot Description Format

### What is URDF?

URDF is an XML format for describing robots:

- **Links**: Rigid bodies in the robot
- **Joints**: Connections between links
- **Visual Elements**: 3D models for visualization
- **Collision Elements**: Simplified geometry for collision detection
- **Inertial Properties**: Mass and inertia for dynamics

### Why URDF Matters

URDF enables critical robotics capabilities:

- **Visualization**: Display robot in RViz
- **Simulation**: Accurate physics simulation
- **Motion Planning**: Collision-aware planning
- **Control**: Forward/inverse kinematics
- **TF2 Integration**: Automatic transform publishing

## Basic URDF Structure

### Simple Two-Link Robot

```xml
<?xml version="1.0"?>
<robot name="simple_arm">

  <!-- Base Link -->
  <link name="base_link">
    <visual>
      <geometry>
        <cylinder length="0.1" radius="0.05"/>
      </geometry>
      <origin xyz="0 0 0.05" rpy="0 0 0"/>
      <material name="blue">
        <color rgba="0 0 0.8 1"/>
      </material>
    </visual>

    <collision>
      <geometry>
        <cylinder length="0.1" radius="0.05"/>
      </geometry>
      <origin xyz="0 0 0.05" rpy="0 0 0"/>
    </collision>

    <inertial>
      <mass value="1.0"/>
      <inertia ixx="0.001" ixy="0.0" ixz="0.0"
               iyy="0.001" iyz="0.0" izz="0.001"/>
    </inertial>
  </link>

  <!-- Upper Arm Link -->
  <link name="upper_arm">
    <visual>
      <geometry>
        <box size="0.05 0.05 0.3"/>
      </geometry>
      <origin xyz="0 0 0.15" rpy="0 0 0"/>
      <material name="red">
        <color rgba="0.8 0 0 1"/>
      </material>
    </visual>

    <collision>
      <geometry>
        <box size="0.05 0.05 0.3"/>
      </geometry>
      <origin xyz="0 0 0.15" rpy="0 0 0"/>
    </collision>

    <inertial>
      <mass value="0.5"/>
      <inertia ixx="0.004" ixy="0.0" ixz="0.0"
               iyy="0.004" iyz="0.0" izz="0.0001"/>
    </inertial>
  </link>

  <!-- Shoulder Joint -->
  <joint name="shoulder_joint" type="revolute">
    <parent link="base_link"/>
    <child link="upper_arm"/>
    <origin xyz="0 0 0.1" rpy="0 0 0"/>
    <axis xyz="0 1 0"/>
    <limit effort="10.0" lower="-1.57" upper="1.57" velocity="1.0"/>
  </joint>

</robot>
```

### URDF Link Elements

**Visual**: How the link appears in visualization
```xml
<visual>
  <geometry>
    <mesh filename="package://my_robot/meshes/arm.stl" scale="1 1 1"/>
  </geometry>
  <origin xyz="0 0 0" rpy="0 0 0"/>
  <material name="silver">
    <color rgba="0.75 0.75 0.75 1"/>
  </material>
</visual>
```

**Collision**: Simplified geometry for collision detection
```xml
<collision>
  <geometry>
    <cylinder length="0.3" radius="0.05"/>
  </geometry>
  <origin xyz="0 0 0.15" rpy="0 0 0"/>
</collision>
```

**Inertial**: Mass and inertia properties
```xml
<inertial>
  <origin xyz="0 0 0.15" rpy="0 0 0"/>
  <mass value="0.5"/>
  <inertia ixx="0.004" ixy="0.0" ixz="0.0"
           iyy="0.004" iyz="0.0" izz="0.0001"/>
</inertial>
```

### URDF Joint Types

**Revolute**: Rotating joint with limits
```xml
<joint name="elbow_joint" type="revolute">
  <parent link="upper_arm"/>
  <child link="forearm"/>
  <origin xyz="0 0 0.3" rpy="0 0 0"/>
  <axis xyz="0 1 0"/>
  <limit effort="5.0" lower="-2.0" upper="2.0" velocity="2.0"/>
</joint>
```

**Continuous**: Rotating joint without limits
```xml
<joint name="wheel_joint" type="continuous">
  <parent link="base_link"/>
  <child link="wheel"/>
  <origin xyz="0 0 0" rpy="0 0 0"/>
  <axis xyz="0 1 0"/>
  <limit effort="1.0" velocity="10.0"/>
</joint>
```

**Prismatic**: Sliding joint
```xml
<joint name="slider_joint" type="prismatic">
  <parent link="base"/>
  <child link="slider"/>
  <origin xyz="0 0 0" rpy="0 0 0"/>
  <axis xyz="1 0 0"/>
  <limit effort="100.0" lower="0.0" upper="0.5" velocity="0.1"/>
</joint>
```

**Fixed**: Rigidly connected
```xml
<joint name="camera_joint" type="fixed">
  <parent link="head"/>
  <child link="camera"/>
  <origin xyz="0.1 0 0" rpy="0 0 0"/>
</joint>
```

## Humanoid Robot URDF Example

### Simplified Humanoid Structure

```xml
<?xml version="1.0"?>
<robot name="humanoid_robot">

  <!-- Base/Torso -->
  <link name="base_link">
    <visual>
      <geometry>
        <box size="0.3 0.2 0.4"/>
      </geometry>
      <material name="white">
        <color rgba="1 1 1 1"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <box size="0.3 0.2 0.4"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="5.0"/>
      <inertia ixx="0.1" ixy="0" ixz="0"
               iyy="0.15" iyz="0" izz="0.1"/>
    </inertial>
  </link>

  <!-- Head -->
  <link name="head">
    <visual>
      <geometry>
        <sphere radius="0.1"/>
      </geometry>
      <material name="skin">
        <color rgba="0.96 0.8 0.69 1"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <sphere radius="0.1"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1.0"/>
      <inertia ixx="0.004" ixy="0" ixz="0"
               iyy="0.004" iyz="0" izz="0.004"/>
    </inertial>
  </link>

  <joint name="neck_joint" type="revolute">
    <parent link="base_link"/>
    <child link="head"/>
    <origin xyz="0 0 0.25" rpy="0 0 0"/>
    <axis xyz="0 0 1"/>
    <limit effort="2.0" lower="-1.57" upper="1.57" velocity="1.0"/>
  </joint>

  <!-- Right Arm -->
  <link name="right_shoulder">
    <visual>
      <geometry>
        <sphere radius="0.05"/>
      </geometry>
    </visual>
    <inertial>
      <mass value="0.3"/>
      <inertia ixx="0.0003" ixy="0" ixz="0"
               iyy="0.0003" iyz="0" izz="0.0003"/>
    </inertial>
  </link>

  <joint name="right_shoulder_joint" type="revolute">
    <parent link="base_link"/>
    <child link="right_shoulder"/>
    <origin xyz="0 -0.15 0.15" rpy="0 0 0"/>
    <axis xyz="1 0 0"/>
    <limit effort="5.0" lower="-3.0" upper="3.0" velocity="2.0"/>
  </joint>

  <!-- Additional links and joints for complete humanoid... -->

</robot>
```

## Robot State Publisher

### Publishing Robot State to TF2

The `robot_state_publisher` node reads URDF and publishes transforms:

```python
from launch import LaunchDescription
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    # Path to URDF file
    urdf_file = os.path.join(
        get_package_share_directory('my_robot_description'),
        'urdf',
        'robot.urdf'
    )

    # Read URDF content
    with open(urdf_file, 'r') as f:
        robot_description = f.read()

    # Robot state publisher node
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': robot_description,
            'use_sim_time': True
        }]
    )

    return LaunchDescription([
        robot_state_publisher
    ])
```

### Joint State Publisher

Publishing joint positions to update the robot state:

```python
from sensor_msgs.msg import JointState
from rclpy.node import Node

class JointStatePublisher(Node):
    def __init__(self):
        super().__init__('joint_state_publisher')

        self.publisher = self.create_publisher(
            JointState,
            'joint_states',
            10
        )

        self.timer = self.create_timer(0.02, self.publish_joint_states)
        self.angle = 0.0

    def publish_joint_states(self):
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()

        # Joint names from URDF
        msg.name = ['shoulder_joint', 'elbow_joint', 'wrist_joint']

        # Joint positions (rad)
        import math
        msg.position = [
            math.sin(self.angle),
            math.cos(self.angle),
            self.angle * 0.5
        ]

        # Joint velocities (rad/s)
        msg.velocity = [0.0, 0.0, 0.0]

        # Joint efforts (Nm)
        msg.effort = [0.0, 0.0, 0.0]

        self.publisher.publish(msg)
        self.angle += 0.01
```

## Xacro - XML Macros for URDF

### Why Xacro?

Xacro extends URDF with programming features:

- **Macros**: Reusable components
- **Properties**: Variables and constants
- **Math**: Arithmetic expressions
- **Conditionals**: If/else logic
- **File Inclusion**: Modular robot definitions

### Basic Xacro Example

```xml
<?xml version="1.0"?>
<robot name="robot" xmlns:xacro="http://www.ros.org/wiki/xacro">

  <!-- Properties -->
  <xacro:property name="arm_length" value="0.3"/>
  <xacro:property name="arm_radius" value="0.05"/>
  <xacro:property name="arm_mass" value="0.5"/>

  <!-- Macro for creating arm links -->
  <xacro:macro name="arm_link" params="name length radius mass">
    <link name="${name}">
      <visual>
        <geometry>
          <cylinder length="${length}" radius="${radius}"/>
        </geometry>
        <origin xyz="0 0 ${length/2}" rpy="0 0 0"/>
        <material name="blue">
          <color rgba="0 0 0.8 1"/>
        </material>
      </visual>

      <collision>
        <geometry>
          <cylinder length="${length}" radius="${radius}"/>
        </geometry>
        <origin xyz="0 0 ${length/2}" rpy="0 0 0"/>
      </collision>

      <inertial>
        <mass value="${mass}"/>
        <inertia ixx="${mass * (3*radius*radius + length*length) / 12}"
                 iyy="${mass * (3*radius*radius + length*length) / 12}"
                 izz="${mass * radius*radius / 2}"
                 ixy="0" ixz="0" iyz="0"/>
      </inertial>
    </link>
  </xacro:macro>

  <!-- Use macro to create links -->
  <xacro:arm_link name="upper_arm"
                  length="${arm_length}"
                  radius="${arm_radius}"
                  mass="${arm_mass}"/>

  <xacro:arm_link name="forearm"
                  length="${arm_length * 0.8}"
                  radius="${arm_radius * 0.8}"
                  mass="${arm_mass * 0.6}"/>

</robot>
```

### Converting Xacro to URDF

```bash
# Convert xacro to URDF
ros2 run xacro xacro robot.urdf.xacro > robot.urdf

# Or use in launch file
xacro_file = os.path.join(pkg_share, 'urdf', 'robot.urdf.xacro')
robot_description = Command(['xacro ', xacro_file])
```

## Visualization with RViz2

### Launching RViz2 with Robot Model

```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    # Start RViz2
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config_file],
        output='screen'
    )

    return LaunchDescription([
        robot_state_publisher,
        joint_state_publisher,
        rviz_node
    ])
```

### RViz2 Display Configuration

Key displays for robot visualization:

- **RobotModel**: Displays URDF robot
- **TF**: Shows coordinate frame tree
- **Axes**: Visualizes individual frames
- **Grid**: Reference grid
- **LaserScan/PointCloud**: Sensor data

## Debugging TF2 and URDF

### TF2 Command-Line Tools

```bash
# View TF tree structure
ros2 run tf2_tools view_frames

# Echo a specific transform
ros2 run tf2_ros tf2_echo base_link camera_link

# Monitor TF tree
ros2 run tf2_tools tf2_monitor

# Check for TF problems
ros2 topic echo /tf
ros2 topic echo /tf_static
```

### URDF Validation

```bash
# Check URDF syntax
check_urdf robot.urdf

# Visualize URDF structure
urdf_to_graphiz robot.urdf
```

### Common TF2 Issues

**Missing Transforms**:
- Check if broadcaster is running
- Verify frame names match exactly
- Ensure timestamps are being set

**Old Transforms**:
- Check if broadcaster frequency is sufficient
- Verify system time synchronization
- Look for buffer timeout issues

**Broken TF Tree**:
- Ensure single root frame
- Check for cycles in transform tree
- Verify no duplicate parent-child relationships

## Best Practices

### TF2 Guidelines

- **Consistent Frame Names**: Use lowercase with underscores
- **Standard Frames**: Follow REP-105 (base_link, map, odom)
- **Publish Frequency**: Match or exceed usage frequency
- **Static Transforms**: Use StaticTransformBroadcaster
- **Buffer Size**: Default 10 seconds is usually sufficient

### URDF Guidelines

- **Modularity**: Use Xacro for reusable components
- **Realistic Inertias**: Calculate accurate mass properties
- **Collision Geometry**: Simplify for performance
- **Joint Limits**: Match physical robot constraints
- **Coordinate Frames**: Follow right-hand rule convention

### Performance Considerations

- **TF Buffer**: Monitor memory usage with long histories
- **Transform Frequency**: Balance accuracy vs. bandwidth
- **Mesh Complexity**: Simplify visual meshes for performance
- **Joint States**: Publish only when values change

## Real-World Applications

### Humanoid Manipulation

TF2 enables hand-eye coordination:

```python
def grasp_object(self, object_pose_in_camera):
    """Transform object from camera frame to gripper frame."""
    try:
        # Get transform from camera to gripper
        transform = self.tf_buffer.lookup_transform(
            'gripper_frame',
            'camera_frame',
            self.get_clock().now())

        # Transform object pose
        object_in_gripper = self.tf_buffer.transform(
            object_pose_in_camera,
            'gripper_frame')

        # Plan grasp based on transformed pose
        self.plan_grasp(object_in_gripper)

    except TransformException as ex:
        self.get_logger().error(f'Cannot grasp: {ex}')
```

### Multi-Sensor Fusion

Combining data from multiple sensors:

```python
def fuse_sensor_data(self):
    """Fuse LiDAR and camera data in common frame."""
    try:
        # Transform LiDAR points to camera frame
        lidar_in_camera = self.tf_buffer.transform(
            lidar_points,
            'camera_frame',
            timeout=rclpy.duration.Duration(seconds=0.1))

        # Now can correlate with camera image
        self.correlate_sensors(camera_image, lidar_in_camera)

    except TransformException:
        self.get_logger().warn('Sensor fusion failed')
```

## Summary

TF2 and URDF are foundational technologies in ROS 2 robotics. TF2 manages coordinate frame transformations, enabling spatial reasoning across the robot and its environment. URDF provides a standard format for robot description, powering visualization, simulation, and planning. Together, they enable sophisticated behaviors in humanoid robots, from manipulation to navigation to multi-sensor perception. Mastering these tools is essential for building capable robotic systems.

---

**Previous**: [Chapter 2.4: Parameters and Launch Files](./04-parameters-launch.md) | **Next**: [Chapter 2.6: Navigation Stack (Nav2)](./06-navigation.md)

:::info
This chapter was generated using the robotics-textbook-writer agent with a focus on technical accuracy and ROS 2 Humble compatibility for intermediate-level learners in humanoid robotics.
:::
