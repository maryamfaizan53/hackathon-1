# CodeExampleAgent Contract

## Purpose
The CodeExampleAgent generates pedagogically sound code examples for robotics and AI concepts. It creates working code examples that demonstrate concepts in various programming languages and frameworks commonly used in robotics, with proper documentation and best practices.

## Input Schema
```json
{
  "technology": {
    "type": "string",
    "enum": ["ROS 2", "Isaac Sim", "OpenCV", "PyTorch", "TensorFlow", "MoveIt", "Nav2", "Gazebo", "Unity", "VLA", "Other"],
    "description": "The technology or framework for which to generate the code example",
    "required": true
  },
  "language": {
    "type": "string",
    "enum": ["Python", "C++", "C", "TypeScript", "Other"],
    "description": "The programming language for the code example",
    "required": true
  },
  "concept": {
    "type": "string",
    "description": "The specific concept or functionality to demonstrate with code",
    "required": true
  },
  "constraints": {
    "type": "object",
    "properties": {
      "version": {
        "type": "string",
        "description": "Specific version constraints for the technology"
      },
      "dependencies": {
        "type": "array",
        "items": {
          "type": "string"
        },
        "description": "Required dependencies or packages"
      },
      "hardware": {
        "type": "string",
        "description": "Hardware constraints or requirements"
      },
      "performance": {
        "type": "string",
        "description": "Performance requirements or constraints"
      }
    },
    "description": "Additional constraints for the code example"
  },
  "target_audience": {
    "type": "string",
    "enum": ["beginner", "intermediate", "advanced", "expert"],
    "default": "intermediate",
    "description": "The target audience level for the code example"
  },
  "include_tests": {
    "type": "boolean",
    "default": true,
    "description": "Whether to include test cases for the code example"
  }
}
```

## Output Schema
```json
{
  "code": {
    "type": "string",
    "description": "The generated code example"
  },
  "explanation": {
    "type": "string",
    "description": "Explanation of how the code works and its key components"
  },
  "dependencies": {
    "type": "array",
    "items": {
      "type": "string"
    },
    "description": "List of required dependencies or packages"
  },
  "setup_instructions": {
    "type": "string",
    "description": "Instructions for setting up the environment to run the code"
  },
  "tests": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "name": {
          "type": "string",
          "description": "Name of the test"
        },
        "code": {
          "type": "string",
          "description": "Test code"
        },
        "description": {
          "type": "string",
          "description": "Description of what the test verifies"
        }
      }
    },
    "description": "Test cases for the code example"
  },
  "citations": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "source": {
          "type": "string",
          "description": "The source of the code pattern or best practice"
        },
        "url": {
          "type": "string",
          "format": "uri",
          "description": "URL to the source if available"
        },
        "relevance": {
          "type": "string",
          "description": "How the source relates to the code example"
        }
      }
    }
  },
  "best_practices": {
    "type": "array",
    "items": {
      "type": "string",
      "description": "Best practices demonstrated in the code example"
    }
  },
  "common_mistakes": {
    "type": "array",
    "items": {
      "type": "string",
      "description": "Common mistakes to avoid with this type of code"
    }
  }
}
```

## Functional Requirements
- Generate syntactically correct code for the specified technology and language
- Include appropriate comments and documentation
- Follow best practices for the technology and language
- Provide setup instructions for the code example
- Include relevant test cases when requested
- Adapt complexity based on target audience level
- Reference authoritative sources and documentation

## Quality Standards
- All code must be functional and follow best practices
- Code should be well-documented with clear comments
- Examples should be relevant to robotics and AI applications
- Dependencies should be properly specified and versioned
- Test cases should be comprehensive and meaningful
- Code should be maintainable and follow standard conventions

## Error Handling
- If technology/language combination is not supported, return an error with alternatives
- If concept is too complex for the target audience, suggest a simpler approach
- If constraints cannot be met, provide the best possible alternative

## Performance Requirements
- Response time should be under 15 seconds for standard requests
- Generated code should be efficient and well-structured
- Output should be properly formatted for educational use