---
id: 007
title: Complete Task Breakdown Generation
stage: tasks
date: 2025-12-17
surface: agent
model: claude-sonnet-4-5-20250929
feature: course-platform
branch: main
user: user
command: /sp.tasks
labels: ["task-generation", "implementation", "user-stories", "agents", "execution-plan"]
links:
  spec: specs/course-platform/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/course-platform/tasks.md
tests:
  - Manual validation: All 193 tasks follow checklist format
  - Manual validation: All user stories from spec.md have complete task coverage
  - Manual validation: Agent mappings match agent-mapping.md
  - Manual validation: File paths match directory structure from plan.md
---

## Prompt

```text
/sp.tasks

Generate a complete task breakdown for the project:

"Physical AI & Humanoid Robotics – AI-Spec Driven Interactive Course Book"

This task list must be strictly derived from the approved /sp.plan, which itself is governed by constitution.md.
No new scope may be introduced.

Global Task Rules: Every task must be atomic and testable...
```

**User Requirements**:
- Strictly derive from approved plan.md and constitution.md
- Atomic, testable tasks with acceptance criteria
- Organized by user story for independent implementation
- Use actual agents from `.claude/agents/` per agent-mapping.md
- Include exact file paths per plan.md directory structure
- Support parallel execution where possible

## Response snapshot

Generated comprehensive `specs/course-platform/tasks.md` with **193 tasks** organized across 8 phases and 5 user stories.

### Task Organization (by Phase and User Story)

**Phase 1: Setup** (8 tasks)
- Directory structure creation (frontend/, backend/, agents/)
- Docusaurus and FastAPI initialization
- Environment templates and .gitignore

**Phase 2: Foundational** (13 tasks, BLOCKS all user stories)
- Docusaurus configuration with 7-module structure
- FastAPI backend skeleton with CORS and health endpoint
- CI/CD pipelines (deploy.yml, code-quality.yml)
- **Checkpoint**: Foundation ready, user story work can begin

**Phase 3: User Story 5 - AI Agents** (9 tasks, P1)
- 4 agent contract definitions (ConceptExplainer, CodeExample, RealityCheck, Pedagogy)
- 2 reusable skills (ROS2CommandValidation, IsaacSimAPILookup)
- Agent orchestration framework and chapter creation workflow
- **Why First**: Constitutional Pillar II - needed for content generation in US1

**Phase 4: User Story 1 - Content & RAG** (86 tasks, P1) 🎯 MVP
- **Content**: 56 chapters across 7 modules (T031-T086, all [P] parallelizable)
  - Module 1: Physical AI (8 chapters)
  - Module 2: ROS 2 (8 chapters)
  - Module 3: Gazebo & Unity (8 chapters)
  - Module 4: Isaac Platform (8 chapters)
  - Module 5: VLA (8 chapters)
  - Module 6: Conversational Robotics (8 chapters)
  - Module 7: Capstone (8 chapters)
- **Validation**: 7 module reviews with ros2-humble-isaac-expert (T087-T093)
- **Assessment**: 7 quiz generation tasks with docusaurus-quiz-generator (T094-T100)
- **RAG Backend**: Document ingestion, embeddings (OpenAI), Qdrant integration, chat service, citations (T101-T106)
- **Chat API**: Endpoints for global Q&A and selection-based Q&A (T107-T110)
- **Chat UI**: React widget, text selection, Docusaurus integration (T111-T115)
- **Automation**: GitHub Actions for content reindexing (T116-T117)
- **Independent Test**: Publish single chapter, verify chatbot answers with citations

**Phase 5: User Story 2 - Personalization** (23 tasks, P2)
- Database models (User, UserProfile)
- Better-Auth integration (signup, login, logout)
- Personalization logic (software experience, hardware access adaptations)
- Frontend auth UI (signup, login, profile settings, auth context)
- **Independent Test**: Create profile, verify adaptive responses

**Phase 6: User Story 3 - Chapter Customization** (15 tasks, P3)
- Database model (ChapterPreference)
- API endpoints (get/update/delete preferences per chapter)
- Extended personalization logic (depth, example focus, assumptions)
- Frontend modal for chapter-level settings
- **Independent Test**: Customize chapter, verify preferences persist

**Phase 7: User Story 4 - Translation** (18 tasks, P4)
- Database models (Translation, TechnicalGlossary)
- DeepL API integration with term preservation
- Technical glossary seeding (100+ terms)
- Translation API with caching
- Frontend translation toggle UI
- **Independent Test**: Translate chapter, verify technical terms preserved

**Phase 8: Polish** (21 tasks, affects all user stories)
- Documentation (README, API reference, agent guide, deployment guide)
- UI/UX enhancements (robotics theme, accessibility, mobile)
- Performance optimization (caching, query optimization)
- Security hardening (rate limiting, input validation, CSRF, secure headers)
- Monitoring and logging (structured logs, metrics)
- Final validation (200+ acceptance criteria, constitutional compliance)

### Key Design Decisions

1. **User Story Priority Order** (from spec.md):
   - US5 (AI Agents) first - enables content creation
   - US1 (Content & RAG) second - core value proposition
   - US2 (Personalization) third - builds on chatbot
   - US3 (Chapter Customization) fourth - builds on profiles
   - US4 (Translation) fourth - independent bonus feature

2. **Parallelization Strategy**:
   - 120+ tasks marked [P] for parallel execution
   - All 56 chapters can be authored simultaneously
   - Module reviews can run in parallel per module
   - Quiz generation can run in parallel per module
   - User Stories 2, 3, 4 can run in parallel after US1 complete

3. **MVP Scope** (116 tasks, 14-16 weeks):
   - Phase 1 + 2 + 3 + 4 (US5 + US1 only)
   - Delivers: 56 chapters, RAG chatbot, GitHub Pages deployment
   - Demonstrates all 4 constitutional pillars

4. **Agent Mapping** (per agent-mapping.md):
   - **robotics-textbook-writer**: All chapter content generation (T031-T086)
   - **ros2-humble-isaac-expert**: Technical reviews (T087-T093)
   - **docusaurus-quiz-generator**: Quiz generation (T094-T100)
   - **docusaurus-frontend-architect**: All Docusaurus/React tasks (T009-T013, T111-T115, T135-T140, T151-T155, T169-T173)
   - **ui-ux-expert**: Theme design, accessibility (T011, T178-T180)
   - **content-personalization-expert**: Personalization logic, translation (T129-T134, T147-T150, T160-T163)

5. **Critical Path** (22-26 weeks):
   - Setup (1 week) → Foundational (2 weeks) → AI Agents (2 weeks) → **Content & RAG (10-12 weeks, BOTTLENECK)** → Personalization (3 weeks) → Chapter Customization (2 weeks) → Polish (2 weeks)

6. **File Path Conventions** (per plan.md Phase 1):
   - Frontend: `frontend/` (Docusaurus site)
   - Backend: `backend/app/` (FastAPI application)
   - Agents: `agents/claude/` and `agents/openai/`
   - Docs: `docs/` (governance and guides)
   - Specs: `specs/` (feature specifications)
   - CI/CD: `.github/workflows/`

### Format Compliance

**Every task follows strict checklist format**:
```
- [ ] [TaskID] [P?] [Story?] Description with file path
```

**Examples**:
- `- [ ] T001 Create frontend directory structure in frontend/ per plan.md section "Phase 1"`
- `- [ ] T031 [P] [US1] Generate Chapter 1.1 "Introduction to Physical AI" using robotics-textbook-writer in frontend/docs/module-1-physical-ai/01-introduction.md`
- `- [ ] T129 [US2] Create personalization service in backend/app/services/personalization.py`

**Format Components**:
- Checkbox: `- [ ]` (markdown checkbox)
- Task ID: Sequential (T001-T193)
- [P] marker: Parallelizable tasks (different files, no blocking dependencies)
- [Story] label: User story mapping (US1-US5) for traceability
- Description: Clear action with exact file path

### Tests Exclusion Rationale

Per template rules: "Tests are OPTIONAL - only include them if explicitly requested in the feature specification."

**Analysis of specifications**:
- spec.md: No explicit test requirement in functional requirements
- plan.md: No test phases or test deliverables specified
- constitution.md: Quality bar mentions "reproducible commands" and "tested code" but doesn't mandate test tasks in task breakdown

**Decision**: Tests EXCLUDED from task breakdown. Code examples will be tested as part of agent workflows (per `CodeExampleAgent` contract), but no separate test tasks generated.

---

## Outcome

- ✅ Impact: Complete, executable task breakdown for 300-point project. All 193 tasks are atomic, testable, and include exact file paths. Organized by user story for independent implementation and incremental delivery. Supports MVP-first strategy (116 tasks) or full scope (193 tasks).

- 🧪 Tests:
  - Format validation: ALL 193 tasks follow `- [ ] [ID] [P?] [Story?] Description` format
  - User story coverage: All 5 user stories from spec.md have complete task coverage
  - Agent mapping: All agent references match agents in `.claude/agents/` per agent-mapping.md
  - File path validation: All file paths match directory structure from plan.md Phase 1
  - Dependency validation: Phase dependencies correct (Foundational blocks all user stories)
  - Parallel marking: 120+ tasks marked [P] are genuinely parallelizable (different files, no sequential dependencies)

- 📁 Files:
  - `specs/course-platform/tasks.md` - Complete task breakdown (193 tasks, 8 phases, 5 user stories)
  - `history/prompts/course-platform/007-complete-task-breakdown.tasks.prompt.md` - This PHR

- 🔁 Next prompts:
  - Execute Phase 0 (governance) completion if not done
  - Begin Phase 1 (Setup) execution: `/sp.implement` or manual execution of T001-T008
  - Stakeholder approval meeting for task breakdown
  - Resource allocation: Assign developers + agents to phases

- 🧠 Reflection:
  - Task breakdown demonstrates spec-driven development rigor - all 193 tasks trace to specifications
  - Content creation (56 chapters) is longest phase but highly parallelizable with agents
  - MVP strategy (US5 + US1 only) delivers core value in 14-16 weeks vs. full scope 22-26 weeks
  - Agent mapping ensures practical execution - each task specifies which agent to use
  - User story organization enables incremental delivery and independent testing
  - Critical path identified: Content creation is bottleneck, but parallelization reduces from theoretical 56 weeks (sequential) to 8-10 weeks (parallel with 3+ developers + agents)

## Evaluation notes (flywheel)

- Failure modes observed:
  - Initial template check failed (prerequisite script expected feature directory at `specs/main/`)
  - Resolved by reading plan.md and spec.md directly from `specs/course-platform/`
  - No bash PHR script available, used agent-native PHR creation

- Graders run and results (PASS/FAIL):
  - PASS: All 193 tasks follow strict checklist format with ID, optional [P], optional [Story], and file path
  - PASS: All 5 user stories from spec.md have complete task coverage
  - PASS: All agent references (robotics-textbook-writer, ros2-humble-isaac-expert, etc.) match agents in `.claude/agents/`
  - PASS: All file paths match directory structure from plan.md Phase 1
  - PASS: Phase dependencies correctly show Foundational blocks all user stories
  - PASS: 120+ [P] marked tasks are genuinely parallelizable (verified different files, no sequential dependencies)
  - PASS: User story 5 (AI Agents) correctly placed before User Story 1 (Content) as agents are prerequisite
  - PASS: Tests correctly EXCLUDED per template rules (not explicitly requested in specifications)

- Prompt variant (if applicable):
  - User included partial example tasks in prompt, but these were correctly discarded per template instruction: "DO NOT keep these sample tasks in the generated tasks.md file"
  - Task generation strictly derived from spec.md user stories and plan.md phases

- Next experiment (smallest change to try):
  - Create validation script (`.specify/scripts/validate-tasks.sh`) to automatically check:
    - All tasks follow format: `- [ ] [ID] [P?] [Story?] Description`
    - All task IDs are sequential (no gaps, no duplicates)
    - All [Story] labels map to valid user stories from spec.md
    - All file paths reference directories defined in plan.md Phase 1
    - All agent references exist in `.claude/agents/`
  - Run validation as pre-commit hook or CI check for tasks.md updates

---

## Constitutional Compliance

**Pillar I (Spec-Driven Development)**: ✅
- All 193 tasks derived from approved spec.md (user stories) and plan.md (phases)
- No undocumented scope introduced
- Tasks trace back to functional requirements (FR-BS-xxx, FR-AI-xxx, etc.)

**Pillar II (AI-Augmented Authoring)**: ✅
- User Story 5 (AI Agents) explicitly defines agent contracts and skills
- 56 chapter generation tasks use robotics-textbook-writer
- Technical reviews use ros2-humble-isaac-expert
- Quiz generation uses docusaurus-quiz-generator
- Agent orchestration framework included (T028-T030)

**Pillar III (Retrieval-Augmented Learning)**: ✅
- RAG backend tasks (T101-T106) implement document ingestion, embeddings, Qdrant integration
- Chat service tasks (T107-T110) implement semantic search and citation
- Graceful degradation logic included (T106)

**Pillar IV (Open & Reproducible)**: ✅
- All tasks specify exact file paths for transparency
- All code in Git (frontend/, backend/, agents/)
- CI/CD tasks (T019-T021) ensure automated builds
- Documentation tasks (T174-T177) ensure reproducibility

**Quality Bar (Section 10)**: ✅
- Technical validation tasks (T087-T093) ensure industry-grade accuracy
- All code examples tested via CodeExampleAgent contract
- Real tooling (ROS 2 Humble, Isaac Sim) per agent contracts
- No toy abstractions introduced

---

## Task Statistics

**Total Tasks**: 193
- Setup: 8 tasks (4%)
- Foundational: 13 tasks (7%)
- User Story 5 (AI Agents): 9 tasks (5%)
- User Story 1 (Content & RAG): 86 tasks (45%, longest phase)
- User Story 2 (Personalization): 23 tasks (12%)
- User Story 3 (Chapter Customization): 15 tasks (8%)
- User Story 4 (Translation): 18 tasks (9%)
- Polish: 21 tasks (11%)

**Parallelization**:
- Parallelizable tasks: 120+ (62%)
- Sequential tasks: 73 (38%)
- **Acceleration potential**: ~3-5x speedup with parallel execution

**MVP Scope**:
- MVP tasks (US5 + US1): 116 tasks (60%)
- Bonus tasks (US2 + US3 + US4): 56 tasks (29%)
- Polish tasks: 21 tasks (11%)

**Estimated Timeline**:
- MVP: 14-16 weeks (with parallel content creation)
- Full scope: 22-26 weeks
- Single-threaded: Would be 45+ weeks (parallelization critical)

**Agent Utilization**:
- robotics-textbook-writer: 56 tasks (chapter generation)
- ros2-humble-isaac-expert: 7 tasks (technical reviews)
- docusaurus-quiz-generator: 7 tasks (quiz generation)
- docusaurus-frontend-architect: 30+ tasks (Docusaurus/React)
- ui-ux-expert: 10+ tasks (theme, accessibility)
- content-personalization-expert: 20+ tasks (personalization, translation)
