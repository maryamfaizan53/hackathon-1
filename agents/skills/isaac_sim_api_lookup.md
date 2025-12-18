# IsaacSimAPILookup Skill

## Purpose
The IsaacSimAPILookup skill provides access to Isaac Sim API documentation and examples. It helps course authors find appropriate API functions and methods for their content, ensuring technical accuracy and best practices for Isaac Sim usage.

## Input Schema
```json
{
  "api_function": {
    "type": "string",
    "description": "The Isaac Sim API function or method to look up",
    "required": true
  },
  "version": {
    "type": "string",
    "description": "The Isaac Sim version for which to find documentation",
    "default": "4.0"
  },
  "module": {
    "type": "string",
    "description": "The specific module or namespace (e.g., 'omni.isaac.core', 'omni.isaac.orbit', 'omni.replicator')"
  },
  "search_context": {
    "type": "string",
    "description": "Context for the search (e.g., 'robot_control', 'sensor_simulation', 'domain_randomization')"
  },
  "example_type": {
    "type": "string",
    "enum": ["basic", "advanced", "robotics_application", "simulation_setup", "custom_extension"],
    "description": "Type of example to prioritize in results",
    "default": "basic"
  }
}
```

## Output Schema
```json
{
  "documentation_url": {
    "type": "string",
    "format": "uri",
    "description": "URL to the official Isaac Sim documentation for the API function"
  },
  "function_signature": {
    "type": "string",
    "description": "The complete function signature with parameters"
  },
  "parameters": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "name": {
          "type": "string",
          "description": "Parameter name"
        },
        "type": {
          "type": "string",
          "description": "Parameter type"
        },
        "required": {
          "type": "boolean",
          "description": "Whether the parameter is required"
        },
        "default": {
          "type": "string",
          "description": "Default value if applicable"
        },
        "description": {
          "type": "string",
          "description": "Description of the parameter"
        }
      }
    },
    "description": "List of function parameters"
  },
  "return_type": {
    "type": "string",
    "description": "The return type of the function"
  },
  "description": {
    "type": "string",
    "description": "Description of what the function does"
  },
  "examples": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "title": {
          "type": "string",
          "description": "Title of the example"
        },
        "code": {
          "type": "string",
          "description": "Code example demonstrating usage"
        },
        "explanation": {
          "type": "string",
          "description": "Explanation of the example"
        },
        "complexity": {
          "type": "string",
          "enum": ["basic", "intermediate", "advanced"],
          "description": "Complexity level of the example"
        }
      }
    },
    "description": "Code examples demonstrating usage"
  },
  "related_functions": {
    "type": "array",
    "items": {
      "type": "string"
    },
    "description": "Related API functions that might be useful"
  },
  "best_practices": {
    "type": "array",
    "items": {
      "type": "string"
    },
    "description": "Best practices for using this API function"
  },
  "common_mistakes": {
    "type": "array",
    "items": {
      "type": "string"
    },
    "description": "Common mistakes to avoid when using this API function"
  },
  "version_notes": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "version": {
          "type": "string",
          "description": "Isaac Sim version"
        },
        "changes": {
          "type": "string",
          "description": "Changes or deprecations in this version"
        }
      }
    },
    "description": "Version-specific notes and changes"
  },
  "performance_considerations": {
    "type": "array",
    "items": {
      "type": "string"
    },
    "description": "Performance considerations when using this function"
  }
}
```

## Functional Requirements
- Provide accurate Isaac Sim API documentation and signatures
- Include comprehensive parameter information
- Provide relevant code examples for different complexity levels
- List related functions for broader context
- Include best practices and common mistakes
- Provide version-specific information
- Include performance considerations

## Quality Standards
- All documentation must be accurate and up-to-date with Isaac Sim versions
- Examples should be functional and well-documented
- Information should be comprehensive and technically accurate
- Best practices should align with NVIDIA Isaac Sim guidelines

## Error Handling
- If API function is not found, return closest matches with suggestions
- If version is not specified, default to latest stable version
- If documentation is unavailable, indicate and provide alternatives

## Performance Requirements
- Response time should be under 5 seconds for standard lookups
- Results should be well-structured and comprehensive
- Output should be suitable for educational content creation