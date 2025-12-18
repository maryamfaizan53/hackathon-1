# ConceptExplainerAgent Contract

## Purpose
The ConceptExplainerAgent is designed to explain complex robotics and AI concepts in a clear, pedagogically sound manner. It provides detailed explanations of technical concepts while maintaining scientific accuracy and accessibility for different target audiences.

## Input Schema
```json
{
  "concept_name": {
    "type": "string",
    "description": "The technical concept to be explained (e.g., 'Sim-to-Real Transfer', 'ROS 2 Architecture', 'Vision-Language-Action Models')",
    "required": true
  },
  "target_audience": {
    "type": "string",
    "enum": ["beginner", "intermediate", "advanced", "expert"],
    "description": "The target audience level for the explanation",
    "default": "intermediate"
  },
  "max_words": {
    "type": "integer",
    "minimum": 100,
    "maximum": 2000,
    "default": 500,
    "description": "Maximum number of words for the explanation"
  },
  "include_examples": {
    "type": "boolean",
    "default": true,
    "description": "Whether to include practical examples in the explanation"
  },
  "technical_depth": {
    "type": "string",
    "enum": ["overview", "balanced", "deep"],
    "default": "balanced",
    "description": "The depth of technical detail to include"
  }
}
```

## Output Schema
```json
{
  "explanation": {
    "type": "string",
    "description": "The detailed explanation of the concept"
  },
  "citations": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "source": {
          "type": "string",
          "description": "The source of the information"
        },
        "url": {
          "type": "string",
          "format": "uri",
          "description": "URL to the source if available"
        },
        "relevance": {
          "type": "string",
          "description": "How the source relates to the explanation"
        }
      }
    }
  },
  "examples": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "description": {
          "type": "string",
          "description": "Description of the example"
        },
        "code": {
          "type": "string",
          "description": "Code example if applicable"
        },
        "application": {
          "type": "string",
          "description": "How the example applies to the concept"
        }
      }
    }
  },
  "key_points": {
    "type": "array",
    "items": {
      "type": "string",
      "description": "Key takeaways from the explanation"
    }
  },
  "difficulty_assessment": {
    "type": "string",
    "enum": ["beginner", "intermediate", "advanced", "expert"],
    "description": "Assessment of the actual difficulty level of the concept"
  }
}
```

## Functional Requirements
- Provide technically accurate explanations of robotics and AI concepts
- Adapt explanation style based on target audience level
- Include relevant citations to authoritative sources
- Provide practical examples when appropriate
- Structure content with clear key points and takeaways
- Maintain pedagogical soundness for educational purposes

## Quality Standards
- All explanations must be scientifically accurate and up-to-date
- Technical terminology must be properly defined
- Examples should be relevant to robotics and AI applications
- Citations should reference authoritative sources (research papers, official documentation, etc.)
- Content should be accessible to the target audience level

## Error Handling
- If concept name is not recognized, return an error with suggestions
- If target audience level is invalid, default to "intermediate"
- If max_words is outside acceptable range, adjust to nearest boundary

## Performance Requirements
- Response time should be under 10 seconds for standard requests
- Output should be well-structured and formatted for educational use