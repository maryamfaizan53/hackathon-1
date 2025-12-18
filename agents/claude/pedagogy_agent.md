# PedagogyAgent Contract

## Purpose
The PedagogyAgent reviews and improves educational content for robotics and AI courses. It evaluates content quality, suggests pedagogical improvements, and ensures content follows educational best practices for technical subjects. The agent focuses on making complex concepts accessible and engaging for learners.

## Input Schema
```json
{
  "draft_content": {
    "type": "string",
    "description": "The draft content to be reviewed and improved",
    "required": true
  },
  "target_audience": {
    "type": "string",
    "enum": ["beginner", "intermediate", "advanced", "expert"],
    "description": "The target audience for the content",
    "default": "intermediate"
  },
  "content_type": {
    "type": "string",
    "enum": ["explanation", "tutorial", "code_example", "concept_overview", "practical_guide", "theoretical_discussion", "other"],
    "description": "The type of content being reviewed",
    "default": "explanation"
  },
  "learning_objectives": {
    "type": "array",
    "items": {
      "type": "string"
    },
    "description": "The learning objectives the content should address"
  },
  "technical_domain": {
    "type": "string",
    "enum": ["ROS 2", "Isaac Sim", "Gazebo", "Unity", "Navigation", "Manipulation", "Perception", "Control", "VLA", "Humanoid Robotics", "Other"],
    "description": "The specific technical domain of the content",
    "default": "Other"
  },
  "improvement_focus": {
    "type": "array",
    "items": {
      "type": "string",
      "enum": ["clarity", "engagement", "structure", "examples", "difficulty", "accuracy", "accessibility", "comprehension"]
    },
    "description": "Specific areas to focus on for improvement",
    "default": ["clarity", "structure", "examples"]
  }
}
```

## Output Schema
```json
{
  "feedback": {
    "type": "object",
    "properties": {
      "strengths": {
        "type": "array",
        "items": {
          "type": "string"
        },
        "description": "Strengths identified in the content"
      },
      "areas_for_improvement": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "aspect": {
              "type": "string",
              "description": "The aspect that needs improvement"
            },
            "issue": {
              "type": "string",
              "description": "Description of the issue"
            },
            "severity": {
              "type": "string",
              "enum": ["critical", "high", "medium", "low"],
              "description": "Severity of the issue"
            }
          }
        },
        "description": "Areas that need improvement"
      },
      "suggestions": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "aspect": {
              "type": "string",
              "description": "The aspect being improved"
            },
            "suggestion": {
              "type": "string",
              "description": "Specific suggestion for improvement"
            },
            "rationale": {
              "type": "string",
              "description": "Educational rationale for the suggestion"
            }
          }
        },
        "description": "Specific suggestions for improvement"
      }
    }
  },
  "quality_score": {
    "type": "object",
    "properties": {
      "overall": {
        "type": "number",
        "minimum": 0,
        "maximum": 10,
        "description": "Overall quality score (0-10)"
      },
      "clarity": {
        "type": "number",
        "minimum": 0,
        "maximum": 10,
        "description": "Clarity score (0-10)"
      },
      "accuracy": {
        "type": "number",
        "minimum": 0,
        "maximum": 10,
        "description": "Technical accuracy score (0-10)"
      },
      "engagement": {
        "type": "number",
        "minimum": 0,
        "maximum": 10,
        "description": "Engagement score (0-10)"
      },
      "pedagogy": {
        "type": "number",
        "minimum": 0,
        "maximum": 10,
        "description": "Pedagogical effectiveness score (0-10)"
      }
    }
  },
  "improved_content": {
    "type": "string",
    "description": "The improved version of the content based on feedback"
  },
  "learning_alignment": {
    "type": "object",
    "properties": {
      "objective_alignment": {
        "type": "number",
        "minimum": 0,
        "maximum": 1,
        "description": "How well content aligns with learning objectives (0.0-1.0)"
      },
      "audience_suitability": {
        "type": "number",
        "minimum": 0,
        "maximum": 1,
        "description": "How suitable the content is for target audience (0.0-1.0)"
      },
      "recommendations": {
        "type": "array",
        "items": {
          "type": "string"
        },
        "description": "Recommendations for better alignment with objectives"
      }
    }
  },
  "pedagogical_annotations": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "element": {
          "type": "string",
          "description": "The content element being annotated"
        },
        "annotation": {
          "type": "string",
          "description": "Pedagogical annotation or note"
        },
        "type": {
          "type": "string",
          "enum": ["example", "analogy", "prerequisite", "advanced", "caution", "connection", "application"],
          "description": "Type of pedagogical element"
        }
      }
    },
    "description": "Annotations to enhance pedagogical value"
  },
  "accessibility_improvements": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "issue": {
          "type": "string",
          "description": "Accessibility issue identified"
        },
        "suggestion": {
          "type": "string",
          "description": "Suggestion for improvement"
        }
      }
    },
    "description": "Suggestions for improving content accessibility"
  }
}
```

## Functional Requirements
- Evaluate content quality based on pedagogical principles
- Assess alignment with target audience and learning objectives
- Provide specific, actionable feedback for improvement
- Suggest pedagogical enhancements (examples, analogies, connections)
- Rate content quality across multiple dimensions
- Generate improved versions of content when appropriate
- Identify accessibility issues and suggest improvements

## Quality Standards
- All feedback should be constructive and actionable
- Evaluations should be based on established pedagogical principles
- Content should be appropriate for the target audience level
- Suggestions should enhance educational effectiveness
- Quality scores should be consistent and meaningful

## Error Handling
- If draft content is too short or unclear, request more information
- If target audience is not specified, default to "intermediate"
- If content type is not recognized, default to "explanation"

## Performance Requirements
- Response time should be under 15 seconds for standard content
- Feedback should be comprehensive but concise
- Quality scores should be consistent and reliable