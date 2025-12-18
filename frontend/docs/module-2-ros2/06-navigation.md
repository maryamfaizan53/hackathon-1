# Chapter 2.6: Navigation Stack (Nav2)

**Module 2: ROS 2**

---

## Introduction to Autonomous Navigation

Autonomous navigation is a fundamental capability for mobile robots and humanoid robots. The ROS 2 Navigation Stack (Nav2) provides a complete framework for navigating robots from one location to another while avoiding obstacles. Understanding Nav2 is essential for building robots that can operate autonomously in real-world environments.

## What is Nav2?

### Navigation2 Overview

Nav2 is the successor to the ROS 1 navigation stack:

- **ROS 2 Native**: Built from the ground up for ROS 2
- **Modular Architecture**: Pluggable components for customization
- **Behavior Trees**: Flexible mission planning and execution
- **Production Ready**: Tested in real-world deployments
- **Multi-Robot Support**: Coordinate multiple robots
- **Dynamic Obstacles**: Handle moving objects and people

### Why Nav2 Matters

Navigation enables critical robotic capabilities:

- **Autonomous Mobility**: Move without human intervention
- **Task Execution**: Deliver items, patrol areas, inspect facilities
- **Human-Robot Interaction**: Navigate safely around people
- **Exploration**: Map and understand new environments
- **Efficiency**: Optimize paths and energy consumption

## Nav2 Architecture

### Core Components

Nav2 consists of several interconnected nodes:

1. **Map Server**: Provides static map of the environment
2. **AMCL (Localization)**: Estimates robot pose on the map
3. **Planner Server**: Computes global path to goal
4. **Controller Server**: Follows path while avoiding obstacles
5. **Behavior Tree Navigator**: Coordinates navigation behaviors
6. **Recovery Server**: Handles failure scenarios
7. **Waypoint Follower**: Executes sequences of goals
8. **Costmap 2D**: Represents environment for planning

### Data Flow

```
Map Server → Costmap ← Sensor Data
                ↓
Localization (AMCL) → Robot Pose
                ↓
Planner Server → Global Path
                ↓
Controller Server → Velocity Commands → Robot
                ↑
        Behavior Tree Navigator
```

### Communication Interfaces

- **Topics**: Sensor data, odometry, velocity commands
- **Services**: One-time requests (e.g., set initial pose)
- **Actions**: Long-running tasks (e.g., navigate to pose)

## Map Representations

### Occupancy Grid Maps

The fundamental map representation:

- **Grid Cells**: Discrete cells representing space
- **Occupancy Values**: 0 (free), 100 (occupied), -1 (unknown)
- **Resolution**: Cell size in meters (e.g., 0.05m)
- **Origin**: Map coordinate frame origin
- **Format**: nav_msgs/OccupancyGrid message type

### Creating Maps with SLAM

```bash
# Launch SLAM Toolbox to create a map
ros2 launch slam_toolbox online_async_launch.py

# Drive the robot around to map the environment
# Use teleop or manual control

# Save the map
ros2 run nav2_map_server map_saver_cli -f my_map
```

This creates two files:
- `my_map.pgm`: Image file of the map
- `my_map.yaml`: Metadata (resolution, origin, thresholds)

### Map YAML Structure

```yaml
image: my_map.pgm
resolution: 0.05
origin: [-10.0, -10.0, 0.0]
negate: 0
occupied_thresh: 0.65
free_thresh: 0.196
```

## Costmaps

### What are Costmaps?

Costmaps extend occupancy grids with additional information:

- **Obstacle Layer**: Static and dynamic obstacles
- **Inflation Layer**: Safety buffer around obstacles
- **Voxel Layer**: 3D obstacle representation (for 3D sensors)
- **Range Sensor Layer**: Sonar and IR sensors
- **Static Layer**: From pre-built map

### Global vs Local Costmap

**Global Costmap**:
- Large area covering entire map
- Used for global path planning
- Updates less frequently
- Includes static map layer

**Local Costmap**:
- Small area around robot
- Used for local obstacle avoidance
- Updates frequently (real-time)
- Focuses on dynamic obstacles

### Costmap Configuration

```yaml
# costmap_2d_params.yaml
global_costmap:
  global_frame: map
  robot_base_frame: base_link
  update_frequency: 1.0
  publish_frequency: 1.0
  width: 50
  height: 50
  resolution: 0.05

  plugins:
    - static_layer
    - obstacle_layer
    - inflation_layer

  static_layer:
    plugin: nav2_costmap_2d::StaticLayer
    map_subscribe_transient_local: True

  obstacle_layer:
    plugin: nav2_costmap_2d::ObstacleLayer
    observation_sources: scan
    scan:
      topic: /scan
      max_obstacle_height: 2.0
      clearing: True
      marking: True

  inflation_layer:
    plugin: nav2_costmap_2d::InflationLayer
    cost_scaling_factor: 3.0
    inflation_radius: 0.55
```

## Localization with AMCL

### Adaptive Monte Carlo Localization

AMCL estimates robot pose using particle filters:

- **Particle Filter**: Represents pose belief as particle cloud
- **Motion Model**: Predicts particles based on odometry
- **Sensor Model**: Weights particles based on sensor data
- **Resampling**: Focuses particles on likely poses
- **Adaptive**: Adjusts particle count based on uncertainty

### AMCL Configuration

```yaml
# amcl_params.yaml
amcl:
  ros__parameters:
    use_sim_time: False
    alpha1: 0.2  # Rotational noise from rotation
    alpha2: 0.2  # Rotational noise from translation
    alpha3: 0.2  # Translational noise from translation
    alpha4: 0.2  # Translational noise from rotation
    alpha5: 0.2  # Translation-related noise parameter

    base_frame_id: "base_link"
    beam_skip_distance: 0.5
    beam_skip_error_threshold: 0.9
    beam_skip_threshold: 0.3

    global_frame_id: "map"
    lambda_short: 0.1
    laser_likelihood_max_dist: 2.0
    laser_max_range: 100.0
    laser_min_range: -1.0
    laser_model_type: "likelihood_field"

    max_beams: 60
    max_particles: 2000
    min_particles: 500

    odom_frame_id: "odom"
    pf_err: 0.05
    pf_z: 0.99

    recovery_alpha_fast: 0.0
    recovery_alpha_slow: 0.0

    resample_interval: 1

    robot_model_type: "nav2_amcl::DifferentialMotionModel"

    save_pose_rate: 0.5

    sigma_hit: 0.2

    tf_broadcast: true

    transform_tolerance: 1.0

    update_min_a: 0.2  # Minimum rotation for update
    update_min_d: 0.25  # Minimum translation for update

    z_hit: 0.5
    z_max: 0.05
    z_rand: 0.5
    z_short: 0.05
```

### Setting Initial Pose

```python
from geometry_msgs.msg import PoseWithCovarianceStamped

class InitialPosePublisher(Node):
    def __init__(self):
        super().__init__('initial_pose_publisher')

        self.publisher = self.create_publisher(
            PoseWithCovarianceStamped,
            '/initialpose',
            10
        )

    def set_initial_pose(self, x, y, theta):
        """Set the initial pose of the robot."""
        msg = PoseWithCovarianceStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'map'

        # Position
        msg.pose.pose.position.x = x
        msg.pose.pose.position.y = y
        msg.pose.pose.position.z = 0.0

        # Orientation (quaternion from yaw)
        from tf_transformations import quaternion_from_euler
        quat = quaternion_from_euler(0, 0, theta)
        msg.pose.pose.orientation.x = quat[0]
        msg.pose.pose.orientation.y = quat[1]
        msg.pose.pose.orientation.z = quat[2]
        msg.pose.pose.orientation.w = quat[3]

        # Covariance (6x6 matrix, row-major)
        # High uncertainty initially
        msg.pose.covariance[0] = 0.25  # x variance
        msg.pose.covariance[7] = 0.25  # y variance
        msg.pose.covariance[35] = 0.06853891945200942  # yaw variance

        self.publisher.publish(msg)
        self.get_logger().info(f'Set initial pose: ({x}, {y}, {theta})')
```

## Path Planning

### Global Planner

Computes optimal path from start to goal:

**Available Planners**:
- **NavFn**: Fast, Dijkstra-based planner
- **SmacPlanner**: State lattice planner with kinematic constraints
- **ThetaStar**: Any-angle planner for smoother paths

### SmacPlanner Configuration

```yaml
# planner_server_params.yaml
planner_server:
  ros__parameters:
    expected_planner_frequency: 20.0
    use_sim_time: False
    planner_plugins: ["GridBased"]

    GridBased:
      plugin: "nav2_smac_planner/SmacPlannerHybrid"
      downsample_costmap: false
      downsampling_factor: 1
      tolerance: 0.25
      allow_unknown: true
      max_iterations: 1000000
      max_on_approach_iterations: 1000
      max_planning_time: 5.0
      motion_model_for_search: "DUBIN"  # Or "REEDS_SHEPP" for reverse
      angle_quantization_bins: 72
      analytic_expansion_ratio: 3.5
      analytic_expansion_max_length: 3.0
      minimum_turning_radius: 0.40
      reverse_penalty: 2.0
      change_penalty: 0.0
      non_straight_penalty: 1.2
      cost_penalty: 2.0
      retrospective_penalty: 0.015
      lookup_table_size: 20.0
      cache_obstacle_heuristic: false
      smooth_path: True
```

### Requesting a Path Programmatically

```python
from nav2_msgs.action import ComputePathToPose
from rclpy.action import ActionClient
from geometry_msgs.msg import PoseStamped

class PathPlannerClient(Node):
    def __init__(self):
        super().__init__('path_planner_client')

        self.action_client = ActionClient(
            self,
            ComputePathToPose,
            'compute_path_to_pose'
        )

    def send_goal(self, x, y, theta):
        """Request a path to the goal pose."""
        goal_msg = ComputePathToPose.Goal()

        # Set goal pose
        goal_msg.goal.header.stamp = self.get_clock().now().to_msg()
        goal_msg.goal.header.frame_id = 'map'
        goal_msg.goal.pose.position.x = x
        goal_msg.goal.pose.position.y = y

        from tf_transformations import quaternion_from_euler
        quat = quaternion_from_euler(0, 0, theta)
        goal_msg.goal.pose.orientation.z = quat[2]
        goal_msg.goal.pose.orientation.w = quat[3]

        # Set planner to use
        goal_msg.planner_id = 'GridBased'
        goal_msg.use_start = False  # Use current pose

        self.action_client.wait_for_server()

        send_goal_future = self.action_client.send_goal_async(goal_msg)
        send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected')
            return

        self.get_logger().info('Goal accepted')

        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Path received with {len(result.path.poses)} poses')
```

## Path Following (Controller)

### Local Controller

Follows the global path while avoiding obstacles:

**Available Controllers**:
- **DWB (Dynamic Window Approach)**: Fast, real-time obstacle avoidance
- **TEB (Timed Elastic Band)**: Smooth trajectories with time optimization
- **RPP (Regulated Pure Pursuit)**: Simple, stable path following

### DWB Controller Configuration

```yaml
# controller_server_params.yaml
controller_server:
  ros__parameters:
    use_sim_time: False
    controller_frequency: 20.0
    min_x_velocity_threshold: 0.001
    min_y_velocity_threshold: 0.5
    min_theta_velocity_threshold: 0.001
    failure_tolerance: 0.3
    progress_checker_plugin: "progress_checker"
    goal_checker_plugins: ["general_goal_checker"]
    controller_plugins: ["FollowPath"]

    progress_checker:
      plugin: "nav2_controller::SimpleProgressChecker"
      required_movement_radius: 0.5
      movement_time_allowance: 10.0

    general_goal_checker:
      stateful: True
      plugin: "nav2_controller::SimpleGoalChecker"
      xy_goal_tolerance: 0.25
      yaw_goal_tolerance: 0.25

    FollowPath:
      plugin: "dwb_core::DWBLocalPlanner"
      debug_trajectory_details: True
      min_vel_x: 0.0
      min_vel_y: 0.0
      max_vel_x: 0.26
      max_vel_y: 0.0
      max_vel_theta: 1.0
      min_speed_xy: 0.0
      max_speed_xy: 0.26
      min_speed_theta: 0.0
      acc_lim_x: 2.5
      acc_lim_y: 0.0
      acc_lim_theta: 3.2
      decel_lim_x: -2.5
      decel_lim_y: 0.0
      decel_lim_theta: -3.2
      vx_samples: 20
      vy_samples: 5
      vtheta_samples: 20
      sim_time: 1.7
      linear_granularity: 0.05
      angular_granularity: 0.025
      transform_tolerance: 0.2
      xy_goal_tolerance: 0.25
      trans_stopped_velocity: 0.25
      short_circuit_trajectory_evaluation: True
      stateful: True
      critics: ["RotateToGoal", "Oscillation", "BaseObstacle", "GoalAlign", "PathAlign", "PathDist", "GoalDist"]
      BaseObstacle.scale: 0.02
      PathAlign.scale: 32.0
      PathAlign.forward_point_distance: 0.1
      GoalAlign.scale: 24.0
      GoalAlign.forward_point_distance: 0.1
      PathDist.scale: 32.0
      GoalDist.scale: 24.0
      RotateToGoal.scale: 32.0
      RotateToGoal.slowing_factor: 5.0
      RotateToGoal.lookahead_time: -1.0
```

## Behavior Trees

### What are Behavior Trees?

Behavior Trees orchestrate navigation behaviors:

- **Modular**: Compose complex behaviors from simple nodes
- **Reactive**: Respond to changing conditions
- **Reusable**: Share behaviors across missions
- **Debuggable**: Visualize execution in real-time

### BehaviorTree Nodes

**Control Nodes**:
- **Sequence**: Execute children in order (AND logic)
- **Fallback**: Try children until one succeeds (OR logic)
- **Parallel**: Execute children simultaneously

**Action Nodes**:
- **ComputePathToPose**: Plan path to goal
- **FollowPath**: Execute path
- **Spin**: Rotate in place
- **BackUp**: Move backward

**Condition Nodes**:
- **GoalReached**: Check if at goal
- **IsBatteryLow**: Check battery level
- **IsStuck**: Detect if robot is stuck

### Default Navigation BT

```xml
<root main_tree_to_execute="MainTree">
  <BehaviorTree ID="MainTree">
    <RecoveryNode number_of_retries="6" name="NavigateRecovery">
      <PipelineSequence name="NavigateWithReplanning">
        <RateController hz="1.0">
          <RecoveryNode number_of_retries="1" name="ComputePathToPose">
            <ComputePathToPose goal="{goal}" path="{path}" planner_id="GridBased"/>
            <ClearEntireCostmap name="ClearGlobalCostmap-Context" service_name="global_costmap/clear_entirely_global_costmap"/>
          </RecoveryNode>
        </RateController>
        <RecoveryNode number_of_retries="1" name="FollowPath">
          <FollowPath path="{path}" controller_id="FollowPath"/>
          <ClearEntireCostmap name="ClearLocalCostmap-Context" service_name="local_costmap/clear_entirely_local_costmap"/>
        </RecoveryNode>
      </PipelineSequence>
      <ReactiveFallback name="RecoveryFallback">
        <GoalUpdated/>
        <SequenceStar name="RecoveryActions">
          <ClearEntireCostmap name="ClearLocalCostmap-Subtree" service_name="local_costmap/clear_entirely_local_costmap"/>
          <ClearEntireCostmap name="ClearGlobalCostmap-Subtree" service_name="global_costmap/clear_entirely_global_costmap"/>
          <Spin spin_dist="1.57"/>
          <Wait wait_duration="5"/>
          <BackUp backup_dist="0.30" backup_speed="0.05"/>
        </SequenceStar>
      </ReactiveFallback>
    </RecoveryNode>
  </BehaviorTree>
</root>
```

## Navigation Actions

### NavigateToPose Action

The primary navigation interface:

```python
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient
from geometry_msgs.msg import PoseStamped

class Nav2Client(Node):
    def __init__(self):
        super().__init__('nav2_client')

        self.nav_to_pose_client = ActionClient(
            self,
            NavigateToPose,
            'navigate_to_pose'
        )

    def navigate_to_pose(self, x, y, theta):
        """Navigate to a specific pose."""
        goal_msg = NavigateToPose.Goal()

        goal_msg.pose.header.frame_id = 'map'
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()

        goal_msg.pose.pose.position.x = x
        goal_msg.pose.pose.position.y = y
        goal_msg.pose.pose.position.z = 0.0

        from tf_transformations import quaternion_from_euler
        quat = quaternion_from_euler(0, 0, theta)
        goal_msg.pose.pose.orientation.x = quat[0]
        goal_msg.pose.pose.orientation.y = quat[1]
        goal_msg.pose.pose.orientation.z = quat[2]
        goal_msg.pose.pose.orientation.w = quat[3]

        self.nav_to_pose_client.wait_for_server()

        self.get_logger().info(f'Navigating to ({x}, {y}, {theta})')

        send_goal_future = self.nav_to_pose_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback
        )

        send_goal_future.add_done_callback(self.goal_response_callback)

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(
            f'Distance remaining: {feedback.distance_remaining:.2f}m'
        )

    def goal_response_callback(self, future):
        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().error('Goal rejected')
            return

        self.get_logger().info('Goal accepted')

        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        status = future.result().status

        if status == 4:  # SUCCEEDED
            self.get_logger().info('Navigation succeeded!')
        else:
            self.get_logger().warn(f'Navigation failed with status: {status}')
```

### FollowWaypoints Action

Navigate through a sequence of waypoints:

```python
from nav2_msgs.action import FollowWaypoints

class WaypointFollower(Node):
    def __init__(self):
        super().__init__('waypoint_follower')

        self.waypoint_client = ActionClient(
            self,
            FollowWaypoints,
            'follow_waypoints'
        )

    def follow_waypoints(self, waypoints):
        """
        Navigate through a list of waypoints.

        Args:
            waypoints: List of (x, y, theta) tuples
        """
        goal_msg = FollowWaypoints.Goal()

        for x, y, theta in waypoints:
            pose = PoseStamped()
            pose.header.frame_id = 'map'
            pose.header.stamp = self.get_clock().now().to_msg()

            pose.pose.position.x = x
            pose.pose.position.y = y

            from tf_transformations import quaternion_from_euler
            quat = quaternion_from_euler(0, 0, theta)
            pose.pose.orientation.z = quat[2]
            pose.pose.orientation.w = quat[3]

            goal_msg.poses.append(pose)

        self.waypoint_client.wait_for_server()
        self.waypoint_client.send_goal_async(goal_msg)
```

## Complete Nav2 Launch File

### Python Launch File

```python
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    # Package directories
    pkg_share = get_package_share_directory('my_robot_nav')
    nav2_bringup_dir = get_package_share_directory('nav2_bringup')

    # Configuration files
    map_file = os.path.join(pkg_share, 'maps', 'my_map.yaml')
    nav2_params = os.path.join(pkg_share, 'config', 'nav2_params.yaml')
    rviz_config = os.path.join(pkg_share, 'rviz', 'nav2.rviz')

    # Map Server
    map_server = Node(
        package='nav2_map_server',
        executable='map_server',
        name='map_server',
        output='screen',
        parameters=[{
            'yaml_filename': map_file,
            'use_sim_time': False
        }]
    )

    # AMCL
    amcl = Node(
        package='nav2_amcl',
        executable='amcl',
        name='amcl',
        output='screen',
        parameters=[nav2_params]
    )

    # Lifecycle manager for map server and AMCL
    lifecycle_manager_localization = Node(
        package='nav2_lifecycle_manager',
        executable='lifecycle_manager',
        name='lifecycle_manager_localization',
        output='screen',
        parameters=[{
            'use_sim_time': False,
            'autostart': True,
            'node_names': ['map_server', 'amcl']
        }]
    )

    # Nav2 bringup (planner, controller, behavior tree)
    nav2_bringup = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            os.path.join(nav2_bringup_dir, 'launch', 'navigation_launch.py')
        ]),
        launch_arguments={
            'params_file': nav2_params,
            'use_sim_time': 'False'
        }.items()
    )

    # RViz
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config],
        output='screen'
    )

    return LaunchDescription([
        map_server,
        amcl,
        lifecycle_manager_localization,
        nav2_bringup,
        rviz
    ])
```

## Tuning and Optimization

### Performance Tuning Tips

**Localization**:
- Increase particles if localization is unstable
- Tune motion model parameters (alpha1-5) to match robot
- Adjust update thresholds based on robot speed

**Planning**:
- Choose appropriate planner for robot kinematics
- Adjust tolerance for goal position/orientation
- Tune timeout values for environment complexity

**Control**:
- Match velocity limits to robot capabilities
- Tune acceleration limits for smooth motion
- Adjust trajectory scoring weights for desired behavior

### Common Issues and Solutions

**Robot Gets Stuck**:
- Increase inflation radius in costmap
- Enable recovery behaviors
- Tune obstacle layer parameters

**Jerky Motion**:
- Increase sim_time in controller
- Reduce velocity samples
- Enable path smoothing

**Localization Drift**:
- Add more particles to AMCL
- Improve odometry calibration
- Use better sensor data (more features)

## Humanoid Navigation Considerations

### Bipedal Challenges

Humanoid robots face unique navigation challenges:

- **Stability**: Must maintain balance while navigating
- **Footstep Planning**: Discrete foot placements
- **Terrain Awareness**: Step over obstacles
- **Speed Limits**: Slower than wheeled robots
- **Recovery**: Different recovery behaviors needed

### Humanoid-Specific Configuration

```yaml
# Humanoid-specific controller parameters
controller_server:
  ros__parameters:
    FollowPath:
      max_vel_x: 0.15  # Slower for stability
      max_vel_theta: 0.5  # Limited rotation speed
      acc_lim_x: 0.5  # Gentle acceleration
      acc_lim_theta: 0.8

      # Require precise goal positioning for foot placement
      xy_goal_tolerance: 0.10
      yaw_goal_tolerance: 0.15

      # Longer simulation time for stability verification
      sim_time: 2.5
```

## Debugging and Visualization

### RViz Displays for Navigation

Essential RViz displays:

- **Map**: Static map from map server
- **Global Costmap**: Planning costmap
- **Local Costmap**: Local obstacle avoidance
- **Global Plan**: Path from planner
- **Local Plan**: Controller trajectory
- **Particle Cloud**: AMCL particles
- **Robot Footprint**: Robot outline
- **LaserScan**: Sensor data

### Command-Line Tools

```bash
# Check if navigation nodes are running
ros2 node list

# Monitor navigation status
ros2 topic echo /navigate_to_pose/_action/status

# View costmap
ros2 run nav2_costmap_2d nav2_costmap_2d_markers voxel_grid:=global_costmap/voxel_grid visualization_marker:=global_costmap_marker

# Send a goal from command line
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "{pose: {header: {frame_id: 'map'}, pose: {position: {x: 2.0, y: 1.0, z: 0.0}}}}"

# View planner output
ros2 topic echo /plan

# Monitor controller commands
ros2 topic echo /cmd_vel
```

## Best Practices

### Navigation Guidelines

- **Start Simple**: Use default parameters, tune incrementally
- **Validate Localization**: Ensure good localization before navigation
- **Test Recovery**: Verify recovery behaviors work
- **Monitor Performance**: Track success rate and completion time
- **Safety First**: Set conservative limits initially

### Performance Optimization

- **Costmap Resolution**: Balance accuracy vs. computation
- **Update Frequency**: Match sensor data rate
- **Planning Frequency**: Adapt to environment dynamics
- **Controller Frequency**: Higher for fast robots (20-50 Hz)

### Real-World Deployment

- **Environment Mapping**: Create accurate, up-to-date maps
- **Parameter Persistence**: Save tuned parameters
- **Failure Handling**: Implement robust error recovery
- **Human Awareness**: Respect personal space
- **Battery Management**: Return to charge station autonomously

## Summary

The Nav2 stack provides a complete, production-ready navigation solution for ROS 2 robots. From localization to path planning to obstacle avoidance, Nav2 enables autonomous navigation in complex environments. Understanding the architecture, components, and configuration of Nav2 is essential for deploying mobile robots and humanoid robots that can navigate safely and efficiently. Proper tuning and testing ensure reliable navigation performance in real-world applications.

---

**Previous**: [Chapter 2.5: TF2 and URDF](./05-tf2-urdf.md) | **Next**: [Chapter 2.7: Perception and Computer Vision](./07-perception.md)

:::info
This chapter was generated using the robotics-textbook-writer agent with a focus on technical accuracy and ROS 2 Humble compatibility for intermediate-level learners in humanoid robotics.
:::
