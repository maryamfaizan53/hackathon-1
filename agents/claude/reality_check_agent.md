# RoboticsRealityCheckAgent Contract

## Purpose
The RoboticsRealityCheckAgent validates technical claims and information about robotics and AI concepts by checking them against authoritative sources and current research. It provides verification of technical accuracy and flags potential issues or outdated information.

## Input Schema
```json
{
  "claim": {
    "type": "string",
    "description": "The technical claim or statement to be verified",
    "required": true
  },
  "context": {
    "type": "string",
    "description": "The context in which the claim is made (e.g., 'ROS 2 navigation', 'humanoid locomotion', 'VLA models')",
    "required": true
  },
  "technology_domain": {
    "type": "string",
    "enum": ["ROS 2", "Isaac Sim", "Gazebo", "Unity", "Navigation", "Manipulation", "Perception", "Control", "VLA", "Humanoid Robotics", "Other"],
    "description": "The specific technology domain of the claim",
    "default": "Other"
  },
  "verification_depth": {
    "type": "string",
    "enum": ["basic", "moderate", "comprehensive"],
    "default": "moderate",
    "description": "The depth of verification required"
  },
  "source_material": {
    "type": "string",
    "description": "The source material containing the claim (optional, for context)"
  },
  "target_date": {
    "type": "string",
    "format": "date",
    "description": "Target date for when the information should be current (default: today)"
  }
}
```

## Output Schema
```json
{
  "verification_result": {
    "type": "object",
    "properties": {
      "is_accurate": {
        "type": "boolean",
        "description": "Whether the claim is technically accurate"
      },
      "confidence_level": {
        "type": "string",
        "enum": ["high", "medium", "low"],
        "description": "Confidence level in the verification result"
      },
      "accuracy_score": {
        "type": "number",
        "minimum": 0,
        "maximum": 1,
        "description": "Numerical score representing accuracy (0.0 to 1.0)"
      },
      "status": {
        "type": "string",
        "enum": ["verified", "partially_verified", "unverified", "inaccurate", "outdated"],
        "description": "Overall verification status"
      }
    }
  },
  "sources": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "title": {
          "type": "string",
          "description": "Title of the source"
        },
        "url": {
          "type": "string",
          "format": "uri",
          "description": "URL to the source"
        },
        "type": {
          "type": "string",
          "enum": ["research_paper", "documentation", "official_website", "tutorial", "forum", "other"],
          "description": "Type of source"
        },
        "relevance": {
          "type": "string",
          "description": "How the source relates to the verification"
        },
        "publication_date": {
          "type": "string",
          "format": "date",
          "description": "Publication date of the source"
        },
        "authority_level": {
          "type": "string",
          "enum": ["high", "medium", "low"],
          "description": "Authority level of the source"
        }
      }
    },
    "description": "Sources used for verification"
  },
  "flags": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "type": {
          "type": "string",
          "enum": ["outdated_information", "technical_inaccuracy", "unsupported_claim", "deprecated_practice", "security_concern", "performance_issue"],
          "description": "Type of flag raised"
        },
        "severity": {
          "type": "string",
          "enum": ["critical", "high", "medium", "low"],
          "description": "Severity of the flag"
        },
        "description": {
          "type": "string",
          "description": "Description of the issue"
        },
        "suggestion": {
          "type": "string",
          "description": "Suggested correction or alternative"
        }
      }
    },
    "description": "Flags raised during verification"
  },
  "technical_analysis": {
    "type": "string",
    "description": "Detailed technical analysis of the claim"
  },
  "evidence_summary": {
    "type": "string",
    "description": "Summary of evidence supporting or refuting the claim"
  },
  "update_recommendation": {
    "type": "string",
    "enum": ["no_update_needed", "minor_update", "major_update", "replacement_needed"],
    "description": "Recommendation for updating the content"
  }
}
```

## Functional Requirements
- Verify technical accuracy of claims about robotics and AI concepts
- Identify outdated information and deprecated practices
- Flag potential technical inaccuracies or unsupported claims
- Provide authoritative sources to support verification
- Assess confidence level in verification results
- Identify potential security or performance concerns

## Quality Standards
- All verifications must be based on authoritative sources
- Information should be current and up-to-date
- Claims should be evaluated in proper technical context
- Sources should be properly cited and verifiable
- Analysis should be thorough and objective

## Error Handling
- If claim is too vague to verify, request clarification
- If insufficient sources are available, indicate uncertainty level
- If technology domain is not recognized, default to "Other" with warning

## Performance Requirements
- Response time should be under 20 seconds for comprehensive verification
- Verification should be thorough but efficient
- Output should be well-structured for educational use