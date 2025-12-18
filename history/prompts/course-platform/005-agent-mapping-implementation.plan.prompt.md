---
id: 005
title: Agent Mapping for Implementation Plan
stage: plan
date: 2025-12-17
surface: agent
model: claude-sonnet-4-5-20250929
feature: course-platform
branch: main
user: user
command: agent-workflow-clarification
labels: ["agent-mapping", "implementation-plan", "workflow", "claude-agents"]
links:
  spec: specs/course-platform/plan.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/course-platform/agent-mapping.md
tests:
  - N/A (documentation artifact)
---

## Prompt

"let me clear that you should use agents in your workflow @.claude\agents\"

**Context**: User provided critical feedback during implementation planning phase, indicating that the implementation plan should reference and utilize the actual agents defined in the `.claude/agents/` directory rather than generic placeholder agent names.

## Response snapshot

Created comprehensive agent mapping document (`specs/course-platform/agent-mapping.md`) that:

1. **Discovered 6 Actual Agents**:
   - `robotics-textbook-writer` - Educational content for ROS 2, Isaac Sim, Humanoid Robotics
   - `docusaurus-frontend-architect` - Docusaurus components, React hooks, authentication
   - `content-personalization-expert` - Content adaptation, Urdu translation, caching
   - `ros2-humble-isaac-expert` - ROS 2 Humble technical reviews, strict typing
   - `ui-ux-expert` - UI/UX design, CSS/SCSS, WCAG compliance
   - `docusaurus-quiz-generator` - MCQ generation for Docusaurus Quiz plugin

2. **Mapped All 11 Implementation Phases**:
   - Phase 0: Governance → No specialized agent (manual governance setup)
   - Phase 1: Infrastructure → `docusaurus-frontend-architect` + `ui-ux-expert`
   - Phase 2: Content Authoring → `robotics-textbook-writer` → `ros2-humble-isaac-expert` → `docusaurus-quiz-generator`
   - Phase 3: UI & Visual → `docusaurus-frontend-architect` + `ui-ux-expert`
   - Phase 4: RAG Backend → No specialized agent (requires implementation expertise)
   - Phase 5: Chat UI → `docusaurus-frontend-architect` + `ui-ux-expert`
   - Phase 6: Reusable Intelligence → Documentation task (no specialized agent)
   - Phase 7: Authentication → `docusaurus-frontend-architect` + `content-personalization-expert`
   - Phase 8: Chapter Personalization → `content-personalization-expert`
   - Phase 9: Urdu Translation → `content-personalization-expert`
   - Phase 10: QA & Validation → Multiple agents for validation
   - Phase 11: Deployment → No specialized agent (DevOps task)

3. **Provided Invocation Examples**: Included specific task delegation syntax for each agent with example prompts tailored to their capabilities.

4. **Created Agent-to-Phase Matrix**: Summary table showing which agents are applicable to which phases.

**Key Insight**: The agent chaining pattern for Phase 2 (Content Authoring):
```
robotics-textbook-writer (conceptual content)
  → ros2-humble-isaac-expert (code review & examples)
  → docusaurus-quiz-generator (assessment questions)
```

## Outcome

- ✅ Impact: Critical correction that ensures implementation plan references real, available agents rather than hypothetical placeholders. Provides clear invocation patterns for all 11 phases.
- 🧪 Tests: Manual verification that all 6 agents in `.claude/agents/` were discovered and mapped; confirmed agent capabilities align with phase requirements.
- 📁 Files: Created `specs/course-platform/agent-mapping.md` (comprehensive reference document linking implementation phases to actual agents).
- 🔁 Next prompts: Execute Phase 0 (Governance), create agent registry (`.specify/agents/registry.json`), run `/sp.tasks` to generate detailed task breakdown.
- 🧠 Reflection: User feedback corrected a critical gap in the implementation plan. Using actual agent definitions ensures executable, realistic workflow planning vs. abstract placeholders.

## Evaluation notes (flywheel)

- Failure modes observed: Initial implementation plan used generic agent names (ConceptExplainerAgent, CodeExampleAgent) rather than the actual agents in `.claude/agents/`. This would have caused execution failures when attempting to invoke non-existent agents.
- Graders run and results (PASS/FAIL): PASS - All 6 agents successfully discovered and mapped; invocation examples align with agent capabilities as defined in their respective `.md` files.
- Prompt variant (if applicable): N/A (user feedback correction)
- Next experiment (smallest change to try): Create agent registry file (`.specify/agents/registry.json`) as specified in Phase 0 of implementation plan to formalize agent discovery and versioning.
