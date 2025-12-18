# Physical AI & Humanoid Robotics – AI-Spec Driven Interactive Course Book

**Constitutional Version**: 1.0.0
**Total Scope**: 300 points (100 base + 200 bonus)
**Tech Stack**: Docusaurus + FastAPI + Neon Postgres + Qdrant + OpenAI + Better-Auth

---

## Overview

This project is an AI-augmented, interactive course book that bridges digital intelligence and physical robotics embodiment. It features:

1. **Base System (100 points)**: Docusaurus-based course book, GitHub Pages deployment, RAG chatbot
2. **AI Intelligence (+50 points)**: Claude Code subagents and skills for content generation
3. **Authentication & Profiling (+50 points)**: Better-Auth with user background capture
4. **Chapter Personalization (+50 points)**: Dynamic content adaptation per chapter
5. **Urdu Translation (+50 points)**: Technical-accurate translation with glossary

---

## Core Features

### 🤖 Reusable AI Intelligence
- **4 Specialized Agents**: ConceptExplainer, CodeExample, RoboticsRealityCheck, Pedagogy
- **2 Reusable Skills**: ROS2CommandValidation, IsaacSimAPILookup
- **CLI Tool**: Markdown annotation system for agent invocation

### 🔐 Authentication & User Profiling (Better-Auth)
- Email/password signup with verification
- Profile questions: software experience, hardware access, robotics background
- Personalized chatbot responses based on user profile

### 🎨 Chapter-Level Personalization
- **"Personalize Chapter" button** at start of each chapter
- Customize: Depth (Overview/Balanced/Deep), Example Focus (Software/Hardware), Assumptions (Beginner/Advanced)
- Settings persist across sessions

### 🌍 Urdu Translation
- **"Translate to Urdu" button** at start of each chapter
- Preserves technical terms (e.g., "ROS 2 node" not mistranslated)
- Caches translations to avoid redundant API calls

### 💬 RAG Chatbot
- Global Q&A across entire course
- Selection-based Q&A for highlighted text
- Cites sources explicitly (Chapter X, Section Y)

---

## Tech Stack (Constitutional Mandate)

- **Frontend**: Docusaurus (React-based SSG)
- **Backend**: FastAPI (Python async)
- **Database**: Neon Serverless Postgres
- **Vector DB**: Qdrant Cloud (Free Tier)
- **AI**: OpenAI Agents SDK + Claude Code
- **Auth**: Better-Auth
- **Translation**: DeepL API
- **Deployment**: GitHub Pages + Cloud APIs

---

## Curriculum (Constitutional Authority - Locked)

1. **Module 1**: Physical AI & Embodied Intelligence
2. **Module 2**: ROS 2
3. **Module 3**: Gazebo & Unity
4. **Module 4**: NVIDIA Isaac Platform
5. **Module 5**: Vision-Language-Action (VLA)
6. **Module 6**: Conversational Robotics
7. **Module 7**: Capstone - Autonomous Humanoid

**Total**: 56 chapters (7 modules × 8 chapters each)

---

## Setup Instructions

### Prerequisites

- **Node.js**: v18+ (for Docusaurus frontend)
- **Python**: v3.11+ (for FastAPI backend)
- **Git**: Latest version

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys and database credentials
```

### Frontend Setup

```bash
cd frontend
npm install
npm start  # Development server at http://localhost:3000
```

### Run Backend

```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
uvicorn app.main:app --reload
# API at http://localhost:8000, docs at http://localhost:8000/docs
```

---

## Project Structure

```
hackathon-1/
├── .github/workflows/       # CI/CD pipelines
├── .specify/                # Spec-Kit Plus artifacts
├── specs/                   # Feature specifications
│   └── course-platform/
│       ├── spec.md          # Complete feature specification
│       ├── plan.md          # Implementation plan (11 phases)
│       ├── tasks.md         # Task breakdown (193 tasks)
│       └── agent-mapping.md # Agent-to-phase mapping
├── frontend/                # Docusaurus site
│   ├── docs/                # Course content (Markdown)
│   ├── src/                 # Custom React components
│   └── docusaurus.config.js
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── api/             # API endpoints
│   │   ├── core/            # Config, database
│   │   ├── models/          # SQLAlchemy models
│   │   └── services/        # Business logic
│   ├── tests/
│   └── requirements.txt
├── agents/                  # AI agent implementations
│   ├── claude/              # Claude Code subagents
│   └── openai/              # OpenAI agents
├── docs/                    # Project documentation
│   ├── decisions.md         # Decision log
│   └── phase-0-completion.md
├── history/                 # Prompt History Records (PHRs)
│   ├── prompts/
│   └── adr/                 # Architecture Decision Records
└── README.md                # This file
```

---

## Constitutional Principles

This project adheres to 4 non-negotiable core pillars:

1. **Spec-Driven Development**: All features originate from approved specifications
2. **AI-Augmented Authoring**: Claude Code agents orchestrate content creation
3. **Retrieval-Augmented Learning**: Chatbot grounds all responses in course content
4. **Open & Reproducible**: All code, schemas, and prompts visible in Git

**Constitution**: See `.specify/memory/constitution.md` v1.0.0

---

## Development Workflow

### Spec-Driven Development (SDD)

1. **Specification** (`/sp.specify`): Create feature specs in `specs/`
2. **Planning** (`/sp.plan`): Generate implementation plan
3. **Tasks** (`/sp.tasks`): Break down into executable tasks
4. **Implementation** (`/sp.implement`): Execute tasks following plan
5. **Validation**: Verify acceptance criteria (200+ checkpoints)

### Documentation

- **PHRs**: Prompt History Records in `history/prompts/`
- **ADRs**: Architecture Decision Records in `history/adr/`
- **Decisions**: Project decision log in `docs/decisions.md`

---

## Deployment

### Frontend (GitHub Pages)

```bash
cd frontend
npm run build
# Push to GitHub, Actions workflow deploys to gh-pages branch
```

### Backend (Cloud Provider)

- Deploy FastAPI to cloud platform (Heroku, Railway, Render, AWS Lambda)
- Configure environment variables
- Connect to Neon Postgres and Qdrant Cloud

---

## Contributing

This project follows strict Spec-Driven Development methodology:

1. All features MUST originate from approved specifications
2. No undocumented implementation permitted
3. Agent behavior rules MUST be followed (cite sources, degrade gracefully)
4. Quality bar: industry-grade accuracy, reproducible commands, real tooling

---

## License

[Specify your license here]

---

## Contact & Support

- **Issues**: Report at [GitHub Issues](https://github.com/yourusername/hackathon-1/issues)
- **Documentation**: See `docs/` directory
- **Constitution**: `.specify/memory/constitution.md`

---

**Status**: Phase 1 (Setup) - In Progress
**Next Milestone**: Phase 2 (Foundational Infrastructure)
**Estimated Completion**: 20-26 weeks
