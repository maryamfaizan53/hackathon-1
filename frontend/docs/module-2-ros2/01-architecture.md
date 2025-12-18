# Chapter 2.1: ROS 2 Architecture

**Module 2: ROS 2**

---

## Introduction to ROS 2

The Robot Operating System 2 (ROS 2) represents a complete redesign of the original ROS framework, addressing fundamental limitations in real-time performance, security, and multi-robot systems. ROS 2 is built on modern middleware standards and provides a robust foundation for developing production-ready robotic systems, including humanoid robots.

## Core Design Philosophy

### Real-Time Capable
ROS 2 is designed to support real-time systems from the ground up:

- **Deterministic Communication**: Predictable message delivery times
- **QoS Policies**: Quality of Service configurations for different communication needs
- **Priority-Based Scheduling**: Support for real-time operating systems
- **Lock-Free Data Structures**: Minimizing blocking in time-critical paths

### Production-Ready
Unlike ROS 1, ROS 2 is designed for production deployment:

- **Security**: Built-in security features using DDS-Security
- **Reliability**: Robust error handling and recovery mechanisms
- **Scalability**: Support for large-scale multi-robot systems
- **Lifecycle Management**: Structured node lifecycle for managed systems

## DDS Middleware

### Data Distribution Service (DDS)
ROS 2 uses DDS as its communication middleware:

- **Industry Standard**: OMG DDS standard for real-time systems
- **Vendor Implementations**: Multiple DDS implementations (FastDDS, CycloneDDS, etc.)
- **Discovery**: Automatic discovery of nodes and topics
- **QoS**: Rich Quality of Service policies for different use cases

### DDS Benefits
- **Decentralized**: No central master node required
- **Flexible Topology**: Supports various network configurations
- **Efficient**: Optimized for real-time data distribution
- **Interoperable**: Standard protocol enables cross-platform communication

## ROS 2 Architecture Layers

### Application Layer
User-level code and applications:

- **Client Libraries**: rclcpp (C++), rclpy (Python)
- **Application Code**: User-developed nodes and systems
- **Launch Systems**: Tools for configuring and starting systems
- **Build Tools**: Colcon and ament for building packages

### ROS Client Library (RCL)
Core ROS 2 functionality:

- **Node Management**: Creating and managing nodes
- **Communication Primitives**: Topics, services, actions
- **Parameter System**: Runtime configuration
- **Time Abstraction**: Clock and time management

### ROS Middleware Interface (RMW)
Abstraction layer for DDS:

- **Vendor Abstraction**: Allows switching between DDS implementations
- **API Standardization**: Consistent interface regardless of middleware
- **Implementation Selection**: Runtime or compile-time DDS selection

### DDS Implementation
The actual middleware layer:

- **FastDDS**: Default implementation, feature-rich
- **CycloneDDS**: Lightweight, high-performance
- **Connext DDS**: Commercial implementation with advanced features

## Communication Patterns

### Topics (Publish-Subscribe)
Asynchronous many-to-many communication:

- **Publishers**: Nodes that send messages
- **Subscribers**: Nodes that receive messages
- **Message Types**: Strongly-typed message definitions
- **Decoupling**: Publishers and subscribers are independent

### Services (Request-Response)
Synchronous one-to-one communication:

- **Service Servers**: Provide functionality to clients
- **Service Clients**: Request services
- **Blocking**: Client waits for response
- **Use Cases**: Configuration, one-time queries

### Actions (Goal-Based)
Asynchronous goal-oriented communication with feedback:

- **Action Servers**: Execute long-running tasks
- **Action Clients**: Send goals and receive feedback
- **Cancelable**: Goals can be canceled mid-execution
- **Feedback**: Progress updates during execution
- **Use Cases**: Navigation, manipulation, complex behaviors

## Quality of Service (QoS)

### QoS Policies
ROS 2 provides rich QoS configuration:

- **Reliability**: Reliable vs. best-effort delivery
- **Durability**: Transient-local vs. volatile messages
- **History**: Keep-last vs. keep-all message history
- **Deadline**: Maximum time between messages
- **Liveliness**: Asserting publisher/subscriber liveness
- **Lifespan**: Maximum message age

### QoS Profiles
Pre-configured QoS settings:

- **Sensor Data**: Best-effort, volatile, small history
- **Parameters**: Reliable, transient-local, keep-last
- **Services**: Reliable, volatile, keep-last
- **System Default**: Balanced settings for general use

### QoS Matching
Publishers and subscribers must have compatible QoS:

- **Strict Matching**: Some policies must match exactly
- **Request-Offer Model**: Subscribers request, publishers offer
- **Compatibility Rules**: Defined by DDS specification

## Node Lifecycle

### Managed Nodes
Structured lifecycle for production systems:

1. **Unconfigured**: Initial state after creation
2. **Inactive**: Configured but not running
3. **Active**: Fully operational
4. **Finalized**: Shut down cleanly

### Lifecycle Transitions
- **Configure**: Load configuration, allocate resources
- **Activate**: Start operation, begin processing
- **Deactivate**: Stop operation, maintain state
- **Cleanup**: Release resources, return to unconfigured
- **Shutdown**: Emergency shutdown from any state

### Benefits
- **Controlled Startup**: Orderly system initialization
- **Runtime Reconfiguration**: Change configuration without restart
- **Clean Shutdown**: Proper resource cleanup
- **Error Recovery**: Structured error handling

## Executors and Callbacks

### Execution Model
ROS 2 uses an executor-based callback system:

- **Single-Threaded Executor**: Sequential callback execution
- **Multi-Threaded Executor**: Parallel callback execution
- **Callback Groups**: Grouping callbacks for execution control
- **Reentrant Callbacks**: Allow nested callback execution

### Callback Types
- **Subscription Callbacks**: Triggered by incoming messages
- **Timer Callbacks**: Periodic execution
- **Service Callbacks**: Handling service requests
- **Action Callbacks**: Goal, feedback, and result handling

## Parameters

### Parameter System
Runtime configuration in ROS 2:

- **Typed Parameters**: Integer, double, string, boolean, arrays
- **Dynamic Reconfiguration**: Change parameters at runtime
- **Parameter Events**: Notification of parameter changes
- **Parameter Files**: YAML files for parameter storage

### Parameter Lifecycle
- **Declaration**: Defining parameters with defaults
- **Setting**: Changing parameter values
- **Getting**: Reading current values
- **Monitoring**: Watching for changes

## Discovery

### Automatic Discovery
ROS 2 nodes automatically discover each other:

- **Multicast Discovery**: Using multicast for discovery
- **Simple Discovery Protocol**: DDS discovery mechanism
- **Participant Discovery**: Finding nodes on the network
- **Endpoint Discovery**: Finding publishers and subscribers

### Discovery Configuration
- **Domain ID**: Isolating groups of nodes
- **Discovery Server**: Centralized discovery for large systems
- **Static Discovery**: Pre-configured discovery for constrained networks

## Security

### DDS-Security
ROS 2 includes comprehensive security:

- **Authentication**: Verifying node identity
- **Authorization**: Controlling access to topics and services
- **Encryption**: Securing communication
- **Access Control**: Fine-grained permissions

### Security Artifacts
- **Identity Certificates**: Node identity
- **Permission Files**: Access control rules
- **Governance Files**: Security policies

## Composition

### Node Composition
Multiple nodes in a single process:

- **Intra-Process Communication**: Zero-copy message passing
- **Shared Memory**: Efficient data sharing
- **Resource Efficiency**: Reduced memory and CPU overhead
- **Component Nodes**: Loadable node implementations

### Benefits
- **Performance**: Eliminated serialization overhead
- **Efficiency**: Reduced process overhead
- **Flexibility**: Runtime composition decisions

## Cross-Platform Support

### Supported Platforms
ROS 2 runs on multiple platforms:

- **Linux**: Primary development platform (Ubuntu)
- **Windows**: Full ROS 2 support
- **macOS**: Development and testing support
- **Real-Time OS**: Support for RTOS like VxWorks

### Build System
- **Colcon**: Modern build tool for ROS 2
- **Ament**: Build system and meta-information
- **CMake**: Primary build generator
- **Python Setup**: Python package support

## ROS 2 Distributions

### Release Cycle
New distributions every 6 months:

- **Rolling**: Continuous development release
- **Long-Term Support (LTS)**: Extended support (5 years)
- **Regular Releases**: 1-2 years support

### Current Distributions
- **Humble Hawksbill**: Latest LTS (Ubuntu 22.04)
- **Iron Irwini**: Current regular release
- **Rolling Ridley**: Development distribution

## Comparison with ROS 1

### Key Improvements
- **No Master Node**: Decentralized architecture
- **Real-Time Support**: Built-in real-time capabilities
- **Security**: Native security features
- **Multi-Platform**: Windows and macOS support
- **Production Ready**: Designed for commercial deployment

### Migration Path
- **ROS 1 Bridge**: Bridging ROS 1 and ROS 2 systems
- **Package Porting**: Guidelines for porting packages
- **Gradual Migration**: Incremental adoption strategy

## Summary

ROS 2 represents a modern, production-ready framework for developing robotic systems. Its architecture addresses the limitations of ROS 1 while providing powerful new capabilities for real-time, secure, and scalable robotic applications. Understanding ROS 2 architecture is fundamental for developing sophisticated humanoid robots and other advanced robotic systems.

---

**Previous**: [Module 1 Capstone](../module-1-physical-ai/08-capstone.md) | **Next**: [Chapter 2.2: Nodes and Topics](./02-nodes-topics.md)

:::info
This chapter was generated using the robotics-textbook-writer agent with a focus on technical accuracy and ROS 2 Humble compatibility for intermediate-level learners in humanoid robotics.
:::