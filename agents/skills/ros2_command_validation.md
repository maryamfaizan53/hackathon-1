# ROS2CommandValidation Skill

## Purpose
The ROS2CommandValidation skill validates ROS 2 commands for syntax correctness, dependency availability, and expected behavior. It helps ensure that ROS 2 commands provided in course content are accurate and executable in the target environment.

## Input Schema
```json
{
  "command": {
    "type": "string",
    "description": "The ROS 2 command to validate",
    "required": true
  },
  "ros_distro": {
    "type": "string",
    "enum": ["humble", "iron", "rolling", "galactic", "foxy"],
    "description": "The ROS 2 distribution for which to validate the command",
    "default": "humble"
  },
  "target_environment": {
    "type": "string",
    "enum": ["development", "simulation", "production", "container"],
    "description": "The target environment for command execution",
    "default": "development"
  },
  "required_packages": {
    "type": "array",
    "items": {
      "type": "string"
    },
    "description": "List of required packages that should be available"
  },
  "expected_output": {
    "type": "string",
    "description": "Description of the expected output (for validation)"
  }
}
```

## Output Schema
```json
{
  "syntax_valid": {
    "type": "boolean",
    "description": "Whether the command syntax is valid"
  },
  "dependencies": {
    "type": "object",
    "properties": {
      "missing": {
        "type": "array",
        "items": {
          "type": "string"
        },
        "description": "List of missing dependencies or packages"
      },
      "available": {
        "type": "array",
        "items": {
          "type": "string"
        },
        "description": "List of available dependencies or packages"
      },
      "version_issues": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "package": {
              "type": "string",
              "description": "Package name"
            },
            "required_version": {
              "type": "string",
              "description": "Required version"
            },
            "available_version": {
              "type": "string",
              "description": "Available version"
            }
          }
        },
        "description": "Version compatibility issues"
      }
    }
  },
  "expected_output": {
    "type": "string",
    "description": "Description of what the command should output when executed"
  },
  "warnings": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "level": {
          "type": "string",
          "enum": ["info", "warning", "critical"]
        },
        "message": {
          "type": "string",
          "description": "Warning message"
        },
        "suggestion": {
          "type": "string",
          "description": "Suggested fix or alternative"
        }
      }
    },
    "description": "Warnings about the command"
  },
  "alternative_commands": {
    "type": "array",
    "items": {
      "type": "string"
    },
    "description": "Alternative commands that might be more appropriate"
  },
  "environment_notes": {
    "type": "array",
    "items": {
      "type": "string"
    },
    "description": "Notes about environment-specific considerations"
  },
  "validation_summary": {
    "type": "string",
    "description": "Summary of the validation results"
  },
  "execution_context": {
    "type": "object",
    "properties": {
      "working_directory": {
        "type": "string",
        "description": "Recommended working directory for execution"
      },
      "environment_variables": {
        "type": "array",
        "items": {
          "type": "string"
        },
        "description": "Required environment variables"
      },
      "prerequisites": {
        "type": "array",
        "items": {
          "type": "string"
        },
        "description": "Prerequisites that must be met before execution"
      }
    }
  }
}
```

## Functional Requirements
- Validate ROS 2 command syntax against the specified distribution
- Check for required package dependencies
- Identify potential version compatibility issues
- Provide expected output descriptions
- Generate warnings for potential issues
- Suggest alternative commands when appropriate
- Provide environment-specific execution context

## Quality Standards
- All validations must be accurate and up-to-date with ROS 2 documentation
- Warnings should be meaningful and actionable
- Alternative commands should be valid and appropriate
- Environment notes should be relevant to the target environment

## Error Handling
- If command is malformed or empty, return appropriate error
- If ROS distribution is not supported, default to "humble" with warning
- If validation cannot be performed due to missing information, indicate uncertainty

## Performance Requirements
- Response time should be under 5 seconds for standard validation
- Output should be well-structured and informative