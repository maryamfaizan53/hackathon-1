# Chapter 2.4: Parameters and Launch Files

**Module 2: ROS 2**

---

## Introduction to Parameters and Launch

Parameters and launch files are essential tools for configuring and managing ROS 2 systems. Parameters enable runtime configuration without code changes, while launch files orchestrate complex multi-node systems. Together, they provide powerful capabilities for managing robotic applications at scale.

## ROS 2 Parameters

### What are Parameters?
Parameters are configuration values associated with nodes:

- **Runtime Configuration**: Change behavior without recompiling
- **Typed Values**: Integer, double, string, boolean, arrays
- **Dynamic Reconfiguration**: Update parameters while nodes are running
- **Persistent Storage**: Save and load from YAML files
- **Hierarchical Naming**: Organized in namespaces

### Parameter Types
ROS 2 supports several parameter types:

- **Integer**: Whole numbers (int64)
- **Double**: Floating-point numbers (float64)
- **String**: Text values
- **Boolean**: True/false values
- **Arrays**: Lists of integers, doubles, strings, or booleans

## Declaring Parameters in Python

### Basic Parameter Declaration
```python
from rclpy.node import Node

class ParameterNode(Node):
    def __init__(self):
        super().__init__('parameter_node')

        # Declare parameters with default values
        self.declare_parameter('robot_name', 'my_robot')
        self.declare_parameter('max_speed', 1.0)
        self.declare_parameter('use_sim_time', False)

        # Get parameter values
        robot_name = self.get_parameter('robot_name').value
        max_speed = self.get_parameter('max_speed').value

        self.get_logger().info(f'Robot name: {robot_name}')
        self.get_logger().info(f'Max speed: {max_speed}')
```

### Parameter with Description
```python
from rcl_interfaces.msg import ParameterDescriptor

self.declare_parameter(
    'max_speed',
    1.0,
    ParameterDescriptor(
        description='Maximum velocity in m/s',
        additional_constraints='Must be positive'
    )
)
```

### Parameter Callbacks
Monitor parameter changes:

```python
from rclpy.node import Node

class DynamicParameterNode(Node):
    def __init__(self):
        super().__init__('dynamic_parameter_node')

        self.declare_parameter('update_rate', 10.0)

        # Add callback for parameter changes
        self.add_on_set_parameters_callback(self.parameter_callback)

    def parameter_callback(self, params):
        for param in params:
            if param.name == 'update_rate':
                self.get_logger().info(
                    f'Update rate changed to: {param.value}')

        # Return successful
        from rcl_interfaces.msg import SetParametersResult
        return SetParametersResult(successful=True)
```

## Declaring Parameters in C++

### Basic Parameter Declaration
```cpp
#include "rclcpp/rclcpp.hpp"

class ParameterNode : public rclcpp::Node
{
public:
  ParameterNode() : Node("parameter_node")
  {
    // Declare parameters with default values
    this->declare_parameter("robot_name", "my_robot");
    this->declare_parameter("max_speed", 1.0);
    this->declare_parameter("use_sim_time", false);

    // Get parameter values
    std::string robot_name = this->get_parameter("robot_name").as_string();
    double max_speed = this->get_parameter("max_speed").as_double();

    RCLCPP_INFO(this->get_logger(), "Robot name: %s", robot_name.c_str());
    RCLCPP_INFO(this->get_logger(), "Max speed: %f", max_speed);
  }
};
```

### Parameter Callbacks in C++
```cpp
class DynamicParameterNode : public rclcpp::Node
{
public:
  DynamicParameterNode() : Node("dynamic_parameter_node")
  {
    this->declare_parameter("update_rate", 10.0);

    // Add callback for parameter changes
    param_callback_handle_ = this->add_on_set_parameters_callback(
      std::bind(&DynamicParameterNode::parametersCallback, this,
                std::placeholders::_1));
  }

private:
  rcl_interfaces::msg::SetParametersResult parametersCallback(
    const std::vector<rclcpp::Parameter> &parameters)
  {
    rcl_interfaces::msg::SetParametersResult result;
    result.successful = true;

    for (const auto &param : parameters) {
      if (param.get_name() == "update_rate") {
        RCLCPP_INFO(this->get_logger(), "Update rate changed to: %f",
                    param.as_double());
      }
    }

    return result;
  }

  rclcpp::node_interfaces::OnSetParametersCallbackHandle::SharedPtr
    param_callback_handle_;
};
```

## Parameter Files

### YAML Parameter Files
Parameters can be stored in YAML files:

```yaml
# robot_params.yaml
parameter_node:
  ros__parameters:
    robot_name: "humanoid_01"
    max_speed: 2.5
    use_sim_time: false
    wheel_radius: 0.1
    joint_names: ["shoulder", "elbow", "wrist"]
```

### Loading Parameters from File
```bash
# Load parameters when starting node
ros2 run package_name node_name --ros-args --params-file robot_params.yaml
```

### Namespace Organization
```yaml
# Hierarchical parameter organization
robot_controller:
  ros__parameters:
    gains:
      kp: 1.0
      ki: 0.1
      kd: 0.01
    limits:
      max_velocity: 2.0
      max_acceleration: 1.0
```

## Command-Line Tools

### Parameter Commands
```bash
# List all parameters for a node
ros2 param list /node_name

# Get a parameter value
ros2 param get /node_name parameter_name

# Set a parameter value
ros2 param set /node_name parameter_name value

# Dump all parameters to file
ros2 param dump /node_name > params.yaml

# Load parameters from file
ros2 param load /node_name params.yaml

# Delete a parameter
ros2 param delete /node_name parameter_name
```

## ROS 2 Launch Files

### Purpose of Launch Files
Launch files provide:

- **Multi-Node Launching**: Start multiple nodes simultaneously
- **Parameter Configuration**: Set parameters for nodes
- **Argument Handling**: Accept command-line arguments
- **Conditional Logic**: Launch nodes based on conditions
- **Node Composition**: Configure intra-process communication
- **Environment Setup**: Set environment variables

### Launch File Formats
ROS 2 supports three launch file formats:

- **Python**: Most flexible, programmatic control
- **XML**: Declarative, simpler for basic use cases
- **YAML**: Simplest, limited functionality

## Python Launch Files

### Basic Python Launch File
```python
# basic_launch.py
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_package',
            executable='my_node',
            name='my_node',
            output='screen'
        )
    ])
```

### Launch Multiple Nodes
```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_package',
            executable='sensor_node',
            name='sensor',
            output='screen'
        ),
        Node(
            package='my_package',
            executable='controller_node',
            name='controller',
            output='screen'
        ),
        Node(
            package='my_package',
            executable='actuator_node',
            name='actuator',
            output='screen'
        )
    ])
```

### Parameters in Launch Files
```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_package',
            executable='my_node',
            name='my_node',
            parameters=[{
                'robot_name': 'humanoid_01',
                'max_speed': 2.5,
                'update_rate': 50.0
            }]
        )
    ])
```

### Loading Parameters from File
```python
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    config = os.path.join(
        get_package_share_directory('my_package'),
        'config',
        'params.yaml'
    )

    return LaunchDescription([
        Node(
            package='my_package',
            executable='my_node',
            name='my_node',
            parameters=[config]
        )
    ])
```

## Launch Arguments

### Declaring Launch Arguments
```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    # Declare launch arguments
    robot_name_arg = DeclareLaunchArgument(
        'robot_name',
        default_value='humanoid_01',
        description='Name of the robot'
    )

    use_sim_time_arg = DeclareLaunchArgument(
        'use_sim_time',
        default_value='false',
        description='Use simulation time'
    )

    # Use launch arguments
    return LaunchDescription([
        robot_name_arg,
        use_sim_time_arg,
        Node(
            package='my_package',
            executable='my_node',
            name='my_node',
            parameters=[{
                'robot_name': LaunchConfiguration('robot_name'),
                'use_sim_time': LaunchConfiguration('use_sim_time')
            }]
        )
    ])
```

### Using Launch Arguments
```bash
# Pass arguments to launch file
ros2 launch my_package my_launch.py robot_name:=humanoid_02 use_sim_time:=true
```

## Advanced Launch Features

### Conditional Node Launching
```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('use_rviz', default_value='true'),

        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            condition=IfCondition(LaunchConfiguration('use_rviz'))
        )
    ])
```

### Namespaces and Remapping
```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_package',
            executable='my_node',
            name='my_node',
            namespace='robot1',  # Add namespace
            remappings=[
                ('input_topic', 'sensor_data'),
                ('output_topic', 'commands')
            ]
        )
    ])
```

### Including Other Launch Files
```python
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    other_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            os.path.join(
                get_package_share_directory('other_package'),
                'launch',
                'other_launch.py'
            )
        ])
    )

    return LaunchDescription([
        other_launch,
        # Additional nodes...
    ])
```

### Event Handlers
```python
from launch import LaunchDescription
from launch.actions import RegisterEventHandler
from launch.event_handlers import OnProcessStart, OnProcessExit
from launch_ros.actions import Node

def generate_launch_description():
    sensor_node = Node(
        package='my_package',
        executable='sensor_node',
        name='sensor'
    )

    controller_node = Node(
        package='my_package',
        executable='controller_node',
        name='controller'
    )

    # Start controller only after sensor starts
    start_controller_handler = RegisterEventHandler(
        OnProcessStart(
            target_action=sensor_node,
            on_start=[controller_node]
        )
    )

    return LaunchDescription([
        sensor_node,
        start_controller_handler
    ])
```

## XML Launch Files

### Basic XML Launch File
```xml
<!-- basic_launch.xml -->
<launch>
  <node pkg="my_package" exec="my_node" name="my_node" output="screen">
    <param name="robot_name" value="humanoid_01"/>
    <param name="max_speed" value="2.5"/>
  </node>
</launch>
```

### XML with Arguments
```xml
<launch>
  <arg name="robot_name" default="humanoid_01"/>
  <arg name="use_sim_time" default="false"/>

  <node pkg="my_package" exec="my_node" name="my_node">
    <param name="robot_name" value="$(var robot_name)"/>
    <param name="use_sim_time" value="$(var use_sim_time)"/>
  </node>
</launch>
```

## Best Practices

### Parameter Design
- **Meaningful Names**: Use descriptive parameter names
- **Documentation**: Provide parameter descriptions
- **Validation**: Validate parameter values in callbacks
- **Defaults**: Provide sensible default values
- **Organization**: Group related parameters

### Launch File Design
- **Modularity**: Break complex launches into smaller files
- **Arguments**: Use arguments for configuration flexibility
- **Documentation**: Comment launch file logic
- **Error Handling**: Handle missing packages or files
- **Namespaces**: Use namespaces for multi-robot systems

### Configuration Management
- **Version Control**: Store parameter files in version control
- **Environment-Specific**: Separate configs for dev/test/production
- **Documentation**: Document parameter purposes and valid ranges
- **Validation**: Validate parameter files before deployment

## Debugging

### Parameter Debugging
```bash
# Check if parameter exists
ros2 param list /node_name | grep parameter_name

# Monitor parameter changes
ros2 param describe /node_name parameter_name

# Dump and compare parameters
ros2 param dump /node_name > current_params.yaml
diff current_params.yaml expected_params.yaml
```

### Launch File Debugging
```bash
# Show launch file info
ros2 launch --show-args my_package my_launch.py

# List all launched nodes
ros2 node list

# Check node output
ros2 node info /node_name

# View launch file structure
ros2 launch --print my_package my_launch.py
```

## Summary

Parameters and launch files are essential tools for managing ROS 2 systems. Parameters enable flexible runtime configuration, while launch files orchestrate complex multi-node systems. Understanding how to effectively use parameters and launch files is crucial for building maintainable, configurable robotic applications for humanoid robots and other complex systems.

---

**Previous**: [Chapter 2.3: Services and Actions](./03-services-actions.md) | **Next**: [Chapter 2.5: TF2 and URDF](./05-tf2-urdf.md)

:::info
This chapter was generated using the robotics-textbook-writer agent with a focus on technical accuracy and ROS 2 Humble compatibility for intermediate-level learners in humanoid robotics.
:::