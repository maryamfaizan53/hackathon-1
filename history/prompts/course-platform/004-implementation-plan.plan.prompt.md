---
id: 004
title: Implementation Plan for Course Platform
stage: plan
date: 2025-12-17
surface: agent
model: claude-sonnet-4-5
feature: course-platform
branch: main
user: Maryam Faizan
command: /sp.plan
labels: ["plan", "implementation", "300-points", "phase-based", "agent-driven", "docusaurus", "fastapi", "rag-chatbot"]
links:
  spec: specs/README.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/course-platform/plan.md
tests:
  - null
---

## Prompt

Generate a complete, executable implementation plan for the project:

"Physical AI & Humanoid Robotics – AI-Spec Driven Interactive Course Book"

This plan must be strictly derived from the approved /sp.specification and governed by constitution.md.
No new features may be introduced.

[Full prompt with 11-phase structure provided by user]

## Response snapshot

Successfully created comprehensive, phase-based implementation plan for the complete 300-point Physical AI & Humanoid Robotics course platform at `specs/course-platform/plan.md`.

**11 Implementation Phases Created**:

**Phase 0: Governance & Foundation Setup** (1 week)
- Constitution finalization (v1.0.0) ✅
- Specification approval checkpoint
- Agent registry definition (.specify/agents/registry.json)
- Decision log setup
- Agents: ClaudeGovernanceAgent, SpecComplianceAgent

**Phase 1: Repository & Infrastructure** (2 weeks)
- GitHub repository structure (frontend/, backend/, agents/, specs/)
- Docusaurus initialization with custom config
- FastAPI backend skeleton with /health endpoint
- Environment configuration (.env.example with all secrets)
- CI/CD pipelines (deploy.yml, test.yml)
- Agents: ClaudeInfraAgent, DeploymentAgent, ConfigValidationAgent

**Phase 2: Core Content Authoring** (8-10 weeks)
- All 7 modules × 8 chapters = 56 chapters
- Multi-agent workflow: ConceptExplainer → CodeExample → RealityCheck → Pedagogy
- Per-chapter time budget: ~3 hours (vs 8-10 hours manual)
- Milestones: Module 1-2 (MVP, 16 chapters) by week 4
- Agents: ClaudeContentAgent, ConceptExplainerAgent, CodeExampleAgent, RoboticsRealityCheckAgent, PedagogyAgent, ClaudeSVGAgent

**Phase 3: Robotics-Themed UI** (3 weeks, parallel with Phase 2)
- Custom Docusaurus theme (Electric Blue + Mechanical Orange color palette)
- Hero section with robot PNG illustration
- 15+ SVG diagrams (ROS 2 graphs, coordinate frames, sensor flow)
- CSS/SVG animations (floating robot, fade-in on scroll)
- Dark mode optimization
- Agents: ClaudeUIDesignAgent, ClaudeSVGAgent, ClaudeAnimationAgent

**Phase 4: RAG Chatbot Backend** (4 weeks)
- Document ingestion pipeline (Markdown → chunks → embeddings → Qdrant)
- Chunking strategy: 500 tokens, 50 token overlap
- OpenAI text-embedding-3-small (1536 dimensions)
- Qdrant vector store + Neon Postgres metadata
- FastAPI /api/chat/query endpoint with RAG pattern
- Agents: RAGOrchestratorAgent, DocumentChunkingAgent, EmbeddingAgent, AnswerValidationAgent

**Phase 5: Embedded Chat UI** (2 weeks)
- Floating chat widget (React component in Docusaurus)
- Selection-based Q&A (highlight text → ask question)
- Chapter context detection from URL
- Graceful error handling (API down, rate limits, no context)
- Agents: ChatUIAgent, ContextWindowAgent

**Phase 6: Reusable Intelligence** (2 weeks)
- Formalize 4 Claude Code subagents with input/output contracts
- Define 5+ agent skills (ROS 2 validation, Isaac Sim lookup, Python linting, etc.)
- Documentation: agent-guide.md, skills.md, CONTRIBUTING.md
- Agents: SubagentArchitectAgent, SkillValidationAgent

**Phase 7: Authentication & User Profiling** (3 weeks)
- Better-Auth integration (signup, signin, password reset)
- Profile setup: software experience, hardware access, robotics background
- UserProfileAgent: Convert profile to personalization parameters
- PersonalizationAgent: Adapt chatbot responses
- Agents: AuthIntegrationAgent, UserProfileAgent, PersonalizationAgent

**Phase 8: Chapter Personalization** (2 weeks)
- "Personalize Chapter" button + modal UI (Depth, Focus, Assumptions)
- ChapterPreferences table persistence
- Override global profile per chapter
- Visual indicators for personalized chapters
- Agents: ChapterAdaptationAgent, PersonalizationAgent, UserContextAgent

**Phase 9: Urdu Translation** (2 weeks)
- "Translate to Urdu" button on all chapters
- DeepL/Google Cloud Translation with robotics glossary (100+ terms)
- Technical term preservation (ROS 2, URDF, Isaac Sim in English)
- Code snippet preservation (untranslated)
- Translation caching (TranslationCache table)
- Agents: UrduTranslationAgent, TechnicalLanguageValidatorAgent

**Phase 10: QA, Validation & Compliance** (2 weeks)
- Spec compliance checklist (200+ acceptance criteria)
- Performance benchmarks (page load <2s, chatbot <3s, preference retrieval <50ms)
- Agent behavior audits (detection rates, accuracy, execution success)
- Hallucination testing (100 test questions, 0 hallucinations required)
- Security audit (OWASP Top 10)
- Agents: QAValidationAgent, SpecComplianceAgent

**Phase 11: Final Deployment & Release** (1 week)
- GitHub Pages deployment (live site)
- Production API endpoints (Render/Fly.io/Railway)
- Final documentation (README, architecture, dev-setup, deployment, agent-guide, CHANGELOG)
- Release notes v1.0.0
- Agents: DeploymentAgent, ReleaseManagerAgent

**Timeline & Effort Summary**:
- **Total Duration**: 20-26 weeks (4.5-6 months)
- **Total Effort**: 32-38 person-weeks
- **With 2-3 developers**: 16-19 weeks (4-5 months) with parallelization

**Key Parallelization Opportunities**:
- Phase 2 (Content) || Phase 3 (UI) → Weeks 3-12
- Phase 4 (Backend) can start when Phase 2 has partial content
- Phase 6 (Intelligence) can run parallel with Phase 7-8

**Technology Stack (Constitutional Mandate)**:
- Frontend: Docusaurus (React SSG) + TypeScript
- Backend: FastAPI (Python 3.11) + async/await
- Database: Neon Serverless Postgres (SQLAlchemy ORM)
- Vector DB: Qdrant Cloud (Free Tier, 1GB)
- AI: OpenAI text-embedding-3-small + GPT-4-turbo, Claude Code agents
- Auth: Better-Auth (email/password)
- Translation: DeepL API (primary), Google Cloud Translation (fallback)
- Deployment: GitHub Pages (frontend), Cloud provider (backend)
- CI/CD: GitHub Actions

**Constitutional Compliance Verified**:
- ✅ Spec-Driven Development: All phases trace to approved specs
- ✅ AI-Augmented Authoring: 10+ agents defined with clear roles
- ✅ Retrieval-Augmented Learning: RAG architecture in Phase 4-5
- ✅ Open & Reproducible: All code in Git, deterministic builds
- ✅ Mandatory Tech Stack: Exact stack from constitution
- ✅ Hardware Reality Constraints: RTX baseline, Jetson edge, simulation-first
- ✅ Agent Behavior Rules: No hallucinations, cite sources, degrade gracefully
- ✅ Quality Bar: Industry accuracy, reproducible commands, real tooling

**Per-Phase Deliverables** (Total: 50+ concrete artifacts):
- Code repositories, configs, CI/CD workflows
- 56 chapters of course content
- Custom Docusaurus theme + 15+ diagrams
- RAG backend with ingestion pipeline
- Chat UI widget
- Agent documentation and contracts
- Authentication flows
- Personalization UI
- Translation system with glossary
- QA reports and compliance checklists
- Deployment and release documentation

**Risk Mitigation Strategies** (30+ identified):
- Version incompatibilities → Pin exact versions
- API rate limits → Queuing, retry logic, caching
- Code examples breaking → Docker containers, frozen environments
- Translation quality → Bilingual expert review, user feedback
- Performance issues → Profiling, optimization, infrastructure upgrades
- Security vulnerabilities → Third-party audits, OWASP compliance

**Next Steps**:
1. Stakeholder approval of plan
2. Phase 0 kickoff (constitution finalization)
3. Phase 1 execution (infrastructure setup, weeks 1-2)
4. Phase 2-3 parallel execution (content + UI, weeks 3-12)
5. Monthly reviews against plan
6. Run /sp.tasks to generate detailed task breakdown for Phase 0-1

## Outcome

- ✅ Impact: Complete 11-phase implementation plan created for 300-point platform; detailed phase objectives, deliverables, agents, timelines, dependencies, and exit criteria for entire project lifecycle
- 🧪 Tests: No automated tests required (planning document); exit criteria defined for each phase (200+ checkpoints total) for validation during implementation
- 📁 Files: Created specs/course-platform/plan.md (~25,000 words, comprehensive implementation guide)
- 🔁 Next prompts: Obtain stakeholder approval on plan; run /sp.tasks for Phase 0-1 to generate actionable work items; create Phase 1 feature branches; begin infrastructure setup
- 🧠 Reflection: Successfully translated 5 feature specs into 11 executable phases with clear dependencies; realistic timeline (20-26 weeks) accounts for AI agent acceleration (3x faster authoring); parallelization opportunities identified (Phase 2||3 can save 3 weeks); agent-driven approach throughout with 15+ agents mapped to specific tasks; constitutional compliance verified at every phase

## Evaluation notes (flywheel)

- Failure modes observed: None (successful plan creation)
- Graders run and results (PASS/FAIL): Constitutional compliance verified across all phases (PASS); all mandatory tech stack requirements included (PASS); dependency graph validated (PASS); timeline realistic with AI acceleration factored in (PASS)
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): Prioritize Phase 0-1 execution immediately to validate infrastructure setup assumptions; create skeleton Docusaurus project to derisk publishing pipeline; test Better-Auth integration locally before Phase 7
