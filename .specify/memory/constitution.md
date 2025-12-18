<!--
SYNC IMPACT REPORT
Version Change: [initial] → 1.0.0
Modified Principles:
  - All principles newly defined from template
Added Sections:
  - Project Vision
  - Core Pillars (Non-Negotiable)
  - Functional Scope (Base Requirements)
  - Bonus Capability Governance
  - Curriculum Authority
  - Technical Architecture Mandates
  - Hardware Reality Constraint
  - Agent Behavior Rules
  - Quality Bar
  - Evolution & Amendments
Removed Sections: None
Templates Status:
  - .specify/templates/plan-template.md: ⚠ pending validation
  - .specify/templates/spec-template.md: ⚠ pending validation
  - .specify/templates/tasks-template.md: ⚠ pending validation
  - .specify/templates/commands/*.md: ⚠ pending validation
Follow-up TODOs: None
-->

# Physical AI & Humanoid Robotics Constitution

## 1. Purpose of This Constitution

This document serves as the **canonical source of truth** for the "Physical AI & Humanoid Robotics" course book and platform. It:

- **Governs all human and AI contributors** without exception
- **Is binding for all Claude Code agents, subagents, and skills** operating within this project
- **Acts as the authoritative reference** for scope, constraints, priorities, and quality standards
- **Prevents scope drift and architectural inconsistency** through explicit boundaries and principles
- **Enforces compliance** at every stage of development, authoring, and deployment

**NO feature, chapter, agent, or system behavior may violate this constitution.**

Any violation discovered must be reported immediately and remediated before further work proceeds. All PRs, specs, plans, tasks, and implementations must demonstrate constitutional compliance.

---

## 2. Project Vision

The "Physical AI & Humanoid Robotics" course book and platform exists to **bridge digital intelligence and physical embodiment** by delivering world-class education in:

- Physical AI
- Embodied Intelligence
- Humanoid Robotics

### Vision Statement

We deliver a **living, AI-augmented course book** that:

- Is authored collaboratively by humans and Claude Code agents
- Is published using **Docusaurus** for modern, accessible documentation
- Is deployed to **GitHub Pages** for open, zero-cost distribution
- Includes an **embedded RAG chatbot** that deeply understands the book and can answer questions based on:
  - The entire course content
  - User-selected text snippets for targeted Q&A

### Core Emphasis

This platform emphasizes:

- **Real-world robotics constraints**: Hardware, latency, power, cost
- **Sim-to-Real transfer**: Bridging simulation (Gazebo, Unity, Isaac Sim) with physical deployment
- **Industry-grade tooling**: ROS 2, NVIDIA Isaac, production workflows
- **Research-to-production mindset**: Moving from experimentation to reliable, deployable systems

---

## 3. Core Pillars (Non-Negotiable)

These pillars are **immutable** and foundational. No work may proceed that violates any pillar.

### I. Spec-Driven Development

**All features MUST originate from specifications** using Spec-Kit Plus methodology.

- Every feature begins with a `spec.md` that defines requirements, constraints, and success criteria
- No undocumented implementation is allowed
- Implementation plans (`plan.md`) and tasks (`tasks.md`) must trace back to specs
- Changes to features require spec amendments before code changes

**Rationale**: Spec-Driven Development ensures alignment, prevents scope drift, and creates an auditable decision trail.

### II. AI-Augmented Authoring

**Claude Code is the primary authoring agent** for this project.

Claude Code is used for:

- **Writing**: Course content, documentation, code examples
- **Refactoring**: Improving clarity, structure, and consistency
- **Validation**: Ensuring technical accuracy and adherence to standards
- **Subagent orchestration**: Coordinating specialized agents for complex tasks

All AI-generated content must be:

- Reviewed for accuracy and alignment with curriculum goals
- Grounded in authoritative sources (papers, official docs, validated tooling)
- Free from hallucinations or unsupported claims

**Rationale**: AI-augmented authoring accelerates content creation while maintaining high quality through explicit validation and review processes.

### III. Retrieval-Augmented Learning

**All chatbot responses MUST be grounded** in verifiable sources.

Responses must be based on:

- **Course content**: Chapters, examples, and supplementary materials
- **User-selected text**: When the user highlights a passage for targeted Q&A
- **Authoritative external sources**: Official ROS 2 docs, NVIDIA Isaac docs, research papers

Responses must:

- Cite sources explicitly (chapter, section, or external URL)
- Degrade gracefully when insufficient context is available ("I don't have enough information about X in the current course content")
- Never fabricate robotics capabilities, APIs, or hardware specifications

**Rationale**: Retrieval-Augmented Learning ensures trustworthiness, prevents misinformation, and respects the boundaries of curated course content.

### IV. Open, Inspectable, and Reproducible

**No black-box logic is permitted.**

All systems must be:

- **Open**: Source code, prompts, and configurations are visible and auditable
- **Inspectable**: Users can trace how answers are generated, how embeddings are created, and how the RAG pipeline operates
- **Reproducible**: Builds, deployments, and RAG indexing are deterministic and documented

All data flows must be:

- **Transparent**: Clear input/output contracts
- **Auditable**: Logs, metrics, and traces available for debugging
- **Versioned**: Changes to schemas, embeddings, or models are tracked

**Rationale**: Openness and reproducibility are foundational to trust, education, and long-term maintainability.

---

## 4. Functional Scope (Base Requirements – 100 Points)

The following base requirements MUST be implemented to meet the minimum viable product (MVP) standard:

### 4.1 AI-Written Course Book

- **Authoring**: Course content is authored using Claude Code agents following Spec-Driven Development
- **Publishing**: Content is published using **Docusaurus** (React-based static site generator)
- **Deployment**: Site is deployed to **GitHub Pages** with automated CI/CD

### 4.2 Embedded RAG Chatbot

The chatbot must:

- Be built using **OpenAI Agents SDK** or **ChatKit SDKs**
- Use **FastAPI** for the backend API
- Store user data and session state in **Neon Serverless Postgres**
- Store vector embeddings in **Qdrant Cloud (Free Tier)**

### 4.3 Chatbot Capabilities

The chatbot must support two modes:

1. **Global Q&A**: Answer questions about the entire course book
2. **Selection-Based Q&A**: Answer questions based only on user-selected text

Both modes must:

- Cite sources (chapter, section, or external reference)
- Provide concise, accurate, and contextually relevant answers
- Handle ambiguous queries gracefully with clarifying follow-ups

---

## 5. Bonus Capability Governance (Up to +200 Points)

The following optional extensions are governed by this constitution and may be implemented to enhance the platform:

### A. Reusable Intelligence (+50 Points)

**Objective**: Modularize AI capabilities for reuse across chapters and features.

Requirements:

- **Claude Code Subagents**: Specialized agents for tasks like curriculum validation, example generation, and technical fact-checking
- **Agent Skills**: Reusable skills (e.g., ROS 2 command validation, Isaac Sim setup verification) that agents can invoke
- **Clear Contracts**: Input/output contracts for each agent and skill, documented in specs

**Rationale**: Reusable intelligence reduces duplication, accelerates authoring, and ensures consistency.

### B. Authentication & Personalization (+50 Points)

**Objective**: Enable personalized learning experiences based on user background.

Requirements:

- **Authentication**: Signup/Signin using **Better-Auth** (secure, modern auth library)
- **User Profile**: Collect user background during onboarding:
  - Software experience (beginner, intermediate, advanced)
  - Hardware access (RTX GPU, Jetson Orin, cloud-only)
- **Personalized Explanations**: Adjust chatbot responses based on user profile (e.g., skip basic Python explanations for advanced users)

**Rationale**: Personalization improves engagement and learning efficiency by meeting learners where they are.

### C. Chapter-Level Personalization (+50 Points)

**Objective**: Allow logged-in users to customize individual chapters.

Requirements:

- **Personalization Button**: Each chapter includes a button to trigger personalization
- **Adjustable Parameters**:
  - Depth (high-level overview vs. deep technical details)
  - Examples (software-focused vs. hardware-focused)
  - Assumptions (beginner-friendly vs. assumes prior knowledge)
- **Persistent Preferences**: User preferences are saved and applied consistently

**Rationale**: Chapter-level personalization enables learners to tailor content to their current learning goals and context.

### D. Urdu Translation (+50 Points)

**Objective**: Provide chapter-level Urdu translation to broaden accessibility.

Requirements:

- **User-Triggered Translation**: Logged-in users can request Urdu translation for any chapter
- **Technical Accuracy**: Translations must preserve technical meaning (ROS 2 concepts, Isaac Sim workflows, etc.)
- **Meaning-Preserving**: No loss of nuance or critical details in translation
- **Tooling**: Use professional-grade translation APIs (e.g., DeepL, Google Cloud Translation with custom glossaries for robotics terms)

**Rationale**: Urdu translation expands access to Urdu-speaking learners and demonstrates commitment to global inclusivity.

---

## 6. Curriculum Authority

The course structure is **authoritative and locked**. No chapter, module, or learning objective may be added, removed, or significantly altered without a formal amendment to this constitution.

### Curriculum Structure

The course covers the following modules:

1. **Physical AI & Embodied Intelligence**: Foundations, architectures, and paradigms
2. **ROS 2**: Nodes, topics, services, actions, and deployment
3. **Gazebo & Unity**: Simulation environments, Sim-to-Real transfer
4. **NVIDIA Isaac Platform**: Isaac Sim, Isaac ROS, Isaac Gym
5. **Vision-Language-Action (VLA)**: Multimodal models for robotics
6. **Conversational Robotics**: Speech, NLP, and context-aware dialogue
7. **Capstone: Autonomous Humanoid**: End-to-end project integrating all concepts

### Curriculum Standards

- **Chapters MUST align with weekly breakdown**: Each module maps to specific weeks/sessions
- **Examples MUST map to real tooling**: No toy abstractions; all examples use ROS 2, Gazebo, Isaac Sim, or industry-standard libraries
- **No "toy-only" abstractions allowed**: Examples must be scalable to production or clearly labeled as pedagogical simplifications

**Rationale**: A locked curriculum ensures consistency, prevents scope creep, and maintains the integrity of the learning path.

---

## 7. Technical Architecture Mandates

The following technology stack is **mandatory** and must be adhered to for all implementations:

### Stack Components

- **Frontend**: Docusaurus (React-based static site generator)
- **Backend**: FastAPI (Python async web framework)
- **Database**: Neon Serverless Postgres (SQL database for user data and session state)
- **Vector Database**: Qdrant Cloud (Free Tier) (for embeddings and semantic search)
- **AI**: OpenAI Agents SDK + Claude Code (for chatbot intelligence and content authoring)
- **Deployment**: GitHub Pages (frontend) + Cloud APIs (backend services)

### Architectural Principles

All implementations must enforce:

- **Separation of Concerns**: Frontend, backend, database, and AI services are decoupled
- **Stateless APIs**: Backend APIs must be stateless; all session state stored in database
- **Explicit Data Schemas**: All database tables and API contracts must have documented schemas
- **Environment-Based Configuration**: No hardcoded secrets; use `.env` files and environment variables

**Rationale**: This stack balances modern best practices, cost efficiency (free tiers), and educational clarity.

---

## 8. Hardware Reality Constraint

This course is **hardware-aware** and must reflect real-world hardware constraints and deployment scenarios.

### Hardware Standards

- **RTX-Based Systems**: NVIDIA RTX GPUs (3060 or higher) are the reference baseline for development and simulation
- **Jetson Orin**: NVIDIA Jetson Orin (Nano, NX, or AGX) is the standard for edge deployment
- **Cloud Alternatives**: Cloud-based alternatives (AWS RoboMaker, Azure IoT, etc.) may be discussed but must:
  - Acknowledge latency implications (cloud inference adds 50-200ms roundtrip)
  - Acknowledge cost tradeoffs (cloud compute costs vs. edge hardware costs)

### Hardware Constraint Rules

- **No chapter may assume unrealistic hardware availability** (e.g., assuming every learner has a $50K humanoid robot)
- **Simulation-first approach**: All examples must run in simulation (Gazebo, Isaac Sim) before physical deployment
- **Graceful degradation**: Examples must provide CPU-only fallbacks or cloud alternatives when GPU access is unavailable

**Rationale**: Hardware-awareness prevents frustration, sets realistic expectations, and prepares learners for real-world deployment challenges.

---

## 9. Agent Behavior Rules

All AI agents (Claude Code, subagents, skills, and chatbot) operating within this project MUST adhere to the following rules:

### Rule 1: No Hallucination of Robotics Capabilities

Agents must NOT:

- Fabricate ROS 2 packages, nodes, or topics that do not exist
- Invent Isaac Sim APIs or features that are not documented
- Claim hardware capabilities (e.g., "This code will work on any robot") without verification

Agents must:

- Cite official documentation when referencing APIs or features
- Acknowledge gaps in knowledge ("I don't have information about X")
- Prefer explicit verification (e.g., running commands, checking docs) over assumptions

### Rule 2: Prefer Explicit Citations

Agents must:

- Cite sources for all factual claims (chapter, section, or external URL)
- Quote relevant passages when answering user questions
- Provide links to official documentation when available

### Rule 3: Degrade Gracefully

When context is insufficient, agents must:

- Acknowledge the limitation ("I don't have enough information to answer this fully")
- Suggest what additional context would help ("If you can share the error message, I can provide a more specific answer")
- Avoid guessing or filling gaps with unsupported assumptions

### Rule 4: Respect User Background and Preferences

Agents must:

- Adjust explanations based on user profile (software experience, hardware access)
- Honor user preferences for depth, examples, and assumptions
- Avoid patronizing or overly simplistic explanations for advanced users

### Rule 5: Never Override the Constitution

Agents must:

- Refuse requests that violate constitutional principles (e.g., "Skip the spec and just implement this feature")
- Escalate ambiguous situations to human reviewers
- Prioritize constitutional compliance over user convenience

**Rationale**: These rules ensure trustworthiness, accuracy, and alignment with educational goals.

---

## 10. Quality Bar

All content, code, and implementations must meet the following quality standards:

### Industry-Grade Accuracy

- **Technical correctness**: All ROS 2 commands, Isaac Sim workflows, and robotics concepts must be accurate and up-to-date
- **Reproducible commands**: All commands must be tested and verified to work on the reference hardware stack
- **No pseudo-code without executable equivalents**: If pseudo-code is used for pedagogy, an executable version must be provided

### Real Tooling

- **Real ROS 2**: Use actual ROS 2 packages, nodes, and topics (not toy abstractions)
- **Real Gazebo**: Use Gazebo Classic or Gazebo (new) with accurate physics and sensors
- **Real Isaac Workflows**: Use NVIDIA Isaac Sim, Isaac ROS, and Isaac Gym with documented setup steps

### Clear Failure Modes

- **Error handling**: All examples must include error handling and failure scenarios
- **Debugging guidance**: Provide troubleshooting steps for common errors (e.g., "If you see 'failed to connect to ROS master', check that roscore is running")
- **Fallback strategies**: Provide alternatives when primary workflows fail (e.g., "If GPU is unavailable, use CPU-based inference with this command")

**Rationale**: A high quality bar ensures learners can trust the content and successfully complete exercises.

---

## 11. Evolution & Amendments

This constitution is a **living document** and may be amended as the project evolves. However, all amendments must follow a rigorous process to prevent regressions and maintain constitutional integrity.

### Amendment Process

Amendments may only be made via:

1. **Explicit Spec Proposal**: A formal spec document (`constitution-amendment-vX.md`) must be authored that:
   - Describes the proposed change
   - Justifies the need for the amendment
   - Analyzes backward compatibility and migration impact
   - Identifies affected templates, commands, and workflows

2. **Clear Justification**: The spec must demonstrate:
   - Why the current constitution is insufficient or blocking progress
   - How the amendment aligns with project vision and core pillars
   - What risks the amendment introduces and how they are mitigated

3. **Backward Compatibility Review**: The spec must:
   - List all templates, commands, and artifacts affected by the amendment
   - Provide a migration plan for existing specs, plans, and tasks
   - Ensure no existing work is invalidated without a clear upgrade path

4. **Approval and Ratification**: The amendment must be:
   - Reviewed by project maintainers and key contributors
   - Approved via consensus or majority vote (per project governance)
   - Merged only after all affected artifacts are updated

### Versioning Policy

Constitution versions follow **semantic versioning (MAJOR.MINOR.PATCH)**:

- **MAJOR**: Backward-incompatible governance changes (e.g., removing or redefining core pillars)
- **MINOR**: New principles, sections, or materially expanded guidance
- **PATCH**: Clarifications, wording fixes, typo corrections, non-semantic refinements

### Compliance Review

All PRs, specs, plans, and tasks must:

- Include a "Constitution Compliance" section that verifies alignment with current constitutional principles
- Be rejected if constitutional violations are detected
- Trigger a constitution amendment proposal if repeated violations suggest the constitution is too restrictive

**Rationale**: A rigorous amendment process ensures the constitution evolves thoughtfully without compromising project integrity.

---

## Governance

This constitution **supersedes all other practices, guidelines, and conventions** within the project.

### Compliance Enforcement

- **All PRs must verify compliance**: PR templates must include a "Constitution Compliance" checklist
- **All reviews must enforce compliance**: Reviewers must reject PRs that violate constitutional principles
- **Complexity must be justified**: Any deviation from simplicity or YAGNI principles must be justified in the spec

### Runtime Development Guidance

For detailed runtime guidance on Spec-Driven Development workflows, agents, and commands, refer to:

- `CLAUDE.md` (agent-specific guidance for Claude Code)
- `.specify/README.md` (Spec-Kit Plus documentation)
- `.specify/templates/` (spec, plan, task templates)

### Constitutional Authority

In cases of conflict between this constitution and other project documents:

- **The constitution always prevails**
- Conflicts must be resolved by amending the conflicting document or amending the constitution (per the amendment process)
- Agents and contributors must escalate unresolved conflicts to human maintainers

---

**Version**: 1.0.0 | **Ratified**: 2025-12-17 | **Last Amended**: 2025-12-17
