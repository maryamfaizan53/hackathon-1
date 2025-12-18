# Chapter 2.3: Services and Actions

**Module 2: ROS 2**

---

## Introduction to Services and Actions

While topics provide asynchronous, many-to-many communication, ROS 2 also provides services and actions for different communication patterns. Services implement synchronous request-response communication, while actions enable asynchronous, goal-oriented tasks with feedback. Understanding when and how to use these patterns is crucial for building sophisticated robotic systems.

## ROS 2 Services

### Service Communication Model
Services implement client-server communication:

- **Request-Response**: Synchronous communication pattern
- **One-to-One**: Single client requests from single server
- **Blocking**: Client waits for server response
- **Use Cases**: Configuration, queries, triggering behaviors

### Service vs. Topic
When to use services instead of topics:

- **Synchronous Needed**: When you need to wait for a response
- **Guaranteed Response**: When you need confirmation of completion
- **Infrequent Communication**: Not suitable for high-frequency data
- **State Queries**: Getting current system state

## Service Definitions

### Service File Structure
Services are defined in .srv files with request and response sections:

```
# AddTwoInts.srv
# Request
int64 a
int64 b
---
# Response
int64 sum
```

### Standard Service Types
ROS 2 provides common service types:

- **std_srvs/srv/Empty**: No request or response data
- **std_srvs/srv/SetBool**: Set a boolean parameter
- **std_srvs/srv/Trigger**: Trigger an action with text response
- **example_interfaces/srv/AddTwoInts**: Example arithmetic service

## Creating Service Servers

### Python Service Server
```python
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class AddTwoIntsServer(Node):
    def __init__(self):
        super().__init__('add_two_ints_server')
        self.srv = self.create_service(
            AddTwoInts,
            'add_two_ints',
            self.add_two_ints_callback)
        self.get_logger().info('Service server has been started')

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(
            f'Incoming request: a={request.a} b={request.b}')
        return response
```

### Key Server Concepts
- **create_service()**: Register a service with the node
- **Service name**: String identifier for the service
- **Callback function**: Processes requests and generates responses
- **Request object**: Contains client's request data
- **Response object**: Populated with result data

### C++ Service Server
```cpp
#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/srv/add_two_ints.hpp"

class AddTwoIntsServer : public rclcpp::Node
{
public:
  AddTwoIntsServer() : Node("add_two_ints_server")
  {
    service_ = this->create_service<example_interfaces::srv::AddTwoInts>(
      "add_two_ints",
      std::bind(&AddTwoIntsServer::handle_add_two_ints, this,
                std::placeholders::_1, std::placeholders::_2));
    RCLCPP_INFO(this->get_logger(), "Service server has been started");
  }

private:
  void handle_add_two_ints(
    const std::shared_ptr<example_interfaces::srv::AddTwoInts::Request> request,
    std::shared_ptr<example_interfaces::srv::AddTwoInts::Response> response)
  {
    response->sum = request->a + request->b;
    RCLCPP_INFO(this->get_logger(), "Incoming request: a=%ld b=%ld",
                request->a, request->b);
  }

  rclcpp::Service<example_interfaces::srv::AddTwoInts>::SharedPtr service_;
};
```

## Creating Service Clients

### Python Service Client (Synchronous)
```python
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class AddTwoIntsClient(Node):
    def __init__(self):
        super().__init__('add_two_ints_client')
        self.client = self.create_client(AddTwoInts, 'add_two_ints')

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting...')

    def send_request(self, a, b):
        request = AddTwoInts.Request()
        request.a = a
        request.b = b

        future = self.client.call_async(request)
        rclpy.spin_until_future_complete(self, future)

        if future.result() is not None:
            return future.result().sum
        else:
            self.get_logger().error('Service call failed')
            return None
```

### Key Client Concepts
- **create_client()**: Create a client for a service
- **wait_for_service()**: Wait for server to become available
- **call_async()**: Send asynchronous request
- **Future**: Object representing pending result
- **spin_until_future_complete()**: Wait for response

### C++ Service Client
```cpp
class AddTwoIntsClient : public rclcpp::Node
{
public:
  AddTwoIntsClient() : Node("add_two_ints_client")
  {
    client_ = this->create_client<example_interfaces::srv::AddTwoInts>(
      "add_two_ints");
  }

  void send_request(int64_t a, int64_t b)
  {
    while (!client_->wait_for_service(std::chrono::seconds(1))) {
      RCLCPP_INFO(this->get_logger(), "Waiting for service...");
    }

    auto request = std::make_shared<example_interfaces::srv::AddTwoInts::Request>();
    request->a = a;
    request->b = b;

    auto result = client_->async_send_request(request);
    if (rclcpp::spin_until_future_complete(this->get_node_base_interface(), result) ==
        rclcpp::FutureReturnCode::SUCCESS)
    {
      RCLCPP_INFO(this->get_logger(), "Result: %ld", result.get()->sum);
    }
  }

private:
  rclcpp::Client<example_interfaces::srv::AddTwoInts>::SharedPtr client_;
};
```

## ROS 2 Actions

### Action Communication Model
Actions implement goal-oriented, long-running tasks:

- **Goal**: Client sends a goal to action server
- **Feedback**: Server provides periodic progress updates
- **Result**: Server returns final result when goal completes
- **Cancelable**: Client can cancel goal mid-execution
- **Asynchronous**: Client doesn't block while goal executes

### Action vs. Service
When to use actions instead of services:

- **Long-Running Tasks**: Navigation, manipulation, complex behaviors
- **Progress Feedback**: Need to monitor task progress
- **Cancelation**: Need ability to stop task mid-execution
- **Preemption**: Need to interrupt with new goals

## Action Definitions

### Action File Structure
Actions are defined in .action files with three sections:

```
# Fibonacci.action
# Goal
int32 order
---
# Result
int32[] sequence
---
# Feedback
int32[] partial_sequence
```

### Standard Action Types
Common action types in ROS 2:

- **nav2_msgs/action/NavigateToPose**: Navigation to a goal pose
- **control_msgs/action/FollowJointTrajectory**: Joint trajectory execution
- **moveit_msgs/action/MoveGroup**: MoveIt motion planning

## Creating Action Servers

### Python Action Server
```python
import rclpy
from rclpy.action import ActionServer
from rclpy.node import Node
from example_interfaces.action import Fibonacci

class FibonacciActionServer(Node):
    def __init__(self):
        super().__init__('fibonacci_action_server')
        self._action_server = ActionServer(
            self,
            Fibonacci,
            'fibonacci',
            self.execute_callback)

    def execute_callback(self, goal_handle):
        self.get_logger().info('Executing goal...')

        # Generate Fibonacci sequence
        feedback_msg = Fibonacci.Feedback()
        feedback_msg.partial_sequence = [0, 1]

        for i in range(1, goal_handle.request.order):
            # Check if goal was canceled
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().info('Goal canceled')
                return Fibonacci.Result()

            # Compute next Fibonacci number
            feedback_msg.partial_sequence.append(
                feedback_msg.partial_sequence[i] +
                feedback_msg.partial_sequence[i-1])

            # Publish feedback
            goal_handle.publish_feedback(feedback_msg)

            # Simulate computation time
            time.sleep(0.5)

        # Return result
        goal_handle.succeed()
        result = Fibonacci.Result()
        result.sequence = feedback_msg.partial_sequence
        return result
```

### Key Action Server Concepts
- **ActionServer()**: Create an action server
- **execute_callback**: Function that processes goals
- **goal_handle**: Object representing the current goal
- **publish_feedback()**: Send progress updates
- **succeed()/canceled()**: Mark goal completion status

### C++ Action Server
```cpp
#include "rclcpp/rclcpp.hpp"
#include "rclcpp_action/rclcpp_action.hpp"
#include "example_interfaces/action/fibonacci.hpp"

class FibonacciActionServer : public rclcpp::Node
{
public:
  using Fibonacci = example_interfaces::action::Fibonacci;
  using GoalHandleFibonacci = rclcpp_action::ServerGoalHandle<Fibonacci>;

  FibonacciActionServer() : Node("fibonacci_action_server")
  {
    action_server_ = rclcpp_action::create_server<Fibonacci>(
      this,
      "fibonacci",
      std::bind(&FibonacciActionServer::handle_goal, this, _1, _2),
      std::bind(&FibonacciActionServer::handle_cancel, this, _1),
      std::bind(&FibonacciActionServer::handle_accepted, this, _1));
  }

private:
  rclcpp_action::GoalResponse handle_goal(
    const rclcpp_action::GoalUUID & uuid,
    std::shared_ptr<const Fibonacci::Goal> goal)
  {
    RCLCPP_INFO(this->get_logger(), "Received goal request");
    return rclcpp_action::GoalResponse::ACCEPT_AND_EXECUTE;
  }

  rclcpp_action::CancelResponse handle_cancel(
    const std::shared_ptr<GoalHandleFibonacci> goal_handle)
  {
    RCLCPP_INFO(this->get_logger(), "Received request to cancel goal");
    return rclcpp_action::CancelResponse::ACCEPT;
  }

  void handle_accepted(const std::shared_ptr<GoalHandleFibonacci> goal_handle)
  {
    std::thread{std::bind(&FibonacciActionServer::execute, this, _1), goal_handle}
      .detach();
  }

  void execute(const std::shared_ptr<GoalHandleFibonacci> goal_handle)
  {
    RCLCPP_INFO(this->get_logger(), "Executing goal");
    auto feedback = std::make_shared<Fibonacci::Feedback>();
    auto result = std::make_shared<Fibonacci::Result>();

    // Execute goal and publish feedback
    // ... implementation details ...

    goal_handle->succeed(result);
  }

  rclcpp_action::Server<Fibonacci>::SharedPtr action_server_;
};
```

## Creating Action Clients

### Python Action Client
```python
from rclpy.action import ActionClient
from rclpy.node import Node
from example_interfaces.action import Fibonacci

class FibonacciActionClient(Node):
    def __init__(self):
        super().__init__('fibonacci_action_client')
        self._action_client = ActionClient(
            self,
            Fibonacci,
            'fibonacci')

    def send_goal(self, order):
        goal_msg = Fibonacci.Goal()
        goal_msg.order = order

        self._action_client.wait_for_server()

        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback)

        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected')
            return

        self.get_logger().info('Goal accepted')
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Result: {result.sequence}')

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(f'Feedback: {feedback.partial_sequence}')
```

### Key Action Client Concepts
- **ActionClient()**: Create an action client
- **send_goal_async()**: Send goal to server
- **feedback_callback**: Receive progress updates
- **goal_response_callback**: Handle goal acceptance/rejection
- **get_result_callback**: Receive final result

## Command-Line Tools

### Service Commands
```bash
# List all available services
ros2 service list

# Show service type
ros2 service type /service_name

# Call a service from command line
ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 5, b: 3}"

# Show service details
ros2 service info /service_name
```

### Action Commands
```bash
# List all available actions
ros2 action list

# Show action type
ros2 action info /action_name

# Send a goal from command line
ros2 action send_goal /fibonacci example_interfaces/action/Fibonacci "{order: 5}"

# Send goal and show feedback
ros2 action send_goal /fibonacci example_interfaces/action/Fibonacci "{order: 5}" --feedback
```

## Best Practices

### Service Design
- **Idempotent**: Same request should give same result
- **Quick Response**: Keep service calls short
- **Error Handling**: Provide meaningful error responses
- **Timeout Handling**: Always set timeouts for client calls

### Action Design
- **Meaningful Feedback**: Provide useful progress information
- **Cancelation Support**: Always check for cancel requests
- **Result Reporting**: Clearly indicate success or failure
- **Goal Validation**: Validate goals before accepting

### Performance Considerations
- **Service Overhead**: Don't use services for high-frequency communication
- **Action Threading**: Action servers should use threads for long-running tasks
- **Timeout Values**: Choose appropriate timeout values
- **Resource Management**: Clean up resources properly

## Common Patterns

### Service with Timeout
```python
def call_service_with_timeout(self, a, b, timeout_sec=5.0):
    request = AddTwoInts.Request()
    request.a = a
    request.b = b

    future = self.client.call_async(request)

    try:
        rclpy.spin_until_future_complete(
            self, future, timeout_sec=timeout_sec)
        return future.result()
    except TimeoutError:
        self.get_logger().error('Service call timed out')
        return None
```

### Action with Cancel
```python
def cancel_goal(self):
    if self._goal_handle is not None:
        cancel_future = self._goal_handle.cancel_goal_async()
        cancel_future.add_done_callback(self.cancel_done)
```

## Debugging

### Service Debugging
```bash
# Check if service is available
ros2 service list | grep service_name

# Test service with command line
ros2 service call /service_name service_type "{request_data}"

# Monitor service activity
ros2 topic echo /rosout
```

### Action Debugging
```bash
# Check action server status
ros2 action info /action_name

# Monitor action feedback
ros2 action send_goal /action_name action_type "{goal}" --feedback

# Check action result
ros2 topic echo /action_name/_action/status
```

## Summary

Services and actions complement topics by providing different communication patterns for different use cases. Services enable synchronous request-response communication for queries and configuration, while actions support asynchronous, goal-oriented tasks with feedback and cancelation. Understanding when and how to use these patterns is essential for building sophisticated ROS 2 systems for humanoid robotics applications.

---

**Previous**: [Chapter 2.2: Nodes and Topics](./02-nodes-topics.md) | **Next**: [Chapter 2.4: Parameters and Launch Files](./04-parameters-launch.md)

:::info
This chapter was generated using the robotics-textbook-writer agent with a focus on technical accuracy and ROS 2 Humble compatibility for intermediate-level learners in humanoid robotics.
:::