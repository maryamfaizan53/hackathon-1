# Agent Mapping: Implementation Plan to .claude/agents

**Purpose**: This document maps the generic agent names used in the implementation plan to the actual agents available in `.claude/agents/` directory.

**Created**: 2025-12-17
**Plan Reference**: `specs/course-platform/plan.md`

---

## Available Agents in `.claude/agents/`

1. **robotics-textbook-writer** - Generate educational content, explanations, ROS 2 examples
2. **docusaurus-frontend-architect** - Docusaurus components, React hooks, authentication, UI
3. **content-personalization-expert** - Content adaptation, translation, caching, user profiles
4. **ros2-humble-isaac-expert** - ROS 2 Humble & Isaac Sim technical content, code review
5. **ui-ux-expert** - UI/UX design, CSS/SCSS, accessibility, responsive design
6. **docusaurus-quiz-generator** - MCQ generation for chapters, quiz plugin format

---

## Phase-by-Phase Agent Mapping

### Phase 0: Governance & Foundation Setup

**Plan References**: ClaudeGovernanceAgent, SpecComplianceAgent

**Actual Agents to Use**:
- **None** - This is primarily manual governance work (constitution approval, stakeholder sign-off)
- Use Claude Code directly for documentation review and validation
- Create decision log manually or use simple scripts

---

### Phase 1: Repository, Tooling & Infrastructure Setup

**Plan References**: ClaudeInfraAgent, DeploymentAgent, ConfigValidationAgent

**Actual Agents to Use**:

#### 1.1 Docusaurus Initialization
**Agent**: `docusaurus-frontend-architect`
**Reason**: Expert in Docusaurus setup, configuration, theming
**Tasks**:
- Configure `docusaurus.config.js` with project details
- Set up sidebar structure in `sidebars.js`
- Configure theme and plugins
- Set up custom CSS foundations

**Invocation Example**:
```
I need to initialize a Docusaurus project for a Physical AI & Humanoid Robotics course.
Configure it with:
- Title: "Physical AI & Humanoid Robotics"
- Base URL: /hackathon-1/
- 7 main modules as top-level docs
- Custom theme with robotics color palette
- Support for Python, C++, YAML, XML syntax highlighting
```

#### 1.2 FastAPI Backend Skeleton
**Agent**: Use Claude Code directly
**Reason**: Basic FastAPI setup is straightforward, no specialized agent needed for skeleton
**Tasks**:
- Create `main.py` with basic app structure
- Set up `core/config.py` for environment variables
- Create `/health` endpoint

#### 1.3 CI/CD Setup
**Agent**: Use Claude Code directly
**Reason**: GitHub Actions workflows are standard YAML, no specialized agent needed
**Tasks**:
- Create `.github/workflows/deploy.yml`
- Create `.github/workflows/test.yml`
- Configure GitHub Pages deployment

---

### Phase 2: Core Course Content Authoring

**Plan References**: ClaudeContentAgent, ConceptExplainerAgent, CodeExampleAgent, RoboticsRealityCheckAgent, PedagogyAgent, ClaudeSVGAgent

**Actual Agents to Use**:

#### 2.1 Chapter Content Generation
**Primary Agent**: `robotics-textbook-writer`
**Reason**: Expert in generating educational content for ROS 2, Isaac Sim, Humanoid Robotics with Panaversity syllabus adherence
**Tasks**:
- Generate conceptual explanations (2000-2500 words per chapter)
- Provide context and "why" behind concepts
- Create learning objectives
- Draft introductions and conclusions

**Invocation Example**:
```
Generate a chapter section on "ROS 2 Publisher Nodes" for the Panaversity Physical AI syllabus.
Target audience: University students with some programming experience
Include:
- Conceptual overview (2000 words)
- Learning objectives
- Real-world use cases
- References to authoritative sources
```

#### 2.2 ROS 2 & Isaac Sim Code Examples
**Primary Agent**: `ros2-humble-isaac-expert`
**Reason**: Expert in ROS 2 Humble compatibility, Python typing, package structure, Isaac Sim
**Tasks**:
- Generate complete, executable ROS 2 Humble code examples
- Create proper `package.xml` and `setup.py` files
- Enforce strict Python typing
- Explain "why" behind code choices
- Mention hardware constraints

**Invocation Example**:
```
Write a ROS 2 Humble publisher node example in Python that sends velocity commands to /cmd_vel.
Requirements:
- Complete, runnable code with all imports
- Proper package.xml and setup.py
- Strict Python type hints
- Inline comments explaining each step
- Mention hardware considerations (e.g., processing constraints)
- Include execution instructions
```

#### 2.3 Code Review & Validation
**Primary Agent**: `ros2-humble-isaac-expert`
**Reason**: Expert at reviewing ROS 2 code for compatibility, style, completeness
**Tasks**:
- Review all generated code examples
- Verify ROS 2 Humble compatibility
- Check package structure
- Validate Python typing
- Ensure "why" is explained

**Invocation Example**:
```
Review this ROS 2 Python publisher node code:
[paste code]

Check for:
- ROS 2 Humble compatibility
- Proper package.xml/setup.py
- Strict Python typing
- Clarity of explanations
- Hardware consideration mentions
```

#### 2.4 Exercise & Quiz Generation
**Primary Agent**: `docusaurus-quiz-generator`
**Reason**: Expert at generating MCQs in Docusaurus Quiz plugin format
**Tasks**:
- Generate 3-5 MCQs per chapter
- Focus on understanding vs. recall
- Create plausible distractors
- Format for Docusaurus Quiz plugin

**Invocation Example**:
```
Generate 5 multiple-choice questions from this chapter on "ROS 2 Publisher Nodes":
[paste chapter content]

Requirements:
- Focus on understanding and application, not just recall
- Plausible distractors addressing common misconceptions
- Format for Docusaurus Quiz plugin
```

---

### Phase 3: Robotics-Themed UI & Visual System

**Plan References**: ClaudeUIDesignAgent, ClaudeSVGAgent, ClaudeAnimationAgent

**Actual Agents to Use**:

#### 3.1 Custom Docusaurus Theme
**Primary Agent**: `docusaurus-frontend-architect`
**Reason**: Expert in Docusaurus theming and custom components
**Tasks**:
- Create custom theme configuration
- Implement color palette (Electric Blue + Mechanical Orange)
- Set up custom CSS structure
- Configure dark mode

**Invocation Example**:
```
Create a custom Docusaurus theme for a Physical AI & Robotics course.
Color palette:
- Primary: Electric Blue (#0066CC) - represents AI/digital
- Accent: Mechanical Orange (#FF6600) - represents physical
Theme requirements:
- Professional, modern look
- Dark mode optimized
- Good contrast ratios (WCAG AA minimum)
- Support for code syntax highlighting
```

#### 3.2 UI Components & Layout
**Primary Agent**: `ui-ux-expert`
**Reason**: Expert in UI/UX design, CSS/SCSS, accessibility, responsive design
**Tasks**:
- Design hero section layout
- Create chatbot widget design
- Ensure WCAG accessibility compliance
- Implement mobile responsiveness
- Design visual distinctions for AI content

**Invocation Example**:
```
Design a floating chatbot widget for the course website.
Requirements:
- Bottom-right corner placement
- Expandable/collapsible
- Clean, modern aesthetic matching robotics theme (Electric Blue #0066CC)
- WCAG AAA contrast ratios
- Mobile responsive (works on iPhone SE+)
- Keyboard accessible
Provide CSS/SCSS code and accessibility notes.
```

#### 3.3 Animations & Interactions
**Primary Agent**: `ui-ux-expert`
**Reason**: Handles CSS animations and visual effects
**Tasks**:
- Create floating animation for hero robot
- Implement fade-in on scroll
- Add hover states
- Respect prefers-reduced-motion

**Invocation Example**:
```
Create CSS animations for:
1. Robot illustration floating effect (3s loop, subtle)
2. Fade-in on scroll for content sections
3. Code block highlights on hover

Requirements:
- Respect prefers-reduced-motion media query
- GPU-accelerated (use transforms)
- No performance issues on low-end devices
```

#### 3.4 SVG Diagrams
**Agent**: Use Claude Code directly or manual tools (Figma, draw.io)
**Reason**: SVG generation requires specific diagram context; use human designer for complex diagrams
**Tasks**:
- ROS 2 computation graph diagrams
- Robot coordinate frame diagrams
- Sensor data flow diagrams
- Architecture diagrams

**Note**: For simple diagrams, prompt Claude Code with specific requirements. For complex diagrams, use design tools.

---

### Phase 4: RAG Chatbot Backend Architecture

**Plan References**: RAGOrchestratorAgent, DocumentChunkingAgent, EmbeddingAgent, AnswerValidationAgent

**Actual Agents to Use**:

#### 4.1 Document Ingestion & Chunking
**Agent**: Use Claude Code directly
**Reason**: Standard RAG pipeline implementation, no specialized agent needed
**Tasks**:
- Implement document loader for Markdown files
- Create text splitting logic (500 tokens, 50 overlap)
- Generate embeddings with OpenAI
- Store in Qdrant with metadata

#### 4.2 RAG Query Logic
**Agent**: Use Claude Code directly
**Reason**: Standard RAG pattern implementation
**Tasks**:
- Implement semantic search in Qdrant
- Build prompts with context
- Generate responses with OpenAI
- Extract and format source citations

#### 4.3 FastAPI Endpoints
**Agent**: Use Claude Code directly
**Reason**: Standard FastAPI endpoint creation
**Tasks**:
- Create `/api/chat/query` endpoint
- Implement request/response models (Pydantic)
- Add error handling
- Log queries to database

---

### Phase 5: Embedded Chat UI Integration

**Plan References**: ChatUIAgent, ContextWindowAgent

**Actual Agents to Use**:

#### 5.1 Chat Widget Component
**Primary Agent**: `docusaurus-frontend-architect`
**Reason**: Expert in creating Docusaurus React components with backend integration
**Tasks**:
- Create React chat widget component
- Implement message state management (useState)
- Integrate with backend API (axios/fetch)
- Add to Docusaurus Root component
- Handle loading states and errors

**Invocation Example**:
```
Create a React chat widget component for Docusaurus that:
- Floats in bottom-right corner
- Expands/collapses on click
- Maintains message history
- Calls /api/chat/query endpoint
- Displays responses with source citations as clickable links
- Shows loading indicator while waiting
- Handles errors gracefully

Provide complete TypeScript code with proper typing.
```

#### 5.2 Selection-Based Q&A
**Primary Agent**: `docusaurus-frontend-architect`
**Reason**: Requires DOM manipulation and React lifecycle knowledge
**Tasks**:
- Implement text selection detection
- Create context menu for "Ask about this"
- Send selected text to backend with mode="selection"
- Display constrained responses

**Invocation Example**:
```
Add selection-based Q&A to the chat widget:
- Detect when user highlights text on page
- Show "Ask about this" button near selection
- When clicked, open chat widget with selected text as context
- Send to API with mode="selection" and selected_text parameter
Provide React/TypeScript implementation.
```

#### 5.3 UI/UX Polish
**Primary Agent**: `ui-ux-expert`
**Reason**: Ensures chat widget meets accessibility and UX standards
**Tasks**:
- Review chat widget for WCAG compliance
- Ensure keyboard navigation works
- Optimize for mobile (touch-friendly)
- Test contrast ratios

**Invocation Example**:
```
Review this chat widget component for:
- WCAG AAA accessibility (contrast, keyboard nav, ARIA labels)
- Mobile responsiveness (works on 320px screens)
- Visual clarity (message bubbles distinct, sources readable)
Provide CSS/accessibility improvements.
```

---

### Phase 6: Reusable Intelligence (Claude Subagents & Skills)

**Plan References**: SubagentArchitectAgent, SkillValidationAgent

**Actual Agents to Use**:

#### 6.1 Agent Documentation
**Agent**: Use Claude Code directly
**Reason**: Documentation task, straightforward
**Tasks**:
- Document all 6 agents in `.claude/agents/` with:
  - Purpose and capabilities
  - When to use each agent
  - Example invocations
  - Input/output expectations
- Create `docs/agent-guide.md`
- Update agent registry

#### 6.2 Agent Skills Definition
**Agent**: Use Claude Code directly
**Reason**: Defining skill contracts is a specification task
**Tasks**:
- Define 5+ reusable skills:
  - ROS 2 Command Validation
  - Isaac Sim API Lookup
  - Python Code Linting
  - Gazebo Physics Validation
  - Markdown Citation Formatting
- Create input/output schemas (JSON)
- Write usage examples
- Implement test cases (5+ per skill)

---

### Phase 7: Authentication & User Profiling

**Plan References**: AuthIntegrationAgent, UserProfileAgent

**Actual Agents to Use**:

#### 7.1 Better-Auth Setup
**Agent**: `docusaurus-frontend-architect`
**Reason**: Expert in authentication flows in Docusaurus/React
**Tasks**:
- Integrate Better-Auth library
- Create signup/signin components
- Implement email verification flow
- Add password reset functionality
- Secure session management

**Invocation Example**:
```
Integrate Better-Auth into the Docusaurus application:
- Signup flow with email/password
- Email verification (send verification link)
- Signin flow with session management
- Password reset flow
- React components for auth forms
Provide complete implementation with TypeScript.
```

#### 7.2 Profile Setup UI
**Primary Agent**: `ui-ux-expert`
**Reason**: Ensures profile setup form is user-friendly and accessible
**Tasks**:
- Design profile setup form (3 questions)
- Ensure clear labels and help text
- Mobile-friendly design
- Accessible form controls

**Invocation Example**:
```
Design a user profile setup form with 3 questions:
1. Software experience (Beginner/Intermediate/Advanced)
2. Hardware access (RTX GPU/Jetson Orin/Cloud Only/None)
3. Robotics background (None/Student/Professional/Researcher)

Requirements:
- Clear, friendly UI
- Help tooltips explaining each option
- Mobile responsive
- WCAG AA compliant
Provide React component and CSS.
```

#### 7.3 Personalization Logic
**Primary Agent**: `content-personalization-expert`
**Reason**: Expert in adapting content based on user profile
**Tasks**:
- Implement UserProfileAgent logic (profile → parameters)
- Implement PersonalizationAgent logic (adapt responses)
- Design caching strategy for low latency (<2s)
- Define fallback strategies for missing profile data

**Invocation Example**:
```
Design the personalization logic that converts user profiles to chatbot parameters:

Input: User profile with software_experience, hardware_access, robotics_background
Output: Personalization parameters like:
- skip_python_basics (boolean)
- prioritize_simulation (boolean)
- use_industry_terminology (boolean)

Requirements:
- Handle missing profile fields gracefully (fallback to defaults)
- Cache parameters for low latency (<100ms)
- Explain the logic for each parameter mapping
```

---

### Phase 8: Chapter-Level Personalization

**Plan References**: ChapterAdaptationAgent, PersonalizationAgent, UserContextAgent

**Actual Agents to Use**:

#### 8.1 Personalization UI
**Primary Agent**: `docusaurus-frontend-architect`
**Reason**: Expert in Docusaurus components and React state management
**Tasks**:
- Create "Personalize Chapter" button component
- Implement modal with 3 sliders (Depth, Focus, Assumptions)
- Persist preferences to backend
- Display visual indicators for personalized chapters

**Invocation Example**:
```
Create a chapter personalization component:
- "Personalize Chapter" button on every chapter page
- Modal with 3 customization options:
  1. Depth (Overview/Balanced/Deep)
  2. Example Focus (Software/Balanced/Hardware)
  3. Assumptions (Beginner/Balanced/Advanced)
- Save preferences via API call to /api/chapters/{slug}/preferences
- Show saved indicator when chapter is personalized
Provide React/TypeScript component.
```

#### 8.2 Personalization Logic
**Primary Agent**: `content-personalization-expert`
**Reason**: Expert in content adaptation strategies
**Tasks**:
- Design adaptation logic for Depth levels
- Design adaptation logic for Example Focus
- Design adaptation logic for Assumptions
- Implement caching (<50ms preference retrieval)
- Override global profile settings for specific chapters

**Invocation Example**:
```
Design the chapter-level personalization logic:

When Depth="Overview":
- Summarize concepts
- Remove advanced details
- Provide high-level explanations

When Depth="Deep":
- Include edge cases
- Add advanced features
- Provide detailed technical explanations

When Focus="Software":
- Prioritize simulation examples
- Include cloud alternatives

When Focus="Hardware":
- Prioritize physical deployment
- Include hardware-specific commands

Ensure preferences are cached for <50ms retrieval.
```

---

### Phase 9: Urdu Translation Feature

**Plan References**: UrduTranslationAgent, TechnicalLanguageValidatorAgent

**Actual Agents to Use**:

#### 9.1 Translation UI
**Primary Agent**: `docusaurus-frontend-architect`
**Reason**: Expert in Docusaurus components
**Tasks**:
- Create "Translate to Urdu" button
- Implement translation loading state
- Display translated content
- Add "View in English" toggle

**Invocation Example**:
```
Create a translation component for Docusaurus chapters:
- "Translate to Urdu" button
- Loading indicator during translation
- Display translated content when ready
- "View in English" button to switch back
- Handle errors gracefully
Provide React/TypeScript implementation.
```

#### 9.2 Translation Logic & Glossary
**Primary Agent**: `content-personalization-expert`
**Reason**: Expert in translation (including Roman Urdu), content adaptation, technical term preservation
**Tasks**:
- Design translation pipeline (DeepL/Google Cloud)
- Create robotics glossary (100+ terms)
- Implement technical term preservation logic
- Design caching strategy
- Handle code snippet preservation

**Invocation Example**:
```
Design the Urdu translation system:

Requirements:
- Use DeepL API for translation
- Preserve technical terms (ROS 2, URDF, Isaac Sim) in English
- Create robotics glossary mapping:
  - "publisher" → "پبلشر" (transliteration)
  - "node" → "نوڈ"
  - Keep acronyms in English
- Don't translate code snippets
- Cache translations to avoid redundant API calls

Provide translation pipeline logic and glossary structure.
```

---

### Phase 10: QA, Validation & Compliance Review

**Plan References**: QAValidationAgent, SpecComplianceAgent

**Actual Agents to Use**:

#### 10.1 Spec Compliance Validation
**Agent**: Use Claude Code directly
**Reason**: Checklist validation is straightforward
**Tasks**:
- Go through all 200+ acceptance criteria from specs
- Validate each checkpoint
- Generate compliance report
- Flag any failures

#### 10.2 Code Quality Review
**Primary Agent**: `ros2-humble-isaac-expert`
**Reason**: Expert at reviewing ROS 2 code for quality and standards
**Tasks**:
- Review all 56 chapters' code examples
- Verify ROS 2 Humble compatibility
- Check Python typing
- Validate package structures
- Test code execution

**Invocation Example**:
```
Review all code examples in Module 2 (ROS 2) for:
- ROS 2 Humble compatibility
- Proper package.xml and setup.py
- Strict Python typing
- Executability (can they run without errors?)
- Best practices adherence
Generate a quality report.
```

#### 10.3 Accessibility Audit
**Primary Agent**: `ui-ux-expert`
**Reason**: Expert in WCAG compliance and accessibility
**Tasks**:
- Audit entire site for WCAG 2.1 AA compliance
- Check contrast ratios
- Verify keyboard navigation
- Test screen reader compatibility
- Generate accessibility report

**Invocation Example**:
```
Conduct a WCAG 2.1 AA accessibility audit of the course website:
- Check all pages for contrast ratios
- Verify keyboard navigation works throughout
- Test with screen reader (NVDA/JAWS)
- Validate ARIA labels
- Check form accessibility
Provide detailed audit report with fixes.
```

---

### Phase 11: Final Deployment & Release

**Plan References**: DeploymentAgent, ReleaseManagerAgent

**Actual Agents to Use**:

#### 11.1 Deployment
**Agent**: Use Claude Code directly
**Reason**: Deployment is scripted via GitHub Actions
**Tasks**:
- Verify GitHub Actions workflows
- Deploy to GitHub Pages
- Deploy backend to cloud provider
- Configure environment variables
- Set up monitoring

#### 11.2 Documentation
**Agent**: Use Claude Code directly
**Reason**: Documentation writing is straightforward
**Tasks**:
- Write README.md
- Create docs/architecture.md
- Write docs/dev-setup.md
- Create CHANGELOG.md
- Write release notes

---

## Agent Invocation Best Practices

### 1. Use the Task Tool with Specific Agents

Instead of generic prompts, invoke specific agents:

```
Good:
"I'm going to use the Task tool to launch the robotics-textbook-writer agent
to generate a chapter on ROS 2 publishers."

Bad:
"Generate a chapter on ROS 2 publishers."
```

### 2. Provide Context and Requirements

Always include:
- What you need (e.g., "code example", "UI component", "documentation")
- Target audience or constraints
- Specific requirements or standards
- Expected output format

### 3. Reference the Agent's Expertise

Align your request with the agent's described capabilities:

```
For robotics-textbook-writer:
- "Explain the fundamentals of..."
- "Generate a section on..."
- "Provide ROS 2 examples for..."

For docusaurus-frontend-architect:
- "Create a React component that..."
- "Integrate authentication into..."
- "Modify the Docusaurus layout to..."

For content-personalization-expert:
- "Design adaptation logic for..."
- "Implement caching for personalization..."
- "Translate this content to Urdu..."
```

### 4. Chain Agents for Complex Workflows

For content authoring (Phase 2), use this sequence:

1. `robotics-textbook-writer` → Generate conceptual explanation
2. `ros2-humble-isaac-expert` → Generate code examples with proper package structure
3. `ros2-humble-isaac-expert` → Review code for quality
4. `docusaurus-quiz-generator` → Generate MCQs from content

### 5. Validate Agent Outputs

After agent invocation:
- Review output for accuracy
- Test code examples
- Verify formatting (especially for Docusaurus components)
- Check for constitutional compliance (no hallucinations, citations included)

---

## Summary: Agent-to-Phase Matrix

| Phase | Primary Agents |
|-------|---------------|
| 0. Governance | None (manual) |
| 1. Infrastructure | `docusaurus-frontend-architect` |
| 2. Content Authoring | `robotics-textbook-writer`, `ros2-humble-isaac-expert`, `docusaurus-quiz-generator` |
| 3. UI & Visual | `docusaurus-frontend-architect`, `ui-ux-expert` |
| 4. RAG Backend | Claude Code (standard implementation) |
| 5. Chat UI | `docusaurus-frontend-architect`, `ui-ux-expert` |
| 6. Reusable Intelligence | Claude Code (documentation) |
| 7. Authentication | `docusaurus-frontend-architect`, `ui-ux-expert`, `content-personalization-expert` |
| 8. Chapter Personalization | `docusaurus-frontend-architect`, `content-personalization-expert` |
| 9. Urdu Translation | `docusaurus-frontend-architect`, `content-personalization-expert` |
| 10. QA & Validation | `ros2-humble-isaac-expert`, `ui-ux-expert` |
| 11. Deployment | Claude Code (scripts) |

---

## Next Steps

1. **Team Onboarding**: Ensure all team members understand which agents to use for each task
2. **Agent Testing**: Test each agent with sample invocations before production use
3. **Workflow Integration**: Integrate agent invocations into development workflow (scripts, documentation)
4. **Feedback Loop**: Collect feedback on agent effectiveness and refine invocation patterns

---

**This agent mapping ensures we use the actual, specialized agents from `.claude/agents/` rather than generic placeholders, maximizing the quality and efficiency of our implementation workflow.**
