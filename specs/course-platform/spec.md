# Feature Specification: Physical AI & Humanoid Robotics – AI-Spec Driven Interactive Course Book

**Feature Branch**: `001-course-platform`
**Created**: 2025-12-17
**Status**: Draft
**Input**: User description: "Create a full, formal specification for Physical AI & Humanoid Robotics – AI-Spec Driven Interactive Course Book with AI agents, authentication, and personalization features"

**Constitutional Compliance**: This specification adheres to all principles defined in `constitution.md` v1.0.0, including Spec-Driven Development, AI-Augmented Authoring, Retrieval-Augmented Learning, and Open/Inspectable/Reproducible systems.

---

## Executive Summary

This specification defines the complete Physical AI & Humanoid Robotics course platform: an AI-augmented, interactive course book that bridges digital intelligence and physical robotics embodiment. The platform consists of:

1. **Base System (100 points)**: Docusaurus-based course book, GitHub Pages deployment, RAG chatbot (OpenAI/FastAPI/Neon/Qdrant)
2. **Reusable AI Intelligence (+50 points)**: Claude Code subagents and skills for content generation and validation
3. **Authentication & User Profiling (+50 points)**: Better-Auth authentication with user background capture
4. **Chapter-Level Personalization (+50 points)**: Dynamic content adaptation based on user preferences
5. **Urdu Translation (+50 points)**: Technical-accurate chapter translation

**Total Scope**: 300 points (100 base + 200 bonus)

**Technology Stack** (Constitutional Mandate):
- Frontend: Docusaurus (React-based SSG)
- Backend: FastAPI (Python async)
- Database: Neon Serverless Postgres
- Vector DB: Qdrant Cloud (Free Tier)
- AI: OpenAI Agents SDK + Claude Code
- Deployment: GitHub Pages + Cloud APIs
- Auth: Better-Auth

**Curriculum** (Constitutional Authority - Locked):
1. Physical AI & Embodied Intelligence
2. ROS 2
3. Gazebo & Unity
4. NVIDIA Isaac Platform
5. Vision-Language-Action (VLA)
6. Conversational Robotics
7. Capstone: Autonomous Humanoid

---

## User Scenarios & Testing

### User Story 1 - Course Content Discovery and Learning (Priority: P1)

A robotics engineering student wants to learn Physical AI concepts by reading structured course content and asking questions to deepen understanding.

**Why this priority**: Core value proposition - without readable course content and Q&A capability, the platform has no purpose. This is the minimum viable product.

**Independent Test**: Can be fully tested by publishing a single chapter (e.g., "Introduction to Physical AI") to GitHub Pages and verifying that the embedded chatbot can answer questions about that chapter content. Delivers immediate educational value.

**Acceptance Scenarios**:

1. **Given** a user visits the course website, **When** they navigate to any chapter, **Then** they see well-formatted course content with code examples, diagrams, and explanations
2. **Given** a user is reading a chapter, **When** they type a question in the chatbot widget, **Then** the chatbot responds with an answer grounded in course content and cites specific sections
3. **Given** a user selects text in a chapter, **When** they ask a question about the selected text, **Then** the chatbot responds based only on the selected context and cites it explicitly
4. **Given** a user asks a question outside the course scope, **When** the chatbot lacks sufficient context, **Then** it responds with "I don't have enough information about X in the current course content" and suggests where to find related information
5. **Given** course content is updated, **When** the site is redeployed, **Then** the chatbot's knowledge reflects the latest content without manual reindexing

---

### User Story 2 - Personalized Learning Experience (Priority: P2)

A learner with advanced Python skills but no hardware access wants to skip beginner programming explanations and focus on software-only examples that work in simulation.

**Why this priority**: Significantly improves learning efficiency and engagement by meeting learners where they are. Builds on the base chatbot by making responses adaptive rather than one-size-fits-all.

**Independent Test**: Can be tested by creating a user account with "Advanced Software / No Hardware" profile, asking the chatbot a question about ROS 2, and verifying the response skips Python basics and focuses on simulation-based examples.

**Acceptance Scenarios**:

1. **Given** a new user visits the site, **When** they click "Sign Up", **Then** they are prompted to create an account with email/password and provide their software experience level (Beginner/Intermediate/Advanced) and hardware access (RTX GPU/Jetson Orin/Cloud Only/None)
2. **Given** a logged-in user with "Beginner" software experience, **When** they ask about Python code in a chapter, **Then** the chatbot provides beginner-friendly explanations with Python fundamentals
3. **Given** a logged-in user with "Advanced" software experience, **When** they ask about Python code in a chapter, **Then** the chatbot assumes Python proficiency and skips basic explanations
4. **Given** a logged-in user with "No Hardware" access, **When** they ask about deployment examples, **Then** the chatbot prioritizes simulation-based and cloud-based alternatives
5. **Given** a logged-in user with "Jetson Orin" access, **When** they ask about deployment examples, **Then** the chatbot provides Jetson-optimized commands and edge deployment guidance
6. **Given** a user updates their profile, **When** they interact with the chatbot again, **Then** responses reflect the updated profile immediately

---

### User Story 3 - Chapter-Level Content Customization (Priority: P3)

A learner wants to customize a specific chapter to focus on hardware implementation details rather than high-level theory, and save this preference for future sessions.

**Why this priority**: Provides fine-grained control over learning depth and focus. Builds on user profiling by allowing per-chapter adjustments. Less critical than global personalization but valuable for advanced learners.

**Independent Test**: Can be tested by logging in, navigating to a chapter (e.g., "ROS 2 Nodes"), clicking "Personalize Chapter", selecting "Deep Technical Details + Hardware-Focused Examples", and verifying the chatbot's responses for that chapter reflect the preference while other chapters remain unaffected.

**Acceptance Scenarios**:

1. **Given** a logged-in user is reading a chapter, **When** they click the "Personalize Chapter" button, **Then** they see a modal with sliders/options for Depth (Overview/Balanced/Deep), Example Focus (Software/Balanced/Hardware), and Assumptions (Beginner-Friendly/Balanced/Assumes Prior Knowledge)
2. **Given** a user adjusts chapter personalization settings, **When** they click "Save", **Then** the chatbot's responses for that specific chapter reflect the new settings
3. **Given** a user has personalized a chapter, **When** they return to that chapter in a later session, **Then** their personalization preferences are preserved
4. **Given** a user has personalized one chapter, **When** they interact with a different chapter, **Then** the other chapter uses their global profile settings (not the personalized chapter's settings)
5. **Given** a user clicks "Reset to Default" in chapter personalization, **When** they confirm, **Then** the chapter reverts to using global profile settings

---

### User Story 4 - Multilingual Access (Urdu Translation) (Priority: P4)

An Urdu-speaking learner with strong English reading skills wants to read a chapter in Urdu to better understand complex robotics terminology in their native language.

**Why this priority**: Expands accessibility and demonstrates commitment to inclusivity. Lower priority because it's a bonus feature that doesn't affect core learning functionality, and most robotics literature is in English.

**Independent Test**: Can be tested by logging in, navigating to a chapter, clicking "Translate to Urdu", waiting for translation to complete, and verifying that technical terms (e.g., "ROS 2 node", "Isaac Sim") are accurately preserved while explanatory text is translated.

**Acceptance Scenarios**:

1. **Given** a logged-in user is reading a chapter, **When** they click "Translate to Urdu", **Then** the system initiates translation and displays a loading indicator
2. **Given** translation is complete, **When** the page refreshes, **Then** the chapter content is displayed in Urdu with technical terms preserved accurately (e.g., "ROS 2 node" remains "ROS 2 node" not translated incorrectly)
3. **Given** a chapter is translated to Urdu, **When** the user clicks "View in English", **Then** the original English content is displayed immediately (no re-translation needed)
4. **Given** a chapter has been translated, **When** another user requests Urdu translation for the same chapter, **Then** the cached translation is served (no redundant API calls)
5. **Given** course content is updated, **When** a user views a previously translated chapter, **Then** they see a notice "Translation may be outdated. Click here to re-translate."

---

### User Story 5 - AI-Assisted Content Authoring (Priority: P1)

A course author uses Claude Code subagents to generate a new chapter section on "Sim-to-Real Transfer", ensuring technical accuracy and pedagogical clarity.

**Why this priority**: Core to the constitutional pillar of AI-Augmented Authoring. Without reusable AI agents, content creation becomes manual and inconsistent. This is critical for scaling the curriculum.

**Independent Test**: Can be tested by invoking the `ConceptExplainerAgent` with input "Explain Sim-to-Real transfer in 3 paragraphs" and verifying that: (1) the output is technically accurate, (2) it cites authoritative sources, (3) it includes a practical example, and (4) it's reusable across multiple chapters without hard-coded coupling.

**Acceptance Scenarios**:

1. **Given** a course author needs to explain a robotics concept, **When** they invoke `ConceptExplainerAgent` with a concept name and target audience, **Then** the agent generates a clear, accurate explanation with citations to authoritative sources
2. **Given** a course author needs executable code examples, **When** they invoke `CodeExampleAgent` with a technology (e.g., "ROS 2 publisher node") and constraints (e.g., "Python, beginner-friendly"), **Then** the agent generates a complete, tested, reproducible code example with inline comments
3. **Given** a course author writes a claim about robotics capabilities, **When** they invoke `RoboticsRealityCheckAgent` with the claim, **Then** the agent verifies the claim against official documentation and flags any inaccuracies or unsupported assumptions
4. **Given** a course author drafts a chapter section, **When** they invoke `PedagogyAgent` with the draft, **Then** the agent provides feedback on clarity, learning progression, and suggests improvements based on pedagogical best practices
5. **Given** an agent skill (e.g., "ROS 2 command validation") is defined, **When** any agent invokes the skill with a ROS 2 command, **Then** the skill returns validation results (syntax correct, dependencies available, expected output) without requiring the calling agent to understand ROS 2 internals

---

### Edge Cases

#### Content Edge Cases
- **What happens when a chapter contains no code examples?** Chatbot should still answer conceptual questions and indicate "This chapter focuses on theory; see Chapter X for hands-on examples."
- **What happens when a user asks about a topic not yet covered in the curriculum?** Chatbot responds: "This topic isn't covered in the current course. It will be addressed in [future module name] or you might find information in [external resource]."
- **What happens when embedded diagrams or videos fail to load?** Fallback to text descriptions and provide a "Report Issue" link.

#### Chatbot Edge Cases
- **What happens when Qdrant vector DB is unavailable?** Chatbot displays: "Search functionality temporarily unavailable. Please try again shortly." Logs error for monitoring.
- **What happens when OpenAI API rate limit is hit?** Chatbot queues requests and displays estimated wait time. For logged-in users, prioritize based on account tier (if applicable).
- **What happens when a user's selected text is too long (>10,000 characters)?** Chatbot responds: "Selected text is too long. Please select a shorter passage (max ~2,000 words)."

#### Authentication Edge Cases
- **What happens when a user forgets their password?** Better-Auth provides password reset flow via email with secure token.
- **What happens when a user tries to sign up with an already registered email?** System displays: "An account with this email already exists. Please sign in or reset your password."
- **What happens when a user's session expires?** Non-logged-in functionality (reading content, asking general chatbot questions) continues to work. Personalization features prompt re-authentication.

#### Personalization Edge Cases
- **What happens when a user has conflicting preferences (e.g., "Beginner" software level but "Deep Technical" chapter depth)?** Chatbot prioritizes chapter-level settings for that specific chapter, but warns: "Your chapter settings assume advanced knowledge, but your profile indicates beginner level. Consider adjusting one of these."
- **What happens when a user's hardware profile becomes outdated (e.g., they acquire a Jetson Orin)?** User can update their profile at any time. System displays a prompt every 3 months: "Has your hardware setup changed? Update your profile for better recommendations."

#### Translation Edge Cases
- **What happens when translation API returns an error?** Display: "Translation failed. Please try again later." Provide option to view machine-translated version (less accurate) or wait for manual review.
- **What happens when a translated chapter contains code snippets?** Code snippets remain in English (universally understood). Only surrounding explanatory text is translated.
- **What happens when a technical term has no Urdu equivalent?** Use transliteration (e.g., "رواس ٹو" for "ROS 2") and include English term in parentheses.

#### AI Agent Edge Cases
- **What happens when `RoboticsRealityCheckAgent` detects a critical inaccuracy in authored content?** Agent flags the section with HIGH priority and blocks publication until corrected. Provides suggested corrections with citations.
- **What happens when `CodeExampleAgent` generates code that fails tests?** Agent iterates automatically (max 3 attempts) to fix issues. If still failing, escalates to human review with error details.
- **What happens when multiple agents have conflicting recommendations?** System logs conflict for human review and defers to constitutional principles (e.g., accuracy > brevity).

---

## Requirements

### Functional Requirements

#### Base System (FR-BS-xxx)

- **FR-BS-001**: System MUST publish course content using Docusaurus with a custom theme optimized for technical documentation and code examples
- **FR-BS-002**: System MUST deploy the course website to GitHub Pages with automated CI/CD triggered on every push to the main branch
- **FR-BS-003**: System MUST embed a chatbot widget on every course page that is accessible without requiring login
- **FR-BS-004**: Chatbot MUST support two distinct query modes: (1) Global Q&A across entire course content, (2) Selection-based Q&A constrained to user-highlighted text
- **FR-BS-005**: Chatbot MUST cite sources explicitly for every factual claim (format: "Chapter X, Section Y" or external URL)
- **FR-BS-006**: Chatbot MUST degrade gracefully when context is insufficient (e.g., "I don't have enough information about X in the current course content")
- **FR-BS-007**: Chatbot backend MUST be implemented using FastAPI with async request handling
- **FR-BS-008**: System MUST store vector embeddings in Qdrant Cloud (Free Tier) for semantic search
- **FR-BS-009**: System MUST store user data and session state in Neon Serverless Postgres
- **FR-BS-010**: System MUST use OpenAI Agents SDK for chatbot intelligence and conversational flow
- **FR-BS-011**: System MUST regenerate and re-index embeddings automatically when course content is updated
- **FR-BS-012**: System MUST log all chatbot queries and responses for quality monitoring (anonymized for non-logged-in users)
- **FR-BS-013**: System MUST implement soft rate limiting: display friendly usage warnings at 50 and 100 queries/day, but allow continued access
- **FR-BS-014**: System MUST implement abuse protection: block users/IPs exceeding 200 queries/day with clear explanation and appeal process

#### AI Intelligence (FR-AI-xxx)

- **FR-AI-001**: System MUST provide a `ConceptExplainerAgent` that generates clear explanations of robotics concepts with authoritative citations
- **FR-AI-002**: `ConceptExplainerAgent` MUST accept parameters: concept name, target audience (beginner/intermediate/advanced), max word count
- **FR-AI-003**: System MUST provide a `CodeExampleAgent` that generates executable, tested code examples for specified technologies (ROS 2, Gazebo, Isaac Sim)
- **FR-AI-004**: `CodeExampleAgent` MUST validate generated code by running it in an isolated Python venv with mocked dependencies before returning
- **FR-AI-004a**: Code validation sandbox MUST create fresh Python venv per test, install required packages, execute code, capture output, and destroy venv
- **FR-AI-004b**: Code validation MUST use mocked/stubbed versions of ROS 2, Gazebo, and Isaac Sim APIs (no actual robot stack installation required)
- **FR-AI-004c**: Code validation MUST complete within 10 seconds per example (fast iteration for authoring workflow)
- **FR-AI-005**: System MUST provide a `RoboticsRealityCheckAgent` that verifies technical claims against official documentation and research papers
- **FR-AI-006**: `RoboticsRealityCheckAgent` MUST flag claims that are unsupported, outdated, or contradict authoritative sources
- **FR-AI-007**: System MUST provide a `PedagogyAgent` that reviews content for pedagogical quality (clarity, progression, examples)
- **FR-AI-008**: All agents MUST expose their capabilities via well-defined contracts (input schema, output schema, error codes)
- **FR-AI-009**: System MUST provide reusable agent skills (e.g., "ROS 2 command validation", "Isaac Sim API lookup") that are callable by any agent
- **FR-AI-010**: Agent skills MUST be documented with usage examples and expected inputs/outputs
- **FR-AI-011**: Agents MUST NOT hallucinate robotics capabilities, APIs, or hardware specifications (Constitutional Rule 1)
- **FR-AI-012**: Agents MUST prefer explicit citations from course text or external documentation (Constitutional Rule 2)
- **FR-AI-013**: Agents MUST degrade gracefully when context is insufficient (Constitutional Rule 3)
- **FR-AI-014**: System MUST provide a CLI tool that scans Markdown files for agent invocation annotations (HTML comments) and executes agent directives inline
- **FR-AI-015**: Agent annotations MUST follow format: `<!-- @AgentName param="value" -->` and be replaced with generated content in-place

#### Authentication & User Profiling (FR-AU-xxx)

- **FR-AU-001**: System MUST implement authentication using Better-Auth library
- **FR-AU-002**: System MUST support signup with email and password, with email verification required before full access
- **FR-AU-003**: System MUST support signin with email and password, with secure password hashing (bcrypt or Argon2)
- **FR-AU-004**: System MUST support password reset flow via email with time-limited secure tokens
- **FR-AU-005**: During signup, system MUST collect user profile data: software experience (Beginner/Intermediate/Advanced), hardware access (RTX GPU/Jetson Orin/Cloud Only/None), robotics background (None/Student/Professional/Researcher)
- **FR-AU-006**: System MUST allow users to update their profile at any time via a "Profile Settings" page
- **FR-AU-007**: System MUST persist user profiles in Neon Serverless Postgres with proper indexing for fast retrieval
- **FR-AU-008**: System MUST provide a `UserProfileAgent` that interprets user profiles to generate personalization parameters for the chatbot
- **FR-AU-009**: System MUST provide a `PersonalizationAgent` that adapts chatbot responses based on user profile (skip/include beginner explanations, prioritize hardware/software examples)
- **FR-AU-010**: Chatbot MUST adjust response complexity and assumed knowledge based on logged-in user's software experience level
- **FR-AU-011**: Chatbot MUST prioritize example types based on logged-in user's hardware access (simulation-only for "None", edge deployment for "Jetson Orin")
- **FR-AU-012**: System MUST function fully for non-logged-in users (all base course content and chatbot features available, but no personalization)

#### Chapter-Level Personalization (FR-CP-xxx)

- **FR-CP-001**: System MUST display a "Personalize Chapter" button on every chapter page for logged-in users
- **FR-CP-002**: Clicking "Personalize Chapter" MUST open a modal with three customization dimensions: Depth (Overview/Balanced/Deep), Example Focus (Software/Balanced/Hardware), Assumptions (Beginner-Friendly/Balanced/Assumes Prior Knowledge)
- **FR-CP-003**: System MUST persist chapter-level personalization preferences per user per chapter in Neon Serverless Postgres
- **FR-CP-004**: Chatbot MUST apply chapter-specific preferences when answering questions about that chapter, overriding global profile settings
- **FR-CP-005**: Chatbot MUST apply global profile settings when answering questions about chapters without specific personalization
- **FR-CP-006**: System MUST display a visual indicator (e.g., gear icon with colored badge) on chapters that have custom personalization applied
- **FR-CP-007**: System MUST provide a "Reset to Default" option in the personalization modal that removes chapter-specific settings
- **FR-CP-008**: System MUST allow users to export their personalization settings (JSON format) for backup or sharing

#### Urdu Translation (FR-UT-xxx)

- **FR-UT-001**: System MUST display a "Translate to Urdu" button on every chapter page for logged-in users
- **FR-UT-002**: Clicking "Translate to Urdu" MUST trigger translation using a professional-grade API (DeepL or Google Cloud Translation with custom glossary)
- **FR-UT-003**: System MUST preserve technical terms in English during translation (e.g., "ROS 2 node", "Isaac Sim", "URDF") to prevent mistranslation
- **FR-UT-004**: System MUST use a robotics-specific glossary for Urdu translation that maps common terms to approved Urdu equivalents or transliterations
- **FR-UT-005**: System MUST cache translated chapters in Neon Serverless Postgres to avoid redundant API calls
- **FR-UT-006**: System MUST display a "View in English" button when viewing translated content, allowing instant switch back to original
- **FR-UT-007**: System MUST track translation timestamps and display a warning when translated content is older than the original (due to content updates)
- **FR-UT-008**: System MUST provide a "Re-translate" option when translated content is outdated
- **FR-UT-009**: System MUST keep code snippets in English (untranslated) and only translate surrounding explanatory text
- **FR-UT-010**: System MUST log translation requests and quality feedback for continuous improvement

#### Content & Curriculum (FR-CC-xxx)

- **FR-CC-001**: Course content MUST cover all 7 modules defined in the constitution: Physical AI & Embodied Intelligence, ROS 2, Gazebo & Unity, NVIDIA Isaac Platform, Vision-Language-Action, Conversational Robotics, Capstone: Autonomous Humanoid
- **FR-CC-002**: Each chapter MUST include: learning objectives, conceptual explanations, code examples, diagrams/visualizations, exercises, references to authoritative sources
- **FR-CC-003**: All code examples MUST be executable and tested on the reference hardware stack (RTX GPU for simulation, Jetson Orin for edge deployment)
- **FR-CC-004**: Code examples MUST provide CPU-only fallbacks or cloud alternatives when GPU access is unavailable
- **FR-CC-005**: All robotics claims MUST be verified by `RoboticsRealityCheckAgent` before publication
- **FR-CC-006**: Course content MUST NOT assume unrealistic hardware availability (per Constitutional Constraint Section 8)
- **FR-CC-007**: Course content MUST follow a simulation-first approach (test in Gazebo/Isaac Sim before physical deployment)
- **FR-CC-008**: All chapters MUST include troubleshooting sections for common errors with specific debugging commands
- **FR-CC-009**: Course content MUST be versioned and changes tracked in Git with clear commit messages

#### Observability & Operations (FR-OO-xxx)

- **FR-OO-001**: System MUST log all API requests (FastAPI backend) with timestamps, user IDs (if logged in), request type, and response status
- **FR-OO-002**: System MUST log all chatbot queries and responses with metadata (mode: global/selection-based, context length, response time, sources cited)
- **FR-OO-003**: System MUST track chatbot performance metrics: average response time, citation accuracy rate, user satisfaction (thumbs up/down)
- **FR-OO-004**: System MUST expose a `/health` endpoint that checks: database connectivity (Neon Postgres), vector DB connectivity (Qdrant), OpenAI API availability
- **FR-OO-005**: System MUST expose a `/metrics` endpoint (Prometheus format) with counters for: total queries, queries by mode, cache hit rate, agent invocations
- **FR-OO-006**: System MUST alert (email or Slack) when critical thresholds are breached: API error rate >5%, average response time >3s, database connection failures
- **FR-OO-007**: System MUST retain logs for 30 days in structured format (JSON) for debugging and analysis

### Key Entities

#### User
- **Represents**: A learner or course author interacting with the platform
- **Key Attributes**: user_id (UUID), email, password_hash, software_experience (enum), hardware_access (enum), robotics_background (enum), created_at, last_login
- **Relationships**: Has many ChatQueries, has many ChapterPreferences, has many TranslationRequests

#### ChatQuery
- **Represents**: A single question asked to the chatbot
- **Key Attributes**: query_id (UUID), user_id (nullable), query_text, query_mode (global/selection), selected_text (nullable), response_text, sources_cited (JSON array), response_time_ms, created_at
- **Relationships**: Belongs to User (optional)

#### ChapterPreference
- **Represents**: A user's customization settings for a specific chapter
- **Key Attributes**: preference_id (UUID), user_id, chapter_slug, depth_level (overview/balanced/deep), example_focus (software/balanced/hardware), assumptions (beginner/balanced/advanced), created_at, updated_at
- **Relationships**: Belongs to User, references Chapter

#### Chapter
- **Represents**: A single chapter of course content
- **Key Attributes**: chapter_id (UUID), slug (unique), title, module_name, content_markdown, code_examples (JSON array), last_updated, embedding_vector_ids (JSON array)
- **Relationships**: Has many ChapterPreferences, has many TranslationCaches

#### TranslationCache
- **Represents**: A cached Urdu translation of a chapter
- **Key Attributes**: translation_id (UUID), chapter_id, original_content_hash, translated_content_markdown, translation_timestamp, translation_api_used
- **Relationships**: Belongs to Chapter

#### AgentSkill
- **Represents**: A reusable capability that agents can invoke
- **Key Attributes**: skill_id (UUID), skill_name, description, input_schema (JSON), output_schema (JSON), implementation_reference, usage_count
- **Relationships**: None (standalone)

#### AgentInvocation
- **Represents**: A record of an agent being invoked (for auditing and monitoring)
- **Key Attributes**: invocation_id (UUID), agent_name, input_parameters (JSON), output_result (JSON), success (boolean), error_message (nullable), execution_time_ms, invoked_at
- **Relationships**: None (standalone audit log)

---

## Success Criteria

### Measurable Outcomes

#### Base System Success (SC-BS-xxx)

- **SC-BS-001**: Users can read any chapter on the course website with <2s page load time on standard broadband (50 Mbps)
- **SC-BS-002**: Chatbot responds to global queries within 3 seconds (p95 latency) under normal load (up to 100 concurrent users)
- **SC-BS-003**: Chatbot responses include explicit source citations 100% of the time (measured via automated citation validator)
- **SC-BS-004**: Chatbot correctly answers factual questions about course content with >90% accuracy (measured via human evaluation of 100 sample queries)
- **SC-BS-005**: Course website is accessible via GitHub Pages with 99.9% uptime (measured over 30 days)
- **SC-BS-006**: Embeddings are regenerated and reindexed within 10 minutes of content updates (measured from commit to index completion)

#### AI Intelligence Success (SC-AI-xxx)

- **SC-AI-001**: `ConceptExplainerAgent` generates explanations that are rated "clear and accurate" by human reviewers in >85% of cases (sample size: 50 concepts)
- **SC-AI-002**: `CodeExampleAgent` generates code that executes without errors in >90% of cases on first attempt (measured via automated testing)
- **SC-AI-003**: `RoboticsRealityCheckAgent` detects >95% of factual inaccuracies when tested against a curated set of 50 known-incorrect claims
- **SC-AI-004**: `PedagogyAgent` provides actionable feedback (rated "useful" by authors) in >80% of chapter reviews (sample size: 20 chapters)
- **SC-AI-005**: Agent skills reduce code duplication by >50% (measured by comparing agent implementations before/after skill extraction)
- **SC-AI-006**: Agents complete tasks 3x faster than manual authoring for equivalent quality (measured via time tracking on 10 sample tasks)

#### Authentication & Personalization Success (SC-AU-xxx)

- **SC-AU-001**: Users can complete signup and profile setup in <3 minutes (measured via user testing with 20 participants)
- **SC-AU-002**: Logged-in users report that chatbot responses "match their experience level" in >80% of interactions (measured via post-interaction survey)
- **SC-AU-003**: Personalization improves user satisfaction scores by >20% compared to non-personalized responses (A/B test with 100 users)
- **SC-AU-004**: Zero authentication-related security vulnerabilities detected in third-party security audit

#### Chapter Personalization Success (SC-CP-xxx)

- **SC-CP-001**: Users who apply chapter-level personalization complete exercises 15% faster than those using default settings (measured via time tracking on 50 users)
- **SC-CP-002**: >60% of users who discover the "Personalize Chapter" feature use it on at least one chapter within their first week (measured via analytics)

#### Translation Success (SC-UT-xxx)

- **SC-UT-001**: Urdu translations preserve technical meaning in >95% of cases (measured via bilingual expert review of 10 sample chapters)
- **SC-UT-002**: Urdu-speaking users rate translations as "helpful for understanding" in >75% of cases (sample size: 30 users)
- **SC-UT-003**: Translation cost remains <$50/month for the entire course (measured via API usage bills)

#### Content Quality Success (SC-CC-xxx)

- **SC-CC-001**: All code examples execute successfully on reference hardware (RTX 3060 GPU) without errors (100% pass rate required)
- **SC-CC-002**: Students can complete each chapter's exercises within the estimated time (±20% variance) in >80% of cases
- **SC-CC-003**: Course content receives >4.0/5.0 average rating from learners (sample size: 50+ reviews per module)
- **SC-CC-004**: Zero claims about robotics capabilities are flagged as inaccurate by external expert reviewers (measured via peer review of 3 domain experts)

#### Operational Success (SC-OO-xxx)

- **SC-OO-001**: System detects and alerts on critical failures (DB down, API unavailable) within 1 minute (measured via synthetic monitoring)
- **SC-OO-002**: Logs enable root cause analysis within 15 minutes for >95% of user-reported issues
- **SC-OO-003**: System handles 1000 concurrent chatbot queries without degradation (measured via load testing)

---

## Constraints & Non-Goals

### Technical Constraints

1. **Mandatory Stack**: Must use Docusaurus, FastAPI, Neon Postgres, Qdrant Cloud, OpenAI Agents, Better-Auth (per Constitutional Section 7)
2. **Free Tier Limits**: Qdrant Cloud free tier (1GB storage, ~1M vectors); must optimize embedding size and implement pagination
3. **GitHub Pages Limits**: Static site only; all dynamic functionality must be via external APIs (FastAPI backend)
4. **OpenAI API Costs**: Must implement caching and rate limiting to keep monthly costs <$200 for expected usage (1000 queries/day)
5. **Neon Postgres Free Tier**: 3GB storage, 1 compute hour/day; must design efficient queries and implement connection pooling
6. **Better-Auth Compatibility**: Must use Better-Auth's supported authentication flows (no custom auth implementation)

### Hardware Constraints (Constitutional Section 8)

1. **Reference Baseline**: RTX 3060 or higher for development; all examples must run on this tier
2. **Edge Deployment**: Jetson Orin (Nano/NX/AGX) for edge examples; provide clear hardware requirements per example
3. **Simulation First**: All examples must work in Gazebo/Isaac Sim before requiring physical hardware
4. **CPU Fallbacks**: Provide CPU-only alternatives for users without GPUs (with clear performance disclaimers)

### Scope Constraints

**In Scope**:
- Course content for all 7 constitutional modules
- Interactive chatbot with global and selection-based Q&A
- User authentication and profile-based personalization
- Chapter-level customization for logged-in users
- Urdu translation for accessibility
- AI agents for content authoring and validation

**Out of Scope (Non-Goals)**:
- Video lectures or live streaming (focus is on text-based course book)
- Physical robot hardware sales or distribution (course uses simulation + learners' own hardware)
- Multi-language support beyond Urdu (can be added later via constitutional amendment)
- Advanced analytics dashboard for instructors (basic metrics only)
- Integration with university LMS systems (standalone platform)
- Mobile native apps (responsive web design sufficient)
- Real-time collaboration features (e.g., shared notebooks)
- Gamification or achievements system (focus on learning outcomes)

### Constitutional Non-Negotiables

1. **Spec-Driven Development**: All features must originate from this spec; no undocumented implementation
2. **AI-Augmented Authoring**: Content must be created with Claude Code agents per defined workflows
3. **Retrieval-Augmented Learning**: Chatbot must ground all responses in course content or authoritative sources; no hallucinations
4. **Open & Reproducible**: All code, prompts, and configurations must be visible in the Git repository
5. **Quality Bar**: Industry-grade accuracy, reproducible commands, real tooling (ROS 2, Gazebo, Isaac)
6. **Agent Behavior Rules**: Agents must cite sources, degrade gracefully, respect user preferences, never override constitution

---

## Dependencies & Risks

### External Dependencies

1. **OpenAI API**: Critical dependency for chatbot intelligence
   - Risk: API outages or rate limiting
   - Mitigation: Implement local caching, graceful degradation, queue system for non-urgent queries

2. **Qdrant Cloud**: Critical dependency for vector search
   - Risk: Service unavailability or free tier limits exceeded
   - Mitigation: Monitor usage closely, implement pagination, fallback to keyword search

3. **Neon Serverless Postgres**: Critical dependency for user data
   - Risk: Connection limits or storage limits on free tier
   - Mitigation: Implement connection pooling, archive old data, upgrade plan if usage justifies

4. **GitHub Pages**: Critical dependency for hosting
   - Risk: GitHub outages (rare but possible)
   - Mitigation: Document backup deployment to Netlify/Vercel

5. **Translation APIs (DeepL/Google)**: Optional dependency for Urdu translation
   - Risk: API costs exceed budget or quality issues
   - Mitigation: Cache translations aggressively, allow manual corrections, set monthly spending cap

### Technical Risks

1. **Embedding Generation Cost & Time**
   - Risk: Regenerating embeddings for entire course (7 modules × ~10 chapters × ~5000 words) may take >1 hour and cost >$50/run
   - Mitigation: Implement incremental embedding updates (only changed chapters), use smaller embedding models, batch processing

2. **Chatbot Accuracy & Hallucination**
   - Risk: Chatbot provides incorrect information despite RAG grounding
   - Mitigation: Implement citation validation, human review of sample responses, user feedback loop ("Was this helpful?")

3. **Agent Coordination Complexity**
   - Risk: Multiple agents (ConceptExplainer, CodeExample, RealityCheck, Pedagogy) may produce conflicting outputs
   - Mitigation: Define clear agent hierarchy, conflict resolution rules, escalate to human review when conflicts detected

4. **Better-Auth Integration**
   - Risk: Authentication library may have limitations or security vulnerabilities
   - Mitigation: Follow Better-Auth best practices, keep library updated, conduct security audit before launch

5. **Performance at Scale**
   - Risk: Chatbot response time degrades with >100 concurrent users
   - Mitigation: Load testing before launch, implement request queuing, consider upgrading Neon/Qdrant plans if needed

### Content Risks

1. **Curriculum Completeness**
   - Risk: Authoring 7 modules of high-quality content is time-intensive
   - Mitigation: Use AI agents to accelerate authoring, prioritize P1 modules (Physical AI, ROS 2), iterate based on learner feedback

2. **Technical Accuracy**
   - Risk: Robotics field evolves rapidly; content may become outdated
   - Mitigation: Implement content versioning, schedule quarterly reviews, `RoboticsRealityCheckAgent` flags outdated APIs

3. **Code Example Brittleness**
   - Risk: ROS 2/Gazebo/Isaac Sim updates may break existing code examples
   - Mitigation: Pin dependency versions in examples, document exact environment setup, update examples when new stable releases occur

### Operational Risks

1. **Cost Overruns**
   - Risk: OpenAI API usage exceeds budget due to unexpected query volume
   - Mitigation: Implement rate limiting per user (e.g., 50 queries/day for free tier), monitor costs daily, set hard spending cap

2. **Data Privacy & Compliance**
   - Risk: User data (emails, profiles, chat logs) must be handled securely
   - Mitigation: Follow GDPR/privacy best practices, anonymize analytics data, provide user data export/deletion, security audit

3. **Single Point of Failure (SPOF)**
   - Risk: If Neon Postgres goes down, entire system (auth + personalization + analytics) fails
   - Mitigation: Implement graceful degradation (allow non-logged-in usage), set up database backups, document disaster recovery

---

## Clarifications

### Session 2025-12-17

- Q: Course Content Authoring Workflow - Should course authors interact with agents via a web UI, CLI, or directly in Markdown with agent annotations? → A: CLI with Markdown annotations (e.g., `<!-- @ConceptExplainer: explain Sim-to-Real -->`) - Best balance of simplicity for MVP while maintaining content-as-code principle
- Q: Chatbot Rate Limiting Strategy - Should there be hard limits, soft limits with warnings, tiered system, or no limits for chatbot queries? → A: Soft limits with warnings (unlimited queries, show warning at 50/100, only block if abuse detected >200/day) - Balances cost control with user experience while maintaining open access to learning
- Q: Agent Code Example Testing Strategy - Should CodeExampleAgent use local Python venv, Docker containers, full VMs, or manual testing? → A: Local Python venv with mocked dependencies - Fast execution for MVP, sufficient for syntax and basic validation, can upgrade to Docker containers in later iterations if integration testing becomes critical

---

## Open Questions & Clarifications Needed

1. **Course Content Authoring Workflow**: ✅ RESOLVED - CLI with Markdown annotations
   - Authors embed agent invocation directives in Markdown source files using HTML comments
   - Example: `<!-- @ConceptExplainer concept="Sim-to-Real Transfer" audience="intermediate" -->`
   - CLI tool scans Markdown files, executes agent directives, inserts generated content inline
   - Maintains content-as-code principle (Open & Reproducible constitutional pillar)

2. **User Tier System / Rate Limiting**: ✅ RESOLVED - Soft limits with warnings
   - All users have unlimited chatbot queries by default (no hard limits)
   - System displays friendly warnings at usage thresholds: "You've asked 50 questions today - great curiosity! Consider bookmarking helpful answers."
   - Hard block only triggered for abuse patterns (>200 queries/day from single user/IP)
   - System logs all queries for cost monitoring; add hard limits only if monthly OpenAI budget ($200) at risk
   - Maintains constitutional "Open & Reproducible" principle - learning should not be artificially limited

3. **Agent Code Example Testing**: ✅ RESOLVED - Local Python venv with mocked dependencies
   - CodeExampleAgent creates isolated Python venv per test run
   - Uses mocked/stubbed dependencies for ROS 2, Gazebo, Isaac Sim APIs (no actual robot stack required)
   - Validates: syntax correctness, import resolution, basic execution (no runtime errors)
   - Fast execution (~5-10s per code example) suitable for rapid iteration
   - Future upgrade path: Docker containers for full integration testing when needed

4. **Translation Quality Assurance**: Should Urdu translations be manually reviewed by bilingual experts before publication, or trust automated translation with user feedback?
   - **Recommendation**: Automated translation + user feedback ("Report translation issue"), manual review for high-traffic chapters only

5. **Agent Skill Discovery**: How should agents discover and invoke available skills? Centralized registry vs. hardcoded imports?
   - **Recommendation**: Centralized registry (JSON file) with skill metadata, allows dynamic skill addition without code changes

5. **Chapter Personalization Persistence**: Should personalization settings sync across devices for logged-in users?
   - **Recommendation**: Yes, store in database (already planned), no additional work needed

6. **Versioning Strategy for Curriculum**: Should old versions of chapters be preserved for reference (e.g., "ROS 2 Foxy" vs. "ROS 2 Humble")?
   - **Recommendation**: Maintain only latest stable version in main curriculum, archive old versions in separate "Legacy Guides" section if needed

7. **Chatbot Conversation History**: Should logged-in users see their past queries and responses?
   - **Recommendation**: Yes, add "My Conversations" page showing last 30 days of queries (enhances learning continuity)

8. **Agent Testing & Validation**: Should each agent have a dedicated test suite with known-good inputs/outputs?
   - **Recommendation**: Yes, create test suite with 10-20 examples per agent, run on every commit (CI/CD)

---

## Acceptance Checklist

### Base System (100 points)
- [ ] Docusaurus site builds without errors and displays all 7 module navigation
- [ ] GitHub Pages deployment succeeds via GitHub Actions on push to main
- [ ] Chatbot widget appears on all chapter pages
- [ ] Chatbot responds to global queries with cited sources within 3s (p95)
- [ ] Chatbot responds to selection-based queries constrained to highlighted text
- [ ] Chatbot degrades gracefully with "insufficient context" message when appropriate
- [ ] FastAPI backend `/health` endpoint returns 200 OK
- [ ] Qdrant Cloud contains embeddings for all course content
- [ ] Neon Postgres stores chat logs and system metadata
- [ ] Embeddings auto-regenerate within 10 minutes of content update

### AI Intelligence (+50 points)
- [ ] `ConceptExplainerAgent` generates accurate explanations with citations
- [ ] `CodeExampleAgent` generates executable, tested code examples
- [ ] `RoboticsRealityCheckAgent` detects and flags inaccurate claims
- [ ] `PedagogyAgent` provides actionable feedback on chapter drafts
- [ ] All 4 agents expose documented contracts (input/output schemas)
- [ ] At least 3 reusable agent skills are defined and documented
- [ ] Agent invocations are logged for auditing and monitoring

### Authentication & Personalization (+50 points)
- [ ] Users can sign up with email/password and receive verification email
- [ ] Users can sign in and sign out successfully
- [ ] Users can reset password via secure email flow
- [ ] User profile collects software experience, hardware access, robotics background
- [ ] User profile can be updated at any time
- [ ] Chatbot responses adapt based on logged-in user's profile
- [ ] Non-logged-in users can use all base features without restrictions

### Chapter Personalization (+50 points)
- [ ] "Personalize Chapter" button appears on all chapters for logged-in users
- [ ] Personalization modal allows adjustment of Depth, Example Focus, Assumptions
- [ ] Chapter-specific settings override global profile for that chapter only
- [ ] Personalization settings persist across sessions
- [ ] "Reset to Default" removes chapter-specific customization
- [ ] Visual indicator shows which chapters have custom personalization

### Urdu Translation (+50 points)
- [ ] "Translate to Urdu" button appears on all chapters for logged-in users
- [ ] Urdu translation completes within 30 seconds for average chapter (5000 words)
- [ ] Technical terms remain in English (not mistranslated)
- [ ] Code snippets remain untranslated
- [ ] Translated chapters are cached to avoid redundant API calls
- [ ] "View in English" switches back to original instantly
- [ ] Outdated translations display warning with re-translate option

### Content Quality
- [ ] All 7 constitutional modules have at least 1 chapter published
- [ ] All code examples execute successfully on RTX 3060 GPU
- [ ] All code examples include CPU fallback instructions
- [ ] All chapters include troubleshooting sections
- [ ] All robotics claims pass `RoboticsRealityCheckAgent` validation
- [ ] Zero factual inaccuracies detected in external expert review

### Observability & Operations
- [ ] All API requests are logged with timestamps and user IDs
- [ ] Chatbot queries and responses are logged with metadata
- [ ] `/health` endpoint checks DB and API connectivity
- [ ] `/metrics` endpoint exposes Prometheus-compatible metrics
- [ ] Alerts trigger when error rate >5% or response time >3s
- [ ] Logs are retained for 30 days in structured JSON format

### Constitutional Compliance
- [ ] This specification is stored in `specs/course-platform/spec.md`
- [ ] All features trace back to constitutional requirements
- [ ] No features violate constitutional principles (Spec-Driven, AI-Augmented, RAG, Open/Reproducible)
- [ ] Agent Behavior Rules are implemented and enforced
- [ ] Quality Bar standards are met (industry-grade accuracy, reproducible commands, real tooling)
- [ ] Hardware Reality Constraints are respected (RTX baseline, Jetson edge, simulation-first)

---

## Next Steps

1. **Spec Approval**: Review this specification with stakeholders and obtain approval before proceeding
2. **Planning Phase**: Run `/sp.plan` to generate architectural design and implementation plan
3. **Task Generation**: Run `/sp.tasks` to break down implementation into dependency-ordered tasks
4. **Implementation**: Execute tasks using `/sp.implement` with spec/plan/tasks as authoritative references
5. **Validation**: Verify all acceptance criteria are met before marking features as complete
6. **ADR Creation**: Document significant architectural decisions using `/sp.adr` as they arise during planning/implementation

---

## Appendix: Agent Contracts

### ConceptExplainerAgent Contract

**Purpose**: Generate clear, accurate explanations of robotics concepts for educational content.

**Input Schema**:
```json
{
  "concept_name": "string (required) - Name of the concept to explain",
  "target_audience": "enum (required) - beginner|intermediate|advanced",
  "max_word_count": "integer (optional) - Maximum words in explanation (default: 500)",
  "include_example": "boolean (optional) - Include practical example (default: true)",
  "citation_style": "enum (optional) - academic|url|inline (default: inline)"
}
```

**Output Schema**:
```json
{
  "explanation": "string - The generated explanation in Markdown format",
  "citations": ["array of strings - Authoritative sources cited"],
  "example": "string|null - Practical example if requested",
  "confidence": "float - Agent's confidence in accuracy (0.0-1.0)",
  "warnings": ["array of strings - Any caveats or limitations"]
}
```

**Error Codes**:
- `CONCEPT_NOT_FOUND`: Concept not in agent's knowledge base
- `INSUFFICIENT_CONTEXT`: Not enough information to explain accurately
- `CITATION_UNAVAILABLE`: Cannot find authoritative sources

**Usage Example**:
```python
result = ConceptExplainerAgent.invoke({
  "concept_name": "Sim-to-Real Transfer",
  "target_audience": "intermediate",
  "max_word_count": 300,
  "include_example": true
})
```

---

### CodeExampleAgent Contract

**Purpose**: Generate executable, tested code examples for robotics technologies.

**Input Schema**:
```json
{
  "technology": "string (required) - e.g., 'ROS 2', 'Gazebo', 'Isaac Sim'",
  "task_description": "string (required) - What the code should do",
  "language": "enum (required) - python|cpp",
  "complexity": "enum (optional) - minimal|standard|comprehensive (default: standard)",
  "hardware_target": "enum (optional) - simulation|rtx|jetson (default: simulation)",
  "include_comments": "boolean (optional) - Add inline explanations (default: true)"
}
```

**Output Schema**:
```json
{
  "code": "string - The generated code",
  "filename": "string - Suggested filename",
  "dependencies": ["array of strings - Required packages/libraries"],
  "execution_command": "string - How to run the code",
  "expected_output": "string - What the code should produce",
  "test_status": "enum - passed|failed|untested",
  "test_output": "string|null - Output from automated test run"
}
```

**Error Codes**:
- `UNSUPPORTED_TECHNOLOGY`: Technology not supported by agent
- `TEST_FAILED`: Generated code failed validation
- `DEPENDENCY_UNAVAILABLE`: Required dependency not accessible

**Usage Example**:
```python
result = CodeExampleAgent.invoke({
  "technology": "ROS 2",
  "task_description": "Create a publisher node that sends velocity commands",
  "language": "python",
  "complexity": "minimal",
  "hardware_target": "simulation"
})
```

---

### RoboticsRealityCheckAgent Contract

**Purpose**: Verify technical claims about robotics capabilities against authoritative sources.

**Input Schema**:
```json
{
  "claim": "string (required) - The claim to verify",
  "context": "string (optional) - Additional context for verification",
  "severity": "enum (optional) - low|medium|high (default: medium) - How critical is accuracy"
}
```

**Output Schema**:
```json
{
  "verdict": "enum - accurate|inaccurate|partially_accurate|unverifiable",
  "confidence": "float - Agent's confidence (0.0-1.0)",
  "evidence": ["array of strings - Supporting or refuting evidence"],
  "corrections": ["array of strings - Suggested corrections if inaccurate"],
  "sources": ["array of strings - URLs to authoritative documentation"],
  "severity_assessment": "enum - safe|warning|critical"
}
```

**Error Codes**:
- `CLAIM_TOO_VAGUE`: Claim is not specific enough to verify
- `NO_AUTHORITATIVE_SOURCE`: Cannot find reliable documentation
- `CONTEXT_REQUIRED`: Need more context to verify accurately

**Usage Example**:
```python
result = RoboticsRealityCheckAgent.invoke({
  "claim": "ROS 2 Humble supports real-time control with microsecond precision",
  "severity": "high"
})
```

---

### PedagogyAgent Contract

**Purpose**: Review educational content for pedagogical quality and suggest improvements.

**Input Schema**:
```json
{
  "content": "string (required) - The content to review (Markdown)",
  "content_type": "enum (required) - chapter|section|exercise",
  "target_audience": "enum (required) - beginner|intermediate|advanced",
  "focus_areas": ["array of strings (optional) - e.g., ['clarity', 'progression', 'examples']"]
}
```

**Output Schema**:
```json
{
  "overall_score": "integer - 0-100",
  "strengths": ["array of strings - What works well"],
  "improvements": [
    {
      "issue": "string - What needs improvement",
      "suggestion": "string - How to improve it",
      "priority": "enum - low|medium|high"
    }
  ],
  "learning_progression": "enum - logical|jumps_ahead|too_slow",
  "example_quality": "enum - excellent|good|needs_work|missing"
}
```

**Error Codes**:
- `CONTENT_TOO_SHORT`: Not enough content to evaluate meaningfully
- `CONTENT_UNPARSEABLE`: Content format not recognized
- `FOCUS_AREA_INVALID`: Requested focus area not supported

**Usage Example**:
```python
result = PedagogyAgent.invoke({
  "content": "# ROS 2 Nodes\n\nNodes are the building blocks...",
  "content_type": "section",
  "target_audience": "beginner",
  "focus_areas": ["clarity", "examples"]
})
```

---

## Appendix: Database Schemas

### Users Table
```sql
CREATE TABLE users (
  user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  email_verified BOOLEAN DEFAULT FALSE,
  software_experience VARCHAR(20) CHECK (software_experience IN ('beginner', 'intermediate', 'advanced')),
  hardware_access VARCHAR(20) CHECK (hardware_access IN ('rtx_gpu', 'jetson_orin', 'cloud_only', 'none')),
  robotics_background VARCHAR(20) CHECK (robotics_background IN ('none', 'student', 'professional', 'researcher')),
  created_at TIMESTAMP DEFAULT NOW(),
  last_login TIMESTAMP,
  INDEX idx_email (email)
);
```

### ChatQueries Table
```sql
CREATE TABLE chat_queries (
  query_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(user_id) ON DELETE SET NULL,
  query_text TEXT NOT NULL,
  query_mode VARCHAR(20) CHECK (query_mode IN ('global', 'selection')),
  selected_text TEXT,
  response_text TEXT NOT NULL,
  sources_cited JSONB,
  response_time_ms INTEGER,
  user_feedback VARCHAR(20) CHECK (user_feedback IN ('thumbs_up', 'thumbs_down', NULL)),
  created_at TIMESTAMP DEFAULT NOW(),
  INDEX idx_user_id (user_id),
  INDEX idx_created_at (created_at)
);
```

### ChapterPreferences Table
```sql
CREATE TABLE chapter_preferences (
  preference_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(user_id) ON DELETE CASCADE,
  chapter_slug VARCHAR(255) NOT NULL,
  depth_level VARCHAR(20) CHECK (depth_level IN ('overview', 'balanced', 'deep')),
  example_focus VARCHAR(20) CHECK (example_focus IN ('software', 'balanced', 'hardware')),
  assumptions VARCHAR(20) CHECK (assumptions IN ('beginner', 'balanced', 'advanced')),
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  UNIQUE (user_id, chapter_slug),
  INDEX idx_user_chapter (user_id, chapter_slug)
);
```

### Chapters Table
```sql
CREATE TABLE chapters (
  chapter_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  slug VARCHAR(255) UNIQUE NOT NULL,
  title VARCHAR(255) NOT NULL,
  module_name VARCHAR(100) NOT NULL,
  content_markdown TEXT NOT NULL,
  content_hash VARCHAR(64) NOT NULL, -- SHA-256 of content for change detection
  code_examples JSONB,
  last_updated TIMESTAMP DEFAULT NOW(),
  embedding_vector_ids JSONB, -- Array of Qdrant vector IDs
  INDEX idx_slug (slug),
  INDEX idx_module (module_name)
);
```

### TranslationCaches Table
```sql
CREATE TABLE translation_caches (
  translation_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  chapter_id UUID REFERENCES chapters(chapter_id) ON DELETE CASCADE,
  original_content_hash VARCHAR(64) NOT NULL,
  translated_content_markdown TEXT NOT NULL,
  translation_timestamp TIMESTAMP DEFAULT NOW(),
  translation_api_used VARCHAR(50),
  INDEX idx_chapter_hash (chapter_id, original_content_hash)
);
```

### AgentInvocations Table (Audit Log)
```sql
CREATE TABLE agent_invocations (
  invocation_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  agent_name VARCHAR(100) NOT NULL,
  input_parameters JSONB NOT NULL,
  output_result JSONB,
  success BOOLEAN NOT NULL,
  error_message TEXT,
  execution_time_ms INTEGER,
  invoked_at TIMESTAMP DEFAULT NOW(),
  INDEX idx_agent_name (agent_name),
  INDEX idx_invoked_at (invoked_at)
);
```

---

**End of Specification**

This specification is now ready for the planning phase (`/sp.plan`) to generate detailed architectural decisions and implementation strategies.
