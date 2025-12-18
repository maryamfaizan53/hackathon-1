# Agent Usage Guide

## Overview

This document provides usage examples and invocation patterns for the AI agents in the Physical AI & Humanoid Robotics Course Platform. These agents are designed to assist with content creation, validation, and pedagogical enhancement.

## Agent Architecture

The platform uses four core AI agents that work together to create high-quality educational content:

1. **ConceptExplainerAgent** - Explains complex robotics and AI concepts
2. **CodeExampleAgent** - Generates code examples for technical concepts
3. **RoboticsRealityCheckAgent** - Validates technical accuracy
4. **PedagogyAgent** - Reviews content for pedagogical effectiveness

## Individual Agent Usage

### ConceptExplainerAgent

#### Purpose
Explains complex robotics and AI concepts in a clear, pedagogically sound manner.

#### Invocation Pattern
```json
{
  "concept_name": "Sim-to-Real Transfer",
  "target_audience": "intermediate",
  "max_words": 500,
  "include_examples": true,
  "technical_depth": "balanced"
}
```

#### Example Usage
```python
from agents.utils.orchestration import get_orchestrator, AgentType

orchestrator = get_orchestrator()
result = await orchestrator.execute_agent(
    agent_type=AgentType.CONCEPT_EXPLAINER,
    input_data={
        "concept_name": "ROS 2 Architecture",
        "target_audience": "beginner",
        "max_words": 800,
        "include_examples": true
    }
)
```

### CodeExampleAgent

#### Purpose
Generates pedagogically sound code examples for robotics and AI concepts.

#### Invocation Pattern
```json
{
  "technology": "ROS 2",
  "language": "Python",
  "concept": "Creating a publisher node",
  "constraints": {
    "version": "humble",
    "dependencies": ["rclpy", "std_msgs"]
  },
  "target_audience": "intermediate",
  "include_tests": true
}
```

#### Example Usage
```python
result = await orchestrator.execute_agent(
    agent_type=AgentType.CODE_EXAMPLE,
    input_data={
        "technology": "ROS 2",
        "language": "Python",
        "concept": "Creating a service server",
        "target_audience": "intermediate"
    }
)
```

### RoboticsRealityCheckAgent

#### Purpose
Validates technical claims and information about robotics and AI concepts.

#### Invocation Pattern
```json
{
  "claim": "ROS 2 uses a peer-to-peer communication model",
  "context": "ROS 2 architecture",
  "technology_domain": "ROS 2",
  "verification_depth": "moderate"
}
```

#### Example Usage
```python
result = await orchestrator.execute_agent(
    agent_type=AgentType.REALITY_CHECK,
    input_data={
        "claim": "Isaac Sim can simulate realistic physics for humanoid robots",
        "context": "simulation",
        "technology_domain": "Isaac Sim"
    }
)
```

### PedagogyAgent

#### Purpose
Reviews and improves educational content for robotics and AI courses.

#### Invocation Pattern
```json
{
  "draft_content": "The Kalman filter is a mathematical method...",
  "target_audience": "intermediate",
  "content_type": "explanation",
  "learning_objectives": ["understand Kalman filter concept", "apply to robotics"],
  "improvement_focus": ["clarity", "examples"]
}
```

#### Example Usage
```python
result = await orchestrator.execute_agent(
    agent_type=AgentType.PEDAGOGY,
    input_data={
        "draft_content": "Your draft content here...",
        "target_audience": "beginner",
        "content_type": "tutorial"
    }
)
```

## Reusable Skills

### ROS2CommandValidation

#### Purpose
Validates ROS 2 commands for syntax correctness and dependency availability.

#### Usage
```python
result = await orchestrator.execute_skill(
    skill_name="ros2_command_validation",
    input_data={
        "command": "ros2 run my_package my_node",
        "ros_distro": "humble",
        "target_environment": "development"
    }
)
```

### IsaacSimAPILookup

#### Purpose
Provides access to Isaac Sim API documentation and examples.

#### Usage
```python
result = await orchestrator.execute_skill(
    skill_name="isaac_sim_api_lookup",
    input_data={
        "api_function": "World.simulate",
        "version": "4.0",
        "module": "omni.isaac.core"
    }
)
```

## Orchestration Patterns

### Sequential Execution
Execute agents one after another when each depends on the previous output:

```python
agent_configs = [
    {
        'agent_type': AgentType.CONCEPT_EXPLAINER,
        'input_data': {...}
    },
    {
        'agent_type': AgentType.CODE_EXAMPLE,
        'input_data': {...}  # May use output from first agent
    }
]

results = await orchestrator.execute_agents_sequential(agent_configs)
```

### Parallel Execution
Execute agents simultaneously when they operate independently:

```python
results = await orchestrator.execute_agents_parallel(agent_configs)
```

### Complete Educational Content Creation
Create comprehensive educational content using multiple agents:

```python
content = await create_educational_content(
    concept="ROS 2 Navigation",
    target_audience="intermediate",
    include_code_examples=True,
    validate_technical_accuracy=True
)
```

## Chapter Creation Workflow

The platform includes a complete workflow for chapter creation that follows this pattern:

1. **Content Generation** → robotics-textbook-writer generates the main content
2. **Technical Validation** → ros2-humble-isaac-expert validates technical accuracy
3. **Quiz Generation** → docusaurus-quiz-generator creates assessment questions

This workflow is defined in `agents/workflows/chapter_creation.yaml` and can be customized for different chapter requirements.

## Best Practices

1. **Always validate technical content** using the RealityCheckAgent when dealing with complex technical claims
2. **Match content complexity** to the target audience using the PedagogyAgent
3. **Include practical examples** when possible using the CodeExampleAgent
4. **Use skills for domain-specific validation** (ROS2CommandValidation for ROS 2 commands, IsaacSimAPILookup for Isaac Sim APIs)
5. **Combine agents strategically** to create comprehensive educational materials