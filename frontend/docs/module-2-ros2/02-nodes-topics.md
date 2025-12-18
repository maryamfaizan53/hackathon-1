# Chapter 2.2: Nodes and Topics

**Module 2: ROS 2**

---

## Introduction to Nodes and Topics

Nodes and topics form the fundamental communication pattern in ROS 2. Understanding how to create nodes and use topics for publish-subscribe communication is essential for building any ROS 2 application. This chapter explores the practical implementation of nodes and topics with examples in both Python and C++.

## ROS 2 Nodes

### What is a Node?
A node is a process that performs computation:

- **Single Purpose**: Each node should have a well-defined responsibility
- **Modular**: Nodes can be developed and tested independently
- **Reusable**: Nodes can be composed into larger systems
- **Distributed**: Nodes can run on different machines

### Node Naming
Every node has a unique name in its namespace:

- **Unique Identifier**: Used for discovery and communication
- **Namespaces**: Hierarchical organization of nodes
- **Remapping**: Names can be changed at launch time
- **Conventions**: Lowercase with underscores (e.g., `camera_driver`)

## Creating Nodes in Python

### Basic Python Node
```python
import rclpy
from rclpy.node import Node

class MinimalNode(Node):
    def __init__(self):
        super().__init__('minimal_node')
        self.get_logger().info('Node has been started')

def main(args=None):
    rclpy.init(args=args)
    node = MinimalNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Key Components
- **rclpy.init()**: Initialize the ROS 2 Python client library
- **Node class**: Base class for all ROS 2 nodes
- **rclpy.spin()**: Keep the node alive and process callbacks
- **destroy_node()**: Clean up node resources
- **rclpy.shutdown()**: Shutdown the ROS 2 client library

## Creating Nodes in C++

### Basic C++ Node
```cpp
#include "rclcpp/rclcpp.hpp"

class MinimalNode : public rclcpp::Node
{
public:
  MinimalNode() : Node("minimal_node")
  {
    RCLCPP_INFO(this->get_logger(), "Node has been started");
  }
};

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  auto node = std::make_shared<MinimalNode>();
  rclcpp::spin(node);
  rclcpp::shutdown();
  return 0;
}
```

### Key Components
- **rclcpp::init()**: Initialize the ROS 2 C++ client library
- **Node inheritance**: Derive from rclcpp::Node
- **std::make_shared**: Create shared pointer to node
- **rclcpp::spin()**: Process callbacks until shutdown
- **rclcpp::shutdown()**: Clean up ROS 2 resources

## Topics and Messages

### Topic Communication Model
Topics implement publish-subscribe communication:

- **Publishers**: Nodes that send messages to topics
- **Subscribers**: Nodes that receive messages from topics
- **Many-to-Many**: Multiple publishers and subscribers per topic
- **Asynchronous**: No blocking between publishers and subscribers
- **Decoupled**: Publishers and subscribers don't need to know about each other

### Message Types
ROS 2 uses strongly-typed messages:

- **Standard Messages**: Common types in std_msgs
- **Common Messages**: sensor_msgs, geometry_msgs, nav_msgs
- **Custom Messages**: User-defined message types
- **Message Definition**: .msg files define message structure

## Publishing Topics

### Python Publisher Example
```python
from rclpy.node import Node
from std_msgs.msg import String

class PublisherNode(Node):
    def __init__(self):
        super().__init__('publisher_node')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.counter = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello World: {self.counter}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.counter += 1
```

### Key Publisher Concepts
- **create_publisher()**: Creates a publisher object
- **Topic name**: String identifier for the topic
- **Queue size**: Number of messages to buffer (10 in example)
- **publish()**: Send a message to the topic
- **Timer**: Periodic callback for publishing

### C++ Publisher Example
```cpp
class PublisherNode : public rclcpp::Node
{
public:
  PublisherNode() : Node("publisher_node"), counter_(0)
  {
    publisher_ = this->create_publisher<std_msgs::msg::String>("topic", 10);
    timer_ = this->create_wall_timer(
      std::chrono::milliseconds(500),
      std::bind(&PublisherNode::timer_callback, this));
  }

private:
  void timer_callback()
  {
    auto message = std_msgs::msg::String();
    message.data = "Hello World: " + std::to_string(counter_++);
    RCLCPP_INFO(this->get_logger(), "Publishing: '%s'", message.data.c_str());
    publisher_->publish(message);
  }

  rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
  size_t counter_;
};
```

## Subscribing to Topics

### Python Subscriber Example
```python
from rclpy.node import Node
from std_msgs.msg import String

class SubscriberNode(Node):
    def __init__(self):
        super().__init__('subscriber_node')
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')
```

### Key Subscriber Concepts
- **create_subscription()**: Creates a subscriber object
- **Callback function**: Called when messages arrive
- **Message parameter**: Received message passed to callback
- **Queue size**: Buffer for incoming messages

### C++ Subscriber Example
```cpp
class SubscriberNode : public rclcpp::Node
{
public:
  SubscriberNode() : Node("subscriber_node")
  {
    subscription_ = this->create_subscription<std_msgs::msg::String>(
      "topic", 10,
      std::bind(&SubscriberNode::topic_callback, this, std::placeholders::_1));
  }

private:
  void topic_callback(const std_msgs::msg::String::SharedPtr msg)
  {
    RCLCPP_INFO(this->get_logger(), "I heard: '%s'", msg->data.c_str());
  }

  rclcpp::Subscription<std_msgs::msg::String>::SharedPtr subscription_;
};
```

## Quality of Service (QoS) for Topics

### QoS Configuration
Publishers and subscribers can specify QoS policies:

```python
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

qos_profile = QoSProfile(
    reliability=ReliabilityPolicy.RELIABLE,
    durability=DurabilityPolicy.TRANSIENT_LOCAL,
    depth=10
)

self.publisher_ = self.create_publisher(String, 'topic', qos_profile)
```

### Common QoS Profiles
- **Sensor Data**: Best-effort, volatile, small history
- **Parameters**: Reliable, transient-local
- **Services**: Reliable, volatile
- **Default**: Balanced reliability and performance

### QoS Policies Impact
- **Reliability**: Guaranteed delivery vs. best effort
- **Durability**: Late-joining subscribers receive past messages
- **History**: How many messages to keep in buffer
- **Deadline**: Maximum time between messages

## Custom Message Types

### Defining Custom Messages
Create a .msg file (e.g., `Person.msg`):

```
string name
int32 age
float64 height
```

### Using Custom Messages in Python
```python
from my_package.msg import Person

class CustomPublisher(Node):
    def __init__(self):
        super().__init__('custom_publisher')
        self.publisher_ = self.create_publisher(Person, 'person_topic', 10)

    def publish_person(self):
        msg = Person()
        msg.name = "Alice"
        msg.age = 30
        msg.height = 1.75
        self.publisher_.publish(msg)
```

### Message Package Structure
```
my_package/
├── msg/
│   └── Person.msg
├── CMakeLists.txt
└── package.xml
```

## Topic Introspection

### Command-Line Tools
ROS 2 provides tools for inspecting topics:

```bash
# List all active topics
ros2 topic list

# Show topic type
ros2 topic info /topic_name

# Echo messages from a topic
ros2 topic echo /topic_name

# Publish to a topic from command line
ros2 topic pub /topic_name std_msgs/msg/String "{data: 'Hello'}"

# Show topic bandwidth and frequency
ros2 topic hz /topic_name
ros2 topic bw /topic_name
```

### Topic Information
```bash
# Get detailed topic info
ros2 topic info /topic_name -v

# Output:
# Type: std_msgs/msg/String
# Publisher count: 1
# Subscription count: 2
```

## Best Practices

### Node Design
- **Single Responsibility**: Each node should do one thing well
- **Configuration**: Use parameters for runtime configuration
- **Error Handling**: Gracefully handle errors and exceptions
- **Logging**: Use ROS 2 logging instead of print statements

### Topic Design
- **Meaningful Names**: Use descriptive topic names
- **Namespaces**: Organize topics with namespaces
- **Message Frequency**: Consider bandwidth and processing requirements
- **Message Size**: Keep messages reasonably sized

### Performance Considerations
- **Queue Sizes**: Balance memory usage and message loss
- **Callback Duration**: Keep callbacks short to avoid blocking
- **Message Copying**: Avoid unnecessary copying of large messages
- **QoS Settings**: Choose appropriate QoS for your use case

## Common Patterns

### Multiple Publishers/Subscribers
A single node can have multiple publishers and subscribers:

```python
class MultiNode(Node):
    def __init__(self):
        super().__init__('multi_node')

        # Multiple publishers
        self.pub1 = self.create_publisher(String, 'topic1', 10)
        self.pub2 = self.create_publisher(String, 'topic2', 10)

        # Multiple subscribers
        self.sub1 = self.create_subscription(String, 'input1', self.callback1, 10)
        self.sub2 = self.create_subscription(String, 'input2', self.callback2, 10)
```

### Topic Remapping
Remap topic names at runtime:

```bash
# Remap /topic to /new_topic
ros2 run package_name node_name --ros-args -r topic:=new_topic

# Remap multiple topics
ros2 run package_name node_name --ros-args -r topic1:=new1 -r topic2:=new2
```

## Debugging

### Common Issues
1. **No Connection**: Check topic names and QoS compatibility
2. **Message Loss**: Verify queue sizes and QoS reliability
3. **High Latency**: Review callback duration and system load
4. **Memory Issues**: Check queue sizes and message rates

### Debugging Tools
```bash
# Check if nodes are running
ros2 node list

# Check node information
ros2 node info /node_name

# Monitor topic statistics
ros2 topic hz /topic_name
ros2 topic bw /topic_name

# View computational graph
ros2 run rqt_graph rqt_graph
```

## Summary

Nodes and topics are the foundation of ROS 2 communication. Nodes encapsulate functionality in modular, reusable components, while topics provide flexible publish-subscribe communication. Understanding how to create nodes, publish and subscribe to topics, configure QoS policies, and use debugging tools is essential for building effective ROS 2 systems for humanoid robotics and other applications.

---

**Previous**: [Chapter 2.1: ROS 2 Architecture](./01-architecture.md) | **Next**: [Chapter 2.3: Services and Actions](./03-services-actions.md)

:::info
This chapter was generated using the robotics-textbook-writer agent with a focus on technical accuracy and ROS 2 Humble compatibility for intermediate-level learners in humanoid robotics.
:::