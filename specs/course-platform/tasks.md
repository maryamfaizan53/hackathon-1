# Tasks: Physical AI & Humanoid Robotics Course Platform

**Input**: Design documents from `/specs/course-platform/`
**Prerequisites**: plan.md (✅), spec.md (✅), constitution.md (✅), agent-mapping.md (✅)

**Constitutional Version**: 1.0.0
**Total Scope**: 300 points (100 base + 200 bonus)
**Estimated Timeline**: 20-26 weeks

**Tests**: Tests are NOT explicitly requested in specifications, therefore test tasks are EXCLUDED from this breakdown per template rules.

**Organization**: Tasks are grouped by user story (from spec.md priorities) to enable independent implementation and testing of each story.

## Format: `- [ ] [ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4, US5)
- All tasks include exact file paths

## Path Conventions

- **Frontend**: `frontend/` (Docusaurus site)
- **Backend**: `backend/` (FastAPI application)
- **Agents**: `agents/` (AI agent implementations)
- **Docs**: `docs/` (Documentation and governance)
- **Specs**: `specs/` (Feature specifications)
- **Config**: Repository root (CI/CD, environment files)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and foundational directory structure

**Duration**: 1 week
**Dependencies**: Phase 0 (governance) complete
**Agent**: docusaurus-frontend-architect, ui-ux-expert

- [X] T001 Create frontend directory structure in `frontend/` per plan.md section "Phase 1"
- [X] T002 Create backend directory structure in `backend/` per plan.md section "Phase 1"
- [X] T003 Create agents directory structure in `agents/` with subdirectories `agents/claude/` and `agents/openai/`
- [X] T004 [P] Initialize Docusaurus project in `frontend/` with `npx create-docusaurus@latest . classic --typescript`
- [X] T005 [P] Initialize Python virtual environment and FastAPI dependencies in `backend/requirements.txt`
- [X] T006 [P] Create `.gitignore` in repository root for Python (venv, __pycache__), Node.js (node_modules), and secrets (.env)
- [X] T007 [P] Create `.env.example` in `backend/` with required environment variables (DATABASE_URL, OPENAI_API_KEY, QDRANT_URL, QDRANT_API_KEY, ALLOWED_ORIGINS)
- [X] T008 [P] Create README.md in repository root with project overview, setup instructions, and constitutional reference

**Checkpoint**: Directory structure ready, dependencies defined, environment templates created

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

**Duration**: 2 weeks
**Dependencies**: Phase 1 complete
**Agent**: docusaurus-frontend-architect, ui-ux-expert

### Docusaurus Foundation

- [ ] T009 Configure Docusaurus in `frontend/docusaurus.config.js` with title, tagline, URL, baseUrl, organization per plan.md
- [ ] T010 [P] Configure Prism syntax highlighting in `frontend/docusaurus.config.js` for Python, C++, YAML, XML
- [ ] T011 [P] Create custom CSS theme in `frontend/src/css/custom.css` with robotics-themed colors (per ui-ux-expert)
- [ ] T012 [P] Create sidebar configuration in `frontend/sidebars.js` with 7 module structure per constitution.md
- [ ] T013 Create content skeleton with module directories in `frontend/docs/` (module-1-physical-ai/, module-2-ros2/, module-3-gazebo-unity/, module-4-isaac/, module-5-vla/, module-6-conversational/, module-7-capstone/)

### FastAPI Backend Foundation

- [ ] T014 Create FastAPI main application in `backend/app/main.py` with CORS middleware and health endpoint per plan.md
- [ ] T015 [P] Create settings configuration in `backend/app/core/config.py` using pydantic-settings per plan.md
- [ ] T016 [P] Create database models base in `backend/app/models/__init__.py` with SQLAlchemy declarative base
- [ ] T017 [P] Create database connection utilities in `backend/app/core/database.py` with async engine and session management
- [ ] T018 Create API router structure in `backend/app/api/` with `__init__.py` (routers to be added per user story)

### CI/CD Pipeline

- [ ] T019 Create GitHub Actions workflow for Docusaurus deployment in `.github/workflows/deploy.yml` targeting GitHub Pages
- [ ] T020 [P] Create GitHub Actions workflow for code quality in `.github/workflows/code-quality.yml` (linting, type checking for Python and TypeScript)
- [ ] T021 [P] Configure GitHub Pages deployment settings for repository (Settings → Pages → Source: gh-pages branch)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 5 - AI-Assisted Content Authoring (Priority: P1) 🎯 MVP Component

**Goal**: Enable course authors to use Claude Code subagents to generate technically accurate, pedagogically sound course content

**Why First**: Constitutional Pillar II (AI-Augmented Authoring) - Critical for scaling curriculum creation. All other user stories depend on having quality content to read, translate, and personalize.

**Independent Test**: Invoke `ConceptExplainerAgent` with "Explain Sim-to-Real transfer in 3 paragraphs" and verify output is technically accurate with citations

**Duration**: 2 weeks
**Dependencies**: Phase 2 complete
**Agent**: robotics-textbook-writer, ros2-humble-isaac-expert, content-personalization-expert

### Agent Contract Definitions

- [ ] T022 [P] [US5] Create ConceptExplainerAgent contract definition in `agents/claude/concept_explainer_agent.md` with input schema (concept_name, target_audience, max_words) and output schema (explanation, citations, examples)
- [ ] T023 [P] [US5] Create CodeExampleAgent contract definition in `agents/claude/code_example_agent.md` with input schema (technology, language, constraints) and output schema (code, tests, explanation)
- [ ] T024 [P] [US5] Create RoboticsRealityCheckAgent contract definition in `agents/claude/reality_check_agent.md` with input schema (claim, context) and output schema (verification_result, sources, flags)
- [ ] T025 [P] [US5] Create PedagogyAgent contract definition in `agents/claude/pedagogy_agent.md` with input schema (draft_content, target_audience) and output schema (feedback, suggestions, quality_score)

### Reusable Agent Skills

- [ ] T026 [P] [US5] Create ROS2CommandValidation skill definition in `agents/skills/ros2_command_validation.md` with input schema (command, ros_distro) and output schema (syntax_valid, dependencies, expected_output)
- [ ] T027 [P] [US5] Create IsaacSimAPILookup skill definition in `agents/skills/isaac_sim_api_lookup.md` with input schema (api_function, version) and output schema (documentation_url, parameters, examples)

### Agent Orchestration Framework

- [ ] T028 [US5] Create agent orchestration utilities in `agents/utils/orchestration.py` with functions for agent invocation, skill calling, and result aggregation
- [ ] T029 [US5] Create agent workflow definition for chapter creation in `agents/workflows/chapter_creation.yaml` mapping robotics-textbook-writer → ros2-humble-isaac-expert → docusaurus-quiz-generator per agent-mapping.md
- [ ] T030 [US5] Document agent usage examples in `docs/agent-usage.md` with invocation patterns per agent-mapping.md

**Checkpoint**: AI agents are defined, reusable, and ready to generate content for User Story 1

---

## Phase 4: User Story 1 - Course Content Discovery and Learning (Priority: P1) 🎯 MVP

**Goal**: Enable students to read structured course content and ask questions via RAG chatbot to deepen understanding

**Why this priority**: Core value proposition - without readable content and Q&A capability, platform has no purpose. This is the minimum viable product.

**Independent Test**: Publish a single chapter (e.g., "Introduction to Physical AI") to GitHub Pages and verify embedded chatbot can answer questions about that chapter with citations

**Duration**: 10-12 weeks (8-10 weeks content + 2 weeks RAG)
**Dependencies**: Phase 2, Phase 3 (US5) complete
**Agent**: robotics-textbook-writer, ros2-humble-isaac-expert, docusaurus-quiz-generator, docusaurus-frontend-architect

### Content Authoring (56 Chapters)

**Module 1: Physical AI & Embodied Intelligence** (8 chapters)

- [ ] T031 [P] [US1] Generate Chapter 1.1 "Introduction to Physical AI" using robotics-textbook-writer in `frontend/docs/module-1-physical-ai/01-introduction.md`
- [ ] T032 [P] [US1] Generate Chapter 1.2 "Embodiment and Agency" using robotics-textbook-writer in `frontend/docs/module-1-physical-ai/02-embodiment.md`
- [ ] T033 [P] [US1] Generate Chapter 1.3 "Sensor Modalities" using robotics-textbook-writer in `frontend/docs/module-1-physical-ai/03-sensors.md`
- [ ] T034 [P] [US1] Generate Chapter 1.4 "Actuation Systems" using robotics-textbook-writer in `frontend/docs/module-1-physical-ai/04-actuation.md`
- [ ] T035 [P] [US1] Generate Chapter 1.5 "Control Paradigms" using robotics-textbook-writer in `frontend/docs/module-1-physical-ai/05-control.md`
- [ ] T036 [P] [US1] Generate Chapter 1.6 "Sim-to-Real Transfer" using robotics-textbook-writer in `frontend/docs/module-1-physical-ai/06-sim-to-real.md`
- [ ] T037 [P] [US1] Generate Chapter 1.7 "Safety and Ethics" using robotics-textbook-writer in `frontend/docs/module-1-physical-ai/07-safety-ethics.md`
- [ ] T038 [P] [US1] Generate Chapter 1.8 "Module 1 Capstone" using robotics-textbook-writer in `frontend/docs/module-1-physical-ai/08-capstone.md`

**Module 2: ROS 2** (8 chapters)

- [ ] T039 [P] [US1] Generate Chapter 2.1 "ROS 2 Architecture" using robotics-textbook-writer in `frontend/docs/module-2-ros2/01-architecture.md`
- [ ] T040 [P] [US1] Generate Chapter 2.2 "Nodes and Topics" using robotics-textbook-writer in `frontend/docs/module-2-ros2/02-nodes-topics.md`
- [ ] T041 [P] [US1] Generate Chapter 2.3 "Services and Actions" using robotics-textbook-writer in `frontend/docs/module-2-ros2/03-services-actions.md`
- [ ] T042 [P] [US1] Generate Chapter 2.4 "Parameters and Launch Files" using robotics-textbook-writer in `frontend/docs/module-2-ros2/04-parameters-launch.md`
- [ ] T043 [P] [US1] Generate Chapter 2.5 "TF2 and URDF" using robotics-textbook-writer in `frontend/docs/module-2-ros2/05-tf2-urdf.md`
- [ ] T044 [P] [US1] Generate Chapter 2.6 "Navigation Stack (Nav2)" using robotics-textbook-writer in `frontend/docs/module-2-ros2/06-navigation.md`
- [ ] T045 [P] [US1] Generate Chapter 2.7 "Perception and Computer Vision" using robotics-textbook-writer in `frontend/docs/module-2-ros2/07-perception.md`
- [ ] T046 [P] [US1] Generate Chapter 2.8 "Module 2 Capstone" using robotics-textbook-writer in `frontend/docs/module-2-ros2/08-capstone.md`

**Module 3: Gazebo & Unity** (8 chapters)

- [ ] T047 [P] [US1] Generate Chapter 3.1 "Gazebo Fundamentals" using robotics-textbook-writer in `frontend/docs/module-3-gazebo-unity/01-gazebo-fundamentals.md`
- [ ] T048 [P] [US1] Generate Chapter 3.2 "World Building" using robotics-textbook-writer in `frontend/docs/module-3-gazebo-unity/02-world-building.md`
- [ ] T049 [P] [US1] Generate Chapter 3.3 "Sensor Simulation" using robotics-textbook-writer in `frontend/docs/module-3-gazebo-unity/03-sensor-simulation.md`
- [ ] T050 [P] [US1] Generate Chapter 3.4 "Unity Basics for Robotics" using robotics-textbook-writer in `frontend/docs/module-3-gazebo-unity/04-unity-basics.md`
- [ ] T051 [P] [US1] Generate Chapter 3.5 "Unity ML-Agents Integration" using robotics-textbook-writer in `frontend/docs/module-3-gazebo-unity/05-unity-ml-agents.md`
- [ ] T052 [P] [US1] Generate Chapter 3.6 "ROS-Unity Bridge" using robotics-textbook-writer in `frontend/docs/module-3-gazebo-unity/06-ros-unity-bridge.md`
- [ ] T053 [P] [US1] Generate Chapter 3.7 "Sim-to-Real Validation" using robotics-textbook-writer in `frontend/docs/module-3-gazebo-unity/07-sim-to-real-validation.md`
- [ ] T054 [P] [US1] Generate Chapter 3.8 "Module 3 Capstone" using robotics-textbook-writer in `frontend/docs/module-3-gazebo-unity/08-capstone.md`

**Module 4: NVIDIA Isaac Platform** (8 chapters)

- [ ] T055 [P] [US1] Generate Chapter 4.1 "Isaac Sim Overview" using robotics-textbook-writer in `frontend/docs/module-4-isaac/01-isaac-sim-overview.md`
- [ ] T056 [P] [US1] Generate Chapter 4.2 "Isaac Gym for RL" using robotics-textbook-writer in `frontend/docs/module-4-isaac/02-isaac-gym.md`
- [ ] T057 [P] [US1] Generate Chapter 4.3 "Isaac SDK Deployment" using robotics-textbook-writer in `frontend/docs/module-4-isaac/03-isaac-sdk.md`
- [ ] T058 [P] [US1] Generate Chapter 4.4 "Synthetic Data Generation" using robotics-textbook-writer in `frontend/docs/module-4-isaac/04-synthetic-data.md`
- [ ] T059 [P] [US1] Generate Chapter 4.5 "Omniverse Integration" using robotics-textbook-writer in `frontend/docs/module-4-isaac/05-omniverse.md`
- [ ] T060 [P] [US1] Generate Chapter 4.6 "Jetson Deployment" using robotics-textbook-writer in `frontend/docs/module-4-isaac/06-jetson-deployment.md`
- [ ] T061 [P] [US1] Generate Chapter 4.7 "Performance Optimization" using robotics-textbook-writer in `frontend/docs/module-4-isaac/07-performance.md`
- [ ] T062 [P] [US1] Generate Chapter 4.8 "Module 4 Capstone" using robotics-textbook-writer in `frontend/docs/module-4-isaac/08-capstone.md`

**Module 5: Vision-Language-Action (VLA)** (8 chapters)

- [ ] T063 [P] [US1] Generate Chapter 5.1 "VLA Model Architecture" using robotics-textbook-writer in `frontend/docs/module-5-vla/01-vla-architecture.md`
- [ ] T064 [P] [US1] Generate Chapter 5.2 "Foundation Models for Robotics" using robotics-textbook-writer in `frontend/docs/module-5-vla/02-foundation-models.md`
- [ ] T065 [P] [US1] Generate Chapter 5.3 "Vision Encoders" using robotics-textbook-writer in `frontend/docs/module-5-vla/03-vision-encoders.md`
- [ ] T066 [P] [US1] Generate Chapter 5.4 "Language Grounding" using robotics-textbook-writer in `frontend/docs/module-5-vla/04-language-grounding.md`
- [ ] T067 [P] [US1] Generate Chapter 5.5 "Action Prediction" using robotics-textbook-writer in `frontend/docs/module-5-vla/05-action-prediction.md`
- [ ] T068 [P] [US1] Generate Chapter 5.6 "Fine-Tuning VLA Models" using robotics-textbook-writer in `frontend/docs/module-5-vla/06-fine-tuning.md`
- [ ] T069 [P] [US1] Generate Chapter 5.7 "Real-World VLA Deployment" using robotics-textbook-writer in `frontend/docs/module-5-vla/07-deployment.md`
- [ ] T070 [P] [US1] Generate Chapter 5.8 "Module 5 Capstone" using robotics-textbook-writer in `frontend/docs/module-5-vla/08-capstone.md`

**Module 6: Conversational Robotics** (8 chapters)

- [ ] T071 [P] [US1] Generate Chapter 6.1 "Natural Language Understanding for Robots" using robotics-textbook-writer in `frontend/docs/module-6-conversational/01-nlu.md`
- [ ] T072 [P] [US1] Generate Chapter 6.2 "Dialogue Management" using robotics-textbook-writer in `frontend/docs/module-6-conversational/02-dialogue.md`
- [ ] T073 [P] [US1] Generate Chapter 6.3 "Speech Recognition" using robotics-textbook-writer in `frontend/docs/module-6-conversational/03-speech-recognition.md`
- [ ] T074 [P] [US1] Generate Chapter 6.4 "Text-to-Speech" using robotics-textbook-writer in `frontend/docs/module-6-conversational/04-tts.md`
- [ ] T075 [P] [US1] Generate Chapter 6.5 "Multimodal Interaction" using robotics-textbook-writer in `frontend/docs/module-6-conversational/05-multimodal.md`
- [ ] T076 [P] [US1] Generate Chapter 6.6 "Context Awareness" using robotics-textbook-writer in `frontend/docs/module-6-conversational/06-context.md`
- [ ] T077 [P] [US1] Generate Chapter 6.7 "Social Robotics" using robotics-textbook-writer in `frontend/docs/module-6-conversational/07-social-robotics.md`
- [ ] T078 [P] [US1] Generate Chapter 6.8 "Module 6 Capstone" using robotics-textbook-writer in `frontend/docs/module-6-conversational/08-capstone.md`

**Module 7: Capstone - Autonomous Humanoid** (8 chapters)

- [ ] T079 [P] [US1] Generate Chapter 7.1 "Project Overview and Requirements" using robotics-textbook-writer in `frontend/docs/module-7-capstone/01-overview.md`
- [ ] T080 [P] [US1] Generate Chapter 7.2 "System Architecture Design" using robotics-textbook-writer in `frontend/docs/module-7-capstone/02-architecture.md`
- [ ] T081 [P] [US1] Generate Chapter 7.3 "Locomotion and Balance" using robotics-textbook-writer in `frontend/docs/module-7-capstone/03-locomotion.md`
- [ ] T082 [P] [US1] Generate Chapter 7.4 "Manipulation and Dexterity" using robotics-textbook-writer in `frontend/docs/module-7-capstone/04-manipulation.md`
- [ ] T083 [P] [US1] Generate Chapter 7.5 "Perception Pipeline" using robotics-textbook-writer in `frontend/docs/module-7-capstone/05-perception.md`
- [ ] T084 [P] [US1] Generate Chapter 7.6 "Behavior Planning" using robotics-textbook-writer in `frontend/docs/module-7-capstone/06-behavior.md`
- [ ] T085 [P] [US1] Generate Chapter 7.7 "Integration and Testing" using robotics-textbook-writer in `frontend/docs/module-7-capstone/07-integration.md`
- [ ] T086 [P] [US1] Generate Chapter 7.8 "Final Demonstration" using robotics-textbook-writer in `frontend/docs/module-7-capstone/08-demonstration.md`

### Technical Validation (All Modules)

- [ ] T087 [US1] Review Module 1 chapters (T031-T038) with ros2-humble-isaac-expert for technical accuracy and ROS 2 Humble compatibility
- [ ] T088 [US1] Review Module 2 chapters (T039-T046) with ros2-humble-isaac-expert for technical accuracy and ROS 2 Humble compatibility
- [ ] T089 [US1] Review Module 3 chapters (T047-T054) with ros2-humble-isaac-expert for technical accuracy and ROS 2 Humble compatibility
- [ ] T090 [US1] Review Module 4 chapters (T055-T062) with ros2-humble-isaac-expert for technical accuracy and ROS 2 Humble compatibility
- [ ] T091 [US1] Review Module 5 chapters (T063-T070) with ros2-humble-isaac-expert for technical accuracy and ROS 2 Humble compatibility
- [ ] T092 [US1] Review Module 6 chapters (T071-T078) with ros2-humble-isaac-expert for technical accuracy and ROS 2 Humble compatibility
- [ ] T093 [US1] Review Module 7 chapters (T079-T086) with ros2-humble-isaac-expert for technical accuracy and ROS 2 Humble compatibility

### Quiz Generation (All Modules)

- [ ] T094 [P] [US1] Generate quizzes for Module 1 chapters using docusaurus-quiz-generator (3-5 MCQs per chapter) in respective chapter files
- [ ] T095 [P] [US1] Generate quizzes for Module 2 chapters using docusaurus-quiz-generator (3-5 MCQs per chapter) in respective chapter files
- [ ] T096 [P] [US1] Generate quizzes for Module 3 chapters using docusaurus-quiz-generator (3-5 MCQs per chapter) in respective chapter files
- [ ] T097 [P] [US1] Generate quizzes for Module 4 chapters using docusaurus-quiz-generator (3-5 MCQs per chapter) in respective chapter files
- [ ] T098 [P] [US1] Generate quizzes for Module 5 chapters using docusaurus-quiz-generator (3-5 MCQs per chapter) in respective chapter files
- [ ] T099 [P] [US1] Generate quizzes for Module 6 chapters using docusaurus-quiz-generator (3-5 MCQs per chapter) in respective chapter files
- [ ] T100 [P] [US1] Generate quizzes for Module 7 chapters using docusaurus-quiz-generator (3-5 MCQs per chapter) in respective chapter files

### RAG Backend (Chatbot Intelligence)

- [ ] T101 [US1] Create document ingestion pipeline in `backend/app/services/ingestion.py` that converts Markdown chapters into chunks (500 tokens per constitutional mandate)
- [ ] T102 [US1] Implement embedding generation in `backend/app/services/embeddings.py` using OpenAI text-embedding-3-small per plan.md
- [ ] T103 [US1] Implement Qdrant vector store integration in `backend/app/services/vector_store.py` with chunk storage and semantic search
- [ ] T104 [US1] Create chatbot query service in `backend/app/services/chat_service.py` with context retrieval and response generation using OpenAI Agents SDK
- [ ] T105 [US1] Implement citation formatting in `backend/app/services/citation.py` to return "Chapter X, Section Y" references per FR-BS-005
- [ ] T106 [US1] Implement graceful degradation logic in `backend/app/services/chat_service.py` for insufficient context scenarios per FR-BS-006

### Chat API Endpoints

- [ ] T107 [US1] Create chat router in `backend/app/api/chat.py` with POST /api/chat/query endpoint accepting (query, mode, selected_text?)
- [ ] T108 [US1] Implement global Q&A mode endpoint logic in `backend/app/api/chat.py` (searches all chapters)
- [ ] T109 [US1] Implement selection-based Q&A mode endpoint logic in `backend/app/api/chat.py` (constrained to selected_text)
- [ ] T110 [US1] Add chat query logging in `backend/app/api/chat.py` per FR-BS-012 (anonymized for non-logged-in users)

### Chat UI Widget (Docusaurus Integration)

- [ ] T111 [US1] Create chatbot widget component in `frontend/src/components/ChatWidget/index.tsx` using React hooks per docusaurus-frontend-architect
- [ ] T112 [US1] Implement widget UI in `frontend/src/components/ChatWidget/ChatWidget.module.css` with robotics theme per ui-ux-expert
- [ ] T113 [US1] Add text selection listener in `frontend/src/components/ChatWidget/useTextSelection.ts` for selection-based Q&A mode
- [ ] T114 [US1] Integrate ChatWidget into Docusaurus theme in `frontend/src/theme/Root.tsx` to embed on all pages per FR-BS-003
- [ ] T115 [US1] Implement API client for chat endpoints in `frontend/src/services/chatApi.ts` with error handling

### Content Reindexing Automation

- [ ] T116 [US1] Create GitHub Actions workflow for content reindexing in `.github/workflows/reindex-content.yml` triggered on push to main (docs changes)
- [ ] T117 [US1] Implement reindexing script in `backend/scripts/reindex_content.py` that calls ingestion pipeline for updated chapters

**Checkpoint**: User Story 1 is fully functional - students can read 56 chapters and ask questions via RAG chatbot with citations

---

## Phase 5: User Story 2 - Personalized Learning Experience (Priority: P2)



**Goal**: Enable learners to create profiles (software experience, hardware access) and receive adaptive chatbot responses

**Why this priority**: Significantly improves learning efficiency by meeting learners where they are. Builds on base chatbot by making responses adaptive.

**Independent Test**: Create account with "Advanced Software / No Hardware" profile, ask about ROS 2, verify response skips Python basics and focuses on simulation

**Duration**: 3 weeks
**Dependencies**: Phase 2, User Story 1 (chatbot functional) complete
**Agent**: docusaurus-frontend-architect, content-personalization-expert

### Database Models

- [ ] T118 [P] [US2] Create User model in `backend/app/models/user.py` with fields (id, email, password_hash, software_experience, hardware_access, robotics_background, created_at)
- [ ] T119 [P] [US2] Create UserProfile model in `backend/app/models/user_profile.py` with relationship to User and personalization parameters

### Authentication (Better-Auth Integration)

- [ ] T120 [US2] Install Better-Auth dependencies in `backend/requirements.txt` (better-auth, pyjwt)
- [ ] T121 [US2] Configure Better-Auth in `backend/app/core/auth.py` with JWT secret, token expiration, password hashing
- [ ] T122 [US2] Create auth router in `backend/app/api/auth.py` with POST /api/auth/signup, POST /api/auth/login, POST /api/auth/logout endpoints
- [ ] T123 [US2] Implement signup endpoint in `backend/app/api/auth.py` with user creation and profile initialization
- [ ] T124 [US2] Implement login endpoint in `backend/app/api/auth.py` with JWT token generation
- [ ] T125 [US2] Implement authentication middleware in `backend/app/middleware/auth.py` for protected endpoints

### Profile Management API

- [ ] T126 [US2] Create profile router in `backend/app/api/profile.py` with GET /api/profile, PUT /api/profile endpoints
- [ ] T127 [US2] Implement get profile endpoint in `backend/app/api/profile.py` returning user profile data
- [ ] T128 [US2] Implement update profile endpoint in `backend/app/api/profile.py` with validation for software_experience and hardware_access

### Personalization Logic

- [ ] T129 [US2] Create personalization service in `backend/app/services/personalization.py` with functions to adapt chatbot responses based on user profile per content-personalization-expert
- [ ] T130 [US2] Implement beginner software experience adaptation in `backend/app/services/personalization.py` (add Python fundamentals)
- [ ] T131 [US2] Implement advanced software experience adaptation in `backend/app/services/personalization.py` (skip basics, assume proficiency)
- [ ] T132 [US2] Implement no-hardware adaptation in `backend/app/services/personalization.py` (prioritize simulation, cloud examples)
- [ ] T133 [US2] Implement Jetson Orin adaptation in `backend/app/services/personalization.py` (Jetson-optimized commands, edge deployment)
- [ ] T134 [US2] Integrate personalization service into chat_service.py to apply adaptations before response generation

### Frontend Authentication UI

- [ ] T135 [US2] Create signup component in `frontend/src/components/Auth/SignupForm.tsx` with email, password, profile fields (software_experience, hardware_access)
- [ ] T136 [US2] Create login component in `frontend/src/components/Auth/LoginForm.tsx` with email and password
- [ ] T137 [US2] Create profile management component in `frontend/src/components/Profile/ProfileSettings.tsx` with editable profile fields
- [ ] T138 [US2] Add authentication state management in `frontend/src/context/AuthContext.tsx` using React Context
- [ ] T139 [US2] Add protected route wrapper in `frontend/src/components/Auth/ProtectedRoute.tsx` for profile page
- [ ] T140 [US2] Update ChatWidget to send authentication token with queries in `frontend/src/components/ChatWidget/index.tsx`

**Checkpoint**: User Story 2 complete - users can sign up, create profiles, and receive personalized chatbot responses

---

## Phase 6: User Story 3 - Chapter-Level Content Customization (Priority: P3)

**Goal**: Enable learners to customize individual chapters (depth, example focus, assumptions) and persist preferences

**Why this priority**: Fine-grained control over learning depth. Builds on user profiling with per-chapter adjustments.

**Independent Test**: Log in, navigate to "ROS 2 Nodes" chapter, click "Personalize Chapter", select "Deep Technical + Hardware-Focused", verify chatbot responses for that chapter reflect preferences

**Duration**: 2 weeks
**Dependencies**: Phase 2, User Story 2 (auth and profiling) complete
**Agent**: content-personalization-expert, docusaurus-frontend-architect

### Database Models

- [ ] T141 [P] [US3] Create ChapterPreference model in `backend/app/models/chapter_preference.py` with fields (id, user_id, chapter_slug, depth, example_focus, assumptions, created_at, updated_at)
- [ ] T142 [US3] Add database migration for chapter_preferences table in `backend/alembic/versions/`

### Chapter Personalization API

- [ ] T143 [US3] Create chapter preferences router in `backend/app/api/chapter_preferences.py` with GET /api/chapters/:slug/preferences, PUT /api/chapters/:slug/preferences, DELETE /api/chapters/:slug/preferences endpoints
- [ ] T144 [US3] Implement get chapter preferences endpoint in `backend/app/api/chapter_preferences.py` returning preferences for specific chapter
- [ ] T145 [US3] Implement update chapter preferences endpoint in `backend/app/api/chapter_preferences.py` with validation for depth, example_focus, assumptions
- [ ] T146 [US3] Implement delete chapter preferences endpoint in `backend/app/api/chapter_preferences.py` (revert to global profile)

### Personalization Logic Extension

- [ ] T147 [US3] Extend personalization service in `backend/app/services/personalization.py` to check for chapter-specific preferences before applying global profile
- [ ] T148 [US3] Implement depth adaptation in `backend/app/services/personalization.py` (Overview: high-level summary, Balanced: standard, Deep: technical details)
- [ ] T149 [US3] Implement example focus adaptation in `backend/app/services/personalization.py` (Software: Python/simulation, Balanced: mixed, Hardware: deployment/Jetson)
- [ ] T150 [US3] Implement assumptions adaptation in `backend/app/services/personalization.py` (Beginner-Friendly: explain prerequisites, Balanced: moderate, Assumes Prior Knowledge: skip basics)

### Frontend Chapter Personalization UI

- [ ] T151 [US3] Create chapter personalization modal in `frontend/src/components/ChapterPersonalization/PersonalizationModal.tsx` with sliders/options for depth, example_focus, assumptions
- [ ] T152 [US3] Add "Personalize Chapter" button to chapter layout in `frontend/src/theme/DocItem/Layout/index.tsx`
- [ ] T153 [US3] Implement save preferences logic in `frontend/src/components/ChapterPersonalization/PersonalizationModal.tsx` calling PUT /api/chapters/:slug/preferences
- [ ] T154 [US3] Implement reset to default logic in `frontend/src/components/ChapterPersonalization/PersonalizationModal.tsx` calling DELETE /api/chapters/:slug/preferences
- [ ] T155 [US3] Update ChatWidget to send chapter context (slug, preferences) with queries in `frontend/src/components/ChatWidget/index.tsx`

**Checkpoint**: User Story 3 complete - users can customize individual chapters and preferences persist across sessions

---

## Phase 7: User Story 4 - Multilingual Access (Urdu Translation) (Priority: P4)

**Goal**: Enable Urdu-speaking learners to read chapters in Urdu with technical term preservation

**Why this priority**: Expands accessibility and inclusivity. Lower priority as it's a bonus feature.

**Independent Test**: Log in, navigate to chapter, click "Translate to Urdu", verify technical terms preserved (e.g., "ROS 2 node" not translated incorrectly)

**Duration**: 2 weeks
**Dependencies**: Phase 2, User Story 1 (content exists) complete
**Agent**: content-personalization-expert

### Database Models

- [ ] T156 [P] [US4] Create Translation model in `backend/app/models/translation.py` with fields (id, chapter_slug, language, translated_content, glossary_version, created_at, updated_at)
- [ ] T157 [P] [US4] Create TechnicalGlossary model in `backend/app/models/glossary.py` with fields (id, term_english, term_urdu, category, created_at)
- [ ] T158 [US4] Add database migrations for translations and glossary tables in `backend/alembic/versions/`

### Translation Service

- [ ] T159 [US4] Install DeepL API client in `backend/requirements.txt` (deepl-python)
- [ ] T160 [US4] Create translation service in `backend/app/services/translation.py` with functions for DeepL API integration and technical term preservation per content-personalization-expert
- [ ] T161 [US4] Implement technical glossary lookup in `backend/app/services/translation.py` to mask terms before translation
- [ ] T162 [US4] Implement translation caching in `backend/app/services/translation.py` to avoid redundant API calls per FR-UT-005
- [ ] T163 [US4] Implement translation validation in `backend/app/services/translation.py` to verify technical terms preserved correctly

### Technical Glossary Population

- [ ] T164 [US4] Seed technical glossary in `backend/scripts/seed_glossary.py` with 100+ robotics terms (ROS 2, Isaac Sim, VLA, etc.) per FR-UT-003
- [ ] T165 [US4] Run glossary seeding script to populate database with initial terms

### Translation API

- [ ] T166 [US4] Create translation router in `backend/app/api/translation.py` with POST /api/chapters/:slug/translate, GET /api/chapters/:slug/translations/:language endpoints
- [ ] T167 [US4] Implement translate chapter endpoint in `backend/app/api/translation.py` with async translation initiation and caching
- [ ] T168 [US4] Implement get translation endpoint in `backend/app/api/translation.py` returning cached translated content

### Frontend Translation UI

- [ ] T169 [US4] Create translation toggle component in `frontend/src/components/Translation/TranslationToggle.tsx` with "Translate to Urdu" and "View in English" buttons
- [ ] T170 [US4] Add translation toggle to chapter layout in `frontend/src/theme/DocItem/Layout/index.tsx`
- [ ] T171 [US4] Implement translation loading indicator in `frontend/src/components/Translation/TranslationToggle.tsx` during API call
- [ ] T172 [US4] Implement content replacement logic in `frontend/src/components/Translation/TranslationToggle.tsx` to display translated content when ready
- [ ] T173 [US4] Add "Translation may be outdated" notice in `frontend/src/components/Translation/OutdatedNotice.tsx` when source content updated

**Checkpoint**: User Story 4 complete - users can translate chapters to Urdu with technical accuracy

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and production readiness

**Duration**: 2 weeks
**Dependencies**: All user stories complete (or desired subset)

### Documentation

- [ ] T174 [P] Update README.md in repository root with complete setup instructions, architecture diagram, and constitutional reference
- [ ] T175 [P] Create API documentation in `docs/api-reference.md` with all endpoints, request/response schemas, authentication
- [ ] T176 [P] Create agent usage guide in `docs/agent-guide.md` with invocation patterns per agent-mapping.md
- [ ] T177 [P] Create deployment guide in `docs/deployment.md` with GitHub Pages setup, environment variables, database migrations

### UI/UX Enhancements

- [ ] T178 [P] Enhance custom theme in `frontend/src/css/custom.css` with robotics-themed hero section, animations per ui-ux-expert
- [ ] T179 [P] Add accessibility improvements (WCAG 2.1 AA compliance) across all components per ui-ux-expert
- [ ] T180 [P] Optimize mobile responsiveness for ChatWidget and all UI components

### Performance Optimization

- [ ] T181 [P] Implement caching strategy for chatbot queries in `backend/app/services/cache.py` targeting < 2s response latency per content-personalization-expert
- [ ] T182 [P] Optimize Qdrant vector search queries in `backend/app/services/vector_store.py` for faster semantic search
- [ ] T183 [P] Add database query optimization and indexing in `backend/app/models/` for user profiles and chapter preferences

### Security Hardening

- [ ] T184 [P] Add rate limiting middleware in `backend/app/middleware/rate_limit.py` for chat and translation endpoints
- [ ] T185 [P] Implement input validation and sanitization across all API endpoints
- [ ] T186 [P] Add CSRF protection for state-changing endpoints in Better-Auth configuration
- [ ] T187 [P] Configure secure headers (HSTS, CSP, X-Frame-Options) in FastAPI middleware

### Monitoring and Logging

- [ ] T188 [P] Set up structured logging in `backend/app/core/logging.py` with log levels (INFO, WARNING, ERROR)
- [ ] T189 [P] Add chatbot query metrics in `backend/app/services/chat_service.py` (response time, context retrieval success rate)
- [ ] T190 [P] Add translation metrics in `backend/app/services/translation.py` (cache hit rate, API call count)

### Final Validation

- [ ] T191 Run complete platform validation with all 56 chapters published, chatbot functional, auth working, personalization active, translation available
- [ ] T192 Verify constitutional compliance across all features (Spec-Driven Development, AI-Augmented Authoring, Retrieval-Augmented Learning, Open & Reproducible)
- [ ] T193 Validate all 200+ acceptance criteria from feature specifications

**Checkpoint**: Platform is production-ready with all polish and hardening complete

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 (Setup)**: No dependencies - can start immediately
- **Phase 2 (Foundational)**: Depends on Phase 1 completion - BLOCKS all user stories
- **Phase 3 (US5 - AI Agents)**: Depends on Phase 2 - Required for content creation
- **Phase 4 (US1 - Content & RAG)**: Depends on Phase 2 + Phase 3 (agents needed for content)
- **Phase 5 (US2 - Personalization)**: Depends on Phase 2 + Phase 4 (chatbot must exist)
- **Phase 6 (US3 - Chapter Customization)**: Depends on Phase 2 + Phase 5 (auth must exist)
- **Phase 7 (US4 - Translation)**: Depends on Phase 2 + Phase 4 (content must exist)
- **Phase 8 (Polish)**: Depends on all desired user stories being complete

### User Story Dependencies

- **US5 (AI Agents)**: No dependencies on other user stories - Can start after Foundational
- **US1 (Content & RAG)**: Depends on US5 (needs agents for content generation)
- **US2 (Personalization)**: Depends on US1 (needs functional chatbot)
- **US3 (Chapter Customization)**: Depends on US2 (needs auth and profiles)
- **US4 (Translation)**: Depends on US1 (needs content to translate) - Can run parallel with US2/US3

### Critical Path

**Longest path** (determines minimum timeline):
1. Setup (1 week)
2. Foundational (2 weeks)
3. AI Agents (2 weeks)
4. Content & RAG (10-12 weeks) ← BOTTLENECK
5. Personalization (3 weeks)
6. Chapter Customization (2 weeks)
7. Polish (2 weeks)

**Total Critical Path**: 22-26 weeks

### Parallel Opportunities

**Content Creation** (Phase 4, US1):
- All 56 chapters (T031-T086) can be authored in parallel using robotics-textbook-writer
- Module reviews (T087-T093) can run in parallel after respective modules complete
- Quiz generation (T094-T100) can run in parallel after respective modules complete

**Foundational Tasks** (Phase 2):
- Docusaurus config, FastAPI setup, CI/CD can all run in parallel

**User Stories After Content Creation**:
- US2 (Personalization), US3 (Chapter Customization), and US4 (Translation) can run in parallel if team capacity allows

**Polish Tasks** (Phase 8):
- Documentation, UI enhancements, performance optimization, security hardening can all run in parallel

---

## Parallel Example: Content Creation (Phase 4, US1)

```bash
# Launch all Module 1 chapter generation together:
Task: "Generate Chapter 1.1 'Introduction to Physical AI' using robotics-textbook-writer"
Task: "Generate Chapter 1.2 'Embodiment and Agency' using robotics-textbook-writer"
Task: "Generate Chapter 1.3 'Sensor Modalities' using robotics-textbook-writer"
Task: "Generate Chapter 1.4 'Actuation Systems' using robotics-textbook-writer"
Task: "Generate Chapter 1.5 'Control Paradigms' using robotics-textbook-writer"
Task: "Generate Chapter 1.6 'Sim-to-Real Transfer' using robotics-textbook-writer"
Task: "Generate Chapter 1.7 'Safety and Ethics' using robotics-textbook-writer"
Task: "Generate Chapter 1.8 'Module 1 Capstone' using robotics-textbook-writer"

# After Module 1 complete, launch Module 2 generation together
# Repeat for all 7 modules
```

---

## Implementation Strategy

### MVP First (User Stories 5 + 1 Only)

**Minimum Viable Product** (14-16 weeks):
1. Complete Phase 1: Setup (1 week)
2. Complete Phase 2: Foundational (2 weeks)
3. Complete Phase 3: US5 - AI Agents (2 weeks)
4. Complete Phase 4: US1 - Content & RAG (10-12 weeks, can be subset like 2-3 modules for faster MVP)
5. **STOP and VALIDATE**: Test independently - Can students read content and ask questions?
6. Deploy to GitHub Pages for demo

**MVP Delivers**:
- 56 chapters of technically accurate, AI-generated robotics content
- Functional RAG chatbot with semantic search and citations
- GitHub Pages deployment
- Constitutional compliance (all 4 pillars demonstrated)

### Incremental Delivery (Full 300 Points)

**After MVP** (add 6-10 weeks):
1. Add US2 (Personalization) → Test independently (3 weeks)
2. Add US3 (Chapter Customization) → Test independently (2 weeks)
3. Add US4 (Translation) → Test independently (2 weeks)
4. Add Phase 8 (Polish) → Final hardening (2 weeks)

Each user story adds value without breaking previous stories.

### Parallel Team Strategy

With 3 developers + AI agents:

**Weeks 1-5** (Together):
- Setup + Foundational + AI Agents

**Weeks 6-15** (Parallel Content Creation):
- Developer A + robotics-textbook-writer: Modules 1-2
- Developer B + robotics-textbook-writer: Modules 3-4
- Developer C + robotics-textbook-writer: Modules 5-7
- All developers use ros2-humble-isaac-expert for reviews
- All developers use docusaurus-quiz-generator for quizzes

**Weeks 16-18** (Together):
- RAG backend implementation

**Weeks 19-24** (Parallel User Stories):
- Developer A: US2 (Personalization)
- Developer B: US3 (Chapter Customization)
- Developer C: US4 (Translation)

**Weeks 25-26** (Together):
- Polish & Production Readiness

---

## Summary

**Total Tasks**: 193 tasks
- Phase 1 (Setup): 8 tasks
- Phase 2 (Foundational): 13 tasks
- Phase 3 (US5 - AI Agents): 9 tasks
- Phase 4 (US1 - Content & RAG): 86 tasks (56 chapters + validation + RAG + UI)
- Phase 5 (US2 - Personalization): 23 tasks
- Phase 6 (US3 - Chapter Customization): 15 tasks
- Phase 7 (US4 - Translation): 18 tasks
- Phase 8 (Polish): 21 tasks

**Parallel Opportunities**: 120+ tasks marked [P] can run in parallel

**Independent Test Criteria**:
- US5: Invoke agent, verify output quality
- US1: Publish chapter, verify chatbot Q&A with citations
- US2: Create profile, verify personalized responses
- US3: Customize chapter, verify chapter-specific preferences
- US4: Translate chapter, verify technical term preservation

**MVP Scope**: Phase 1 + 2 + 3 + 4 (US5 + US1 only) = 116 tasks
**Full Scope**: All 193 tasks = 300 points

**Constitutional Compliance**: All tasks trace back to constitution.md v1.0.0, approved specifications, and implementation plan

---

## Notes

- [P] tasks = different files, no dependencies, can run in parallel
- [Story] labels map tasks to user stories from spec.md for traceability
- Each user story is independently completable and testable
- Content creation (56 chapters) is the longest phase - parallelization critical
- Agent registry in `.specify/agents/registry.json` defines all agent invocation patterns
- All file paths are absolute and match directory structure from plan.md Phase 1
- Tests are EXCLUDED per template rules (not requested in specifications)
- Commit after each task or logical group for incremental progress tracking
