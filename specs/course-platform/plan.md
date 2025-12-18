# Implementation Plan: Physical AI & Humanoid Robotics Course Platform

**Feature**: Complete Platform (300 Points)
**Created**: 2025-12-17
**Status**: Planning Phase
**Derived From**: All feature specifications in `specs/` directory
**Constitutional Version**: 1.0.0

---

## Executive Summary

This implementation plan provides a phase-based, dependency-aware, agent-driven roadmap for building the complete Physical AI & Humanoid Robotics course platform. The plan strictly adheres to all approved specifications and constitutional mandates.

**Total Scope**: 300 points
- Base System (Course Content): 100 points
- AI Intelligence: +50 points
- Authentication & Profiling: +50 points
- Chapter Personalization: +50 points
- Urdu Translation: +50 points

**Estimated Timeline**: 20-26 weeks (single team)
**Team Composition**: 2-3 developers + AI agents

---

## Constitutional Compliance Check

### Core Pillars Adherence

✅ **Spec-Driven Development (Pillar I)**
- All features originate from approved specifications in `specs/` directory
- No undocumented implementation permitted
- Plans and tasks trace back to specs

✅ **AI-Augmented Authoring (Pillar II)**
- Claude Code agents orchestrate content creation
- 4 specialized agents (ConceptExplainer, CodeExample, RealityCheck, Pedagogy)
- Human review required for all agent outputs

✅ **Retrieval-Augmented Learning (Pillar III)**
- RAG chatbot grounded in course content (Phase 4-5)
- All responses cite sources
- Graceful degradation when context insufficient

✅ **Open & Reproducible (Pillar IV)**
- All code, schemas, prompts visible in Git
- Deterministic builds via Docusaurus
- Transparent data flows documented

### Mandatory Stack Compliance (Section 7)

✅ **Frontend**: Docusaurus (React-based SSG)
✅ **Backend**: FastAPI (Python async)
✅ **Database**: Neon Serverless Postgres
✅ **Vector DB**: Qdrant Cloud (Free Tier)
✅ **AI**: OpenAI Agents SDK + Claude Code
✅ **Auth**: Better-Auth
✅ **Deployment**: GitHub Pages + Cloud APIs

### Quality Bar Standards (Section 10)

- Industry-grade accuracy (RealityCheckAgent validation)
- Reproducible commands (all code examples tested)
- Real tooling (ROS 2, Gazebo, Isaac Sim - no toy abstractions)
- Clear failure modes (troubleshooting sections required)

---

## Phase 0: Governance & Foundation Setup

**Duration**: 1 week
**Dependencies**: None
**Risk Level**: Low

### Objectives

1. Establish immutable project governance
2. Lock scope and rules before implementation begins
3. Create agent registry and contracts

### Deliverables

#### 1. Constitution Finalization
- **File**: `.specify/memory/constitution.md` ✅ (Already created v1.0.0)
- **Owner**: Project Lead
- **Validation**: All team members sign off

#### 2. Specification Approval Checkpoint
- **Files**: All specs in `specs/` directory ✅ (Already created)
- **Owner**: Stakeholders
- **Validation**: Formal approval meeting, documented in decision log

#### 3. Agent Registry Definition
- **File**: `.specify/agents/registry.json` (New)
- **Content**:
  ```json
  {
    "agents": [
      {
        "name": "ConceptExplainerAgent",
        "type": "claude-code-subagent",
        "purpose": "Generate educational explanations with citations",
        "spec_reference": "specs/ai-intelligence/spec.md#conceptexplaineragent-contract"
      },
      {
        "name": "CodeExampleAgent",
        "type": "claude-code-subagent",
        "purpose": "Generate executable, tested code examples",
        "spec_reference": "specs/ai-intelligence/spec.md#codeexampleagent-contract"
      },
      {
        "name": "RoboticsRealityCheckAgent",
        "type": "claude-code-subagent",
        "purpose": "Verify technical claims against authoritative sources",
        "spec_reference": "specs/ai-intelligence/spec.md#roboticsrealitycheckagent-contract"
      },
      {
        "name": "PedagogyAgent",
        "type": "claude-code-subagent",
        "purpose": "Review content for pedagogical quality",
        "spec_reference": "specs/ai-intelligence/spec.md#pedagogyagent-contract"
      },
      {
        "name": "UserProfileAgent",
        "type": "openai-agent",
        "purpose": "Interpret user profiles into personalization parameters",
        "spec_reference": "specs/auth-profiling/spec.md#userprofileagent"
      },
      {
        "name": "PersonalizationAgent",
        "type": "openai-agent",
        "purpose": "Adapt chatbot responses based on user profile",
        "spec_reference": "specs/auth-profiling/spec.md#personalizationagent"
      }
    ],
    "skills": [
      {
        "name": "ROS2CommandValidation",
        "description": "Validate ROS 2 commands for syntax and availability",
        "input_schema": "specs/ai-intelligence/spec.md#skill-contracts"
      },
      {
        "name": "IsaacSimAPILookup",
        "description": "Look up Isaac Sim API documentation",
        "input_schema": "specs/ai-intelligence/spec.md#skill-contracts"
      }
    ]
  }
  ```
- **Owner**: Claude Code (AI Intelligence Lead)

#### 4. Decision Log Setup
- **File**: `docs/decisions.md`
- **Format**: Date, Decision, Rationale, Alternatives Considered
- **Owner**: Project Lead

### Agents Involved

- **ClaudeGovernanceAgent**: Ensures all governance docs are complete and consistent
- **SpecComplianceAgent**: Validates specs against constitution

### Exit Criteria

- [ ] Constitution v1.0.0 ratified (already complete)
- [ ] All 5 feature specs approved by stakeholders
- [ ] Agent registry created and reviewed
- [ ] Decision log initialized
- [ ] Team onboarded on Spec-Driven Development process

---

## Phase 1: Repository, Tooling & Infrastructure Setup

**Duration**: 2 weeks
**Dependencies**: Phase 0 complete
**Risk Level**: Medium (external dependencies)

### Objectives

1. Prepare technical foundation for development
2. Set up CI/CD pipeline
3. Establish development environment standards

### Deliverables

#### 1. GitHub Repository Structure

**Directory Structure**:
```
hackathon-1/
├── .github/
│   └── workflows/
│       ├── deploy.yml          # GitHub Pages deployment
│       ├── test.yml            # Automated testing
│       └── code-quality.yml    # Linting, type checking
├── frontend/                   # Docusaurus site
│   ├── docs/                   # Course content (Markdown)
│   │   ├── module-1-physical-ai/
│   │   ├── module-2-ros2/
│   │   └── ...
│   ├── src/
│   │   ├── components/         # Custom React components
│   │   ├── css/                # Custom styles
│   │   └── theme/              # Docusaurus theme customization
│   ├── static/                 # Static assets
│   ├── docusaurus.config.js
│   └── package.json
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── api/                # API endpoints
│   │   ├── core/               # Config, security
│   │   ├── models/             # Database models
│   │   ├── services/           # Business logic
│   │   └── main.py
│   ├── tests/
│   ├── requirements.txt
│   └── .env.example
├── agents/                     # AI agent implementations
│   ├── claude/                 # Claude Code subagents
│   └── openai/                 # OpenAI agents
├── specs/                      # Feature specifications ✅
├── .specify/                   # Spec-Kit Plus artifacts ✅
└── README.md
```

**Actions**:
- Create directory structure via script
- Initialize Git submodules if needed
- Set up `.gitignore` for Python, Node.js, secrets

**Owner**: ClaudeInfraAgent
**Estimated Effort**: 1 day

#### 2. Docusaurus Initialization

**Installation**:
```bash
cd frontend
npx create-docusaurus@latest . classic --typescript
npm install
```

**Configuration** (`docusaurus.config.js`):
```javascript
module.exports = {
  title: 'Physical AI & Humanoid Robotics',
  tagline: 'Bridge Digital Intelligence and Physical Embodiment',
  url: 'https://yourusername.github.io',
  baseUrl: '/hackathon-1/',
  organizationName: 'yourusername',
  projectName: 'hackathon-1',

  themeConfig: {
    navbar: {
      title: 'Physical AI Course',
      items: [
        {
          type: 'doc',
          docId: 'intro',
          position: 'left',
          label: 'Course',
        },
        {
          href: 'https://github.com/yourusername/hackathon-1',
          label: 'GitHub',
          position: 'right',
        },
      ],
    },
    prism: {
      theme: require('prism-react-renderer/themes/github'),
      darkTheme: require('prism-react-renderer/themes/dracula'),
      additionalLanguages: ['python', 'cpp', 'yaml', 'xml'],
    },
  },

  plugins: [
    [
      '@docusaurus/plugin-content-docs',
      {
        sidebarPath: require.resolve('./sidebars.js'),
        editUrl: 'https://github.com/yourusername/hackathon-1/edit/main/frontend/',
      },
    ],
  ],
};
```

**Custom Theme Setup**:
- Install theme dependencies: `npm install --save @docusaurus/theme-classic`
- Create `src/css/custom.css` for robotics-themed styling
- Set up dark mode defaults

**Owner**: ClaudeInfraAgent + ClaudeUIDesignAgent
**Estimated Effort**: 2 days

#### 3. FastAPI Backend Skeleton

**Installation**:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install fastapi uvicorn[standard] sqlalchemy alembic python-dotenv pydantic-settings
pip freeze > requirements.txt
```

**Project Structure** (`backend/app/`):
```python
# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

app = FastAPI(
    title="Physical AI Course API",
    version="1.0.0",
    description="Backend for RAG chatbot, auth, and personalization"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health_check():
    return {"status": "healthy"}

# Include routers (to be added in later phases)
# app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
# app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
```

```python
# core/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    OPENAI_API_KEY: str
    QDRANT_URL: str
    QDRANT_API_KEY: str
    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000"]

    class Config:
        env_file = ".env"

settings = Settings()
```

**Owner**: ClaudeInfraAgent
**Estimated Effort**: 2 days

#### 4. Environment Configuration

**Create** `.env.example`:
```bash
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/physical_ai_course

# OpenAI
OPENAI_API_KEY=sk-...

# Qdrant Cloud
QDRANT_URL=https://your-cluster.qdrant.io
QDRANT_API_KEY=...

# Better-Auth (Phase 7)
AUTH_SECRET=generate-with-openssl-rand-base64-32
AUTH_URL=http://localhost:8000

# Translation API (Phase 9)
DEEPL_API_KEY=...

# Environment
ENVIRONMENT=development
ALLOWED_ORIGINS=["http://localhost:3000"]
```

**Security Guidelines**:
- Never commit `.env` to Git
- Use different `.env` files for dev/staging/prod
- Rotate secrets every 90 days

**Owner**: ConfigValidationAgent
**Estimated Effort**: 0.5 days

#### 5. CI/CD Skeleton for GitHub Pages

**Create** `.github/workflows/deploy.yml`:
```yaml
name: Deploy to GitHub Pages

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  deploy:
    name: Deploy to GitHub Pages
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - uses: actions/setup-node@v3
        with:
          node-version: 18
          cache: npm
          cache-dependency-path: frontend/package-lock.json

      - name: Install dependencies
        working-directory: frontend
        run: npm ci

      - name: Build website
        working-directory: frontend
        run: npm run build

      - name: Deploy to GitHub Pages
        if: github.ref == 'refs/heads/main'
        uses: peaceiris/actions-gh-pages@v3
        with:
          github_token: ${{ secrets.GITHUB_TOKEN }}
          publish_dir: ./frontend/build
          user_name: github-actions[bot]
          user_email: github-actions[bot]@users.noreply.github.com
```

**Create** `.github/workflows/test.yml`:
```yaml
name: Tests

on: [push, pull_request]

jobs:
  frontend-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: 18
      - working-directory: frontend
        run: |
          npm ci
          npm run test

  backend-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - working-directory: backend
        run: |
          pip install -r requirements.txt
          pytest tests/
```

**Owner**: DeploymentAgent
**Estimated Effort**: 1 day

#### 6. Development Environment Standards

**Documentation** (`docs/dev-setup.md`):
- Prerequisites (Python 3.11+, Node 18+, Docker)
- Local setup instructions
- How to run frontend dev server (`npm start`)
- How to run backend dev server (`uvicorn app.main:app --reload`)
- Testing conventions

**Tools**:
- **Linting**: `black`, `flake8` (Python), `eslint`, `prettier` (TypeScript/React)
- **Type Checking**: `mypy` (Python), TypeScript strict mode
- **Pre-commit Hooks**: `pre-commit` library

**Owner**: ClaudeInfraAgent
**Estimated Effort**: 1 day

### Agents Involved

- **ClaudeInfraAgent**: Repository structure, configuration files
- **DeploymentAgent**: CI/CD pipelines, GitHub Actions
- **ConfigValidationAgent**: Environment validation, security checks

### Exit Criteria

- [ ] Repository structure matches specification
- [ ] Docusaurus builds without errors (`npm run build`)
- [ ] FastAPI starts without errors (`uvicorn app.main:app`)
- [ ] `/health` endpoint returns 200 OK
- [ ] GitHub Actions workflows pass on test branch
- [ ] Dev environment documentation complete
- [ ] All secrets in `.env.example` documented

### Known Risks & Mitigations

**Risk**: Docusaurus version incompatibility with custom plugins
**Mitigation**: Pin exact versions in `package.json`, test build locally before committing

**Risk**: GitHub Pages deployment fails due to incorrect base URL
**Mitigation**: Test with `npm run serve` locally to verify paths

**Risk**: Neon Postgres free tier limits exceeded during dev
**Mitigation**: Use local PostgreSQL for development, Neon only for staging/prod

---

## Phase 2: Core Course Content Authoring (AI-Written Book)

**Duration**: 8-10 weeks (parallel with Phase 3)
**Dependencies**: Phase 1 complete, AI Intelligence agents operational
**Risk Level**: High (content quality, volume)

### Objectives

1. Generate complete curriculum for all 7 modules
2. Ensure all code examples are executable and tested
3. Validate technical accuracy via RoboticsRealityCheckAgent

### Module Breakdown

| Module | Chapters | Estimated Effort | Priority |
|--------|----------|------------------|----------|
| 1. Physical AI & Embodied Intelligence | 8 | 1.5 weeks | P1 (MVP) |
| 2. ROS 2 | 8 | 2 weeks | P1 (MVP) |
| 3. Gazebo & Unity | 8 | 1.5 weeks | P2 |
| 4. NVIDIA Isaac Platform | 8 | 2 weeks | P2 |
| 5. Vision-Language-Action | 8 | 1.5 weeks | P3 |
| 6. Conversational Robotics | 8 | 1.5 weeks | P3 |
| 7. Capstone: Autonomous Humanoid | 8 | 2 weeks | P3 |

**Total**: 56 chapters

### Content Authoring Workflow (Per Chapter)

#### Step 1: Chapter Planning (ConceptExplainerAgent)

**Input**:
- Chapter title (e.g., "ROS 2 Publisher Nodes")
- Target audience: intermediate
- Learning objectives (from spec)

**Agent Invocation**:
```python
result = ConceptExplainerAgent.invoke({
    "concept_name": "ROS 2 Publisher Nodes",
    "target_audience": "intermediate",
    "max_word_count": 2500,
    "include_example": True,
    "citation_style": "inline"
})
```

**Output**:
- Conceptual explanation (2000-2500 words)
- 2-3 authoritative citations
- Practical example outline

**Quality Check**: Human author reviews for clarity and flow

**Estimated Time**: 30 minutes per chapter

#### Step 2: Code Example Generation (CodeExampleAgent)

**Input**:
- Technology: "ROS 2"
- Task: "Create a publisher node that sends velocity commands"
- Language: Python
- Complexity: standard
- Hardware target: simulation

**Agent Invocation**:
```python
result = CodeExampleAgent.invoke({
    "technology": "ROS 2",
    "task_description": "Create a publisher node that sends velocity commands to /cmd_vel topic",
    "language": "python",
    "complexity": "standard",
    "hardware_target": "simulation",
    "include_comments": True
})
```

**Output**:
- Complete Python file with ROS 2 code
- Dependencies list (`rclpy`, `geometry_msgs`)
- Execution command (`ros2 run package_name node_name`)
- Expected output description

**Validation**: Agent automatically tests code in Docker sandbox (ROS 2 Humble environment)

**Quality Check**: Human author tests on local ROS 2 installation

**Estimated Time**: 20 minutes per example (2-3 per chapter = 40-60 minutes)

#### Step 3: Technical Accuracy Verification (RoboticsRealityCheckAgent)

**Input**:
- All technical claims from chapter content

**Agent Invocation**:
```python
for claim in extract_claims(chapter_content):
    result = RoboticsRealityCheckAgent.invoke({
        "claim": claim,
        "severity": "high"
    })
    if result["verdict"] != "accurate":
        flag_for_human_review(claim, result["corrections"])
```

**Output**:
- Verdict for each claim (accurate/inaccurate/partially_accurate)
- Corrections with citations to official docs
- Confidence score

**Quality Check**: Human author reviews flagged claims and applies corrections

**Estimated Time**: 15 minutes per chapter

#### Step 4: Pedagogical Review (PedagogyAgent)

**Input**:
- Complete chapter draft (explanation + code + exercises)

**Agent Invocation**:
```python
result = PedagogyAgent.invoke({
    "content": chapter_markdown,
    "content_type": "chapter",
    "target_audience": "intermediate",
    "focus_areas": ["clarity", "progression", "examples"]
})
```

**Output**:
- Overall pedagogical score (0-100)
- Strengths (what works well)
- Improvements (specific suggestions with priorities)
- Learning progression assessment
- Example quality assessment

**Quality Check**: Human author applies high-priority improvements

**Estimated Time**: 20 minutes per chapter

#### Step 5: Diagram & Visualization Creation

**Manual**: Use tools like draw.io, Lucidchart, or Excalidraw
**AI-Assisted**: ClaudeSVGAgent generates simple diagrams from descriptions

**Requirements** (per Constitutional Quality Bar):
- All diagrams have alt text for accessibility
- SVG format preferred (scalable, editable)
- Consistent color scheme (align with theme)

**Estimated Time**: 30 minutes per chapter

#### Step 6: Exercise Creation

**Requirements**:
- Minimum 3 exercises per chapter
- Mix of conceptual questions and hands-on coding tasks
- Clear success criteria
- Estimated completion time (for learner expectations)

**Example Exercise Template**:
```markdown
### Exercise 2: Create a ROS 2 Subscriber Node

**Objective**: Practice creating subscriber nodes by building a node that listens to `/cmd_vel` and logs velocity commands.

**Instructions**:
1. Create a new Python file `velocity_logger.py`
2. Import required ROS 2 packages
3. Create a subscriber to `/cmd_vel` topic
4. Log linear and angular velocities to console
5. Test by running `ros2 run turtlesim turtlesim_node` in another terminal

**Success Criteria**:
- Node subscribes to correct topic
- Logs display velocity values when turtlesim receives commands
- No errors in console output

**Estimated Time**: 15 minutes

**Solution**: [Link to solutions.md]
```

**Estimated Time**: 30 minutes per chapter

#### Step 7: Integration & Formatting

**Actions**:
- Combine all sections into single Markdown file
- Format according to Docusaurus conventions
- Add front matter (title, sidebar_label, sidebar_position)
- Insert code syntax highlighting hints
- Add internal links to related chapters
- Add "Previous" and "Next" navigation hints

**Example Chapter Structure**:
```markdown
---
sidebar_label: 'Publisher Nodes'
sidebar_position: 3
---

# ROS 2 Publisher Nodes

## Learning Objectives
- Understand the publisher-subscriber pattern in ROS 2
- Create and configure publisher nodes
- Send messages to topics using different QoS profiles

## Conceptual Overview
[ConceptExplainer output]

## Code Example: Basic Publisher
[CodeExample output with syntax highlighting]

## Advanced Concepts
- QoS profiles and reliability
- Publisher lifecycle management
- Multi-threaded publishers

## Exercises
[3 exercises]

## Troubleshooting Common Errors
- "Failed to create publisher": Check topic name and message type
- "Messages not received": Verify QoS compatibility between pub/sub

## References
1. [ROS 2 Documentation: Writing a Simple Publisher](https://docs.ros.org/en/humble/Tutorials/...)
2. [Design Article: About Quality of Service](https://design.ros2.org/articles/qos.html)
```

**Estimated Time**: 15 minutes per chapter

### Total Per-Chapter Time Budget

- Planning: 30 min
- Code examples: 60 min (avg 2 examples)
- Technical verification: 15 min
- Pedagogical review: 20 min
- Diagrams: 30 min
- Exercises: 30 min
- Integration: 15 min

**Total**: ~3 hours per chapter (with AI assistance)
**Manual equivalent**: ~8-10 hours per chapter

**56 chapters × 3 hours = 168 hours = ~4-5 weeks** (with 1-2 authors working full-time + AI agents)

### Content Milestones

**Week 1-2**: Module 1 (Physical AI) - 8 chapters
**Week 3-4**: Module 2 (ROS 2) - 8 chapters
**Week 5-6**: Module 3 (Gazebo & Unity) - 8 chapters
**Week 7-8**: Module 4 (Isaac Platform) - 8 chapters
**Week 9**: Module 5 (VLA) - 8 chapters
**Week 10**: Modules 6-7 (Conversational Robotics + Capstone) - 16 chapters

### Deliverables

- [ ] 56 chapter Markdown files in `frontend/docs/` organized by module
- [ ] All code examples tested and executable (validation report)
- [ ] All technical claims verified by RealityCheckAgent (audit log)
- [ ] All chapters reviewed by PedagogyAgent (score >70/100)
- [ ] Diagrams created and embedded (SVG/PNG)
- [ ] Exercises with solutions
- [ ] Chapter navigation configured in `sidebars.js`

### Agents Involved

- **ClaudeContentAgent**: Coordinates multi-agent authoring workflow
- **ConceptExplainerAgent**: Generates explanations with citations
- **CodeExampleAgent**: Generates and tests code examples
- **RoboticsRealityCheckAgent**: Verifies technical accuracy
- **PedagogyAgent**: Reviews pedagogical quality
- **ClaudeSVGAgent**: Generates diagrams from descriptions

### Exit Criteria

- [ ] All 56 chapters authored and reviewed
- [ ] 100% of code examples pass execution tests on reference hardware (RTX 3060)
- [ ] 0 inaccuracies detected in spot-check review by 3 external experts
- [ ] All chapters include min 2000 words, 2 code examples, 3 exercises, 3 citations
- [ ] Docusaurus builds successfully with all content
- [ ] Content passes accessibility audit (WCAG 2.1 AA)

### Known Risks & Mitigations

**Risk**: Code examples break due to ROS 2/Gazebo/Isaac Sim version updates
**Mitigation**: Pin exact versions in docs, set up Docker containers with frozen environments, schedule quarterly review

**Risk**: Agent-generated content is repetitive or lacks depth
**Mitigation**: Human review required for all content, use temperature=0.3 for variety in examples, enforce unique learning objectives per chapter

**Risk**: 56 chapters take longer than estimated
**Mitigation**: Prioritize MVP modules (1-2) first, parallelize authoring across team members, reduce scope to 6 chapters per module if necessary (48 total)

---

## Phase 3: Robotics-Themed UI & Visual System

**Duration**: 3 weeks (parallel with Phase 2)
**Dependencies**: Phase 1 complete, partial Phase 2 content available for testing
**Risk Level**: Medium

### Objectives

1. Implement professional, modern robotics-themed UI
2. Optimize for readability and engagement
3. Ensure responsive design across devices

### Deliverables

#### 1. Custom Docusaurus Theme

**Color Palette** (Robotics-inspired):
```css
/* src/css/custom.css */
:root {
  /* Primary (Electric Blue - represents AI/digital) */
  --ifm-color-primary: #0066CC;
  --ifm-color-primary-dark: #005BB8;
  --ifm-color-primary-darker: #0055AD;
  --ifm-color-primary-darkest: #00468F;
  --ifm-color-primary-light: #0071E0;
  --ifm-color-primary-lighter: #007AEB;
  --ifm-color-primary-lightest: #1A8CFF;

  /* Accent (Mechanical Orange - represents physical) */
  --accent-color: #FF6600;

  /* Neutral */
  --ifm-background-color: #FFFFFF;
  --ifm-navbar-background-color: #1A1A1A;
  --ifm-code-background: #F5F5F5;

  /* Dark mode */
  --ifm-color-primary-dark-mode: #3399FF;
  --ifm-background-color-dark: #121212;
}

/* Typography */
:root {
  --ifm-font-family-base: 'Inter', system-ui, -apple-system, sans-serif;
  --ifm-font-family-monospace: 'Fira Code', 'Monaco', 'Courier New', monospace;
  --ifm-heading-font-family: 'Space Grotesk', sans-serif;
}
```

**Custom Components**:
- Syntax highlighting with ROS 2/robotics keywords
- Code copy button with toast notification
- Expandable sections for advanced topics
- Callout boxes (Note, Warning, Tip, Hardware Requirement)

**Owner**: ClaudeUIDesignAgent
**Estimated Effort**: 1 week

#### 2. Hero Section with Robot PNG

**Design**:
- Full-width hero section on homepage
- High-quality robot illustration (PNG with transparent background)
- Animated entry (fade in + slight parallax scroll effect)
- CTA buttons: "Start Learning" + "View Curriculum"

**Assets**:
- Robot PNG: Humanoid robot in teaching pose (commission from designer or use Stable Diffusion)
- Background: Subtle circuit board pattern or geometric mesh

**Implementation** (`src/components/HomepageHeader/index.tsx`):
```tsx
import React from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import styles from './styles.module.css';

export default function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <div className={styles.heroContent}>
          <div className={styles.heroText}>
            <h1 className="hero__title">{siteConfig.title}</h1>
            <p className="hero__subtitle">{siteConfig.tagline}</p>
            <div className={styles.buttons}>
              <Link
                className="button button--secondary button--lg"
                to="/docs/intro">
                Start Learning →
              </Link>
              <Link
                className="button button--outline button--lg"
                to="/docs/curriculum">
                View Curriculum
              </Link>
            </div>
          </div>
          <div className={styles.heroImage}>
            <img
              src="/img/hero-robot.png"
              alt="Humanoid robot teaching Physical AI"
              className={styles.robotImage}
            />
          </div>
        </div>
      </div>
    </header>
  );
}
```

**Owner**: ClaudeUIDesignAgent
**Estimated Effort**: 3 days

#### 3. SVG Diagrams for Robotics Concepts

**Key Diagrams** (to be created):
- ROS 2 computation graph (nodes, topics, services)
- Robot coordinate frames (base_link, odom, map)
- Sensor data flow (LIDAR → processing → control)
- Sim-to-Real workflow
- Reinforcement learning loop for robotics

**Tools**:
- Manual: Figma, Illustrator, draw.io
- AI-Assisted: ClaudeSVGAgent generates from text descriptions

**Example Prompt for ClaudeSVGAgent**:
```
Generate an SVG diagram showing:
- 3 ROS 2 nodes (rectangles with rounded corners, labeled "Camera Node", "Image Processor", "Object Detector")
- 2 topics (ellipses, labeled "/camera/image_raw" and "/detected_objects")
- Arrows showing data flow from Camera → Image Processor → Object Detector
- Color: Primary nodes blue (#0066CC), topics orange (#FF6600)
- Size: 600x400px, responsive
```

**Diagram Standards**:
- Consistent color scheme matching theme
- Accessible (ARIA labels, alt text)
- Responsive (scale on mobile)
- Interactive where helpful (hover states, tooltips)

**Owner**: ClaudeSVGAgent + Human Designer
**Estimated Effort**: 1 week (2-3 diagrams per day)

#### 4. Subtle Animations (CSS/SVG)

**Animation Types**:
- Hero robot: Subtle floating animation (3s loop)
- Code blocks: Fade-in on scroll (Intersection Observer API)
- Diagrams: Elements animate in sequence on first view
- Navigation: Smooth scroll, hover states

**Implementation** (`src/css/animations.css`):
```css
/* Floating robot animation */
@keyframes float {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-20px); }
}

.robotImage {
  animation: float 3s ease-in-out infinite;
}

/* Fade-in on scroll */
.fade-in-on-scroll {
  opacity: 0;
  transform: translateY(20px);
  transition: opacity 0.6s ease, transform 0.6s ease;
}

.fade-in-on-scroll.visible {
  opacity: 1;
  transform: translateY(0);
}

/* Code block highlight */
.code-block-highlight {
  border-left: 4px solid var(--accent-color);
  background: rgba(255, 102, 0, 0.1);
  transition: background 0.3s ease;
}
```

**Accessibility Considerations**:
- Respect `prefers-reduced-motion` media query
- All animations optional (can be disabled)
- No flashing or strobing effects

**Owner**: ClaudeAnimationAgent
**Estimated Effort**: 3 days

#### 5. Dark-Mode Optimized Layout

**Requirements**:
- Dark mode toggle in navbar (moon/sun icon)
- Persistent preference (localStorage)
- High contrast ratios (WCAG AAA)
- Optimized syntax highlighting for dark backgrounds

**Dark Mode Overrides**:
```css
[data-theme='dark'] {
  --ifm-background-color: #121212;
  --ifm-navbar-background-color: #1E1E1E;
  --ifm-footer-background-color: #1E1E1E;
  --ifm-code-background: #2D2D2D;
  --ifm-color-primary: #3399FF;
  --accent-color: #FF8533;
}
```

**Owner**: ClaudeUIDesignAgent
**Estimated Effort**: 2 days

### Agents Involved

- **ClaudeUIDesignAgent**: Theme design, color palette, layout
- **ClaudeSVGAgent**: Generate diagrams from descriptions
- **ClaudeAnimationAgent**: CSS/SVG animations

### Exit Criteria

- [ ] Custom theme applied across all pages
- [ ] Hero section with robot illustration live on homepage
- [ ] 15+ SVG diagrams created and embedded
- [ ] All animations tested across browsers (Chrome, Firefox, Safari, Edge)
- [ ] Dark mode fully functional with high contrast
- [ ] Responsive design validated on mobile (iPhone SE), tablet (iPad), desktop (1920x1080)
- [ ] Accessibility audit passes (Lighthouse score >90)

### Known Risks & Mitigations

**Risk**: Custom theme breaks Docusaurus upgrades
**Mitigation**: Follow Docusaurus swizzling guidelines, minimize DOM structure changes, test upgrades on separate branch

**Risk**: Animations cause performance issues on low-end devices
**Mitigation**: Use CSS transforms (GPU-accelerated), implement lazy loading, provide disable option

**Risk**: Robot illustration looks unprofessional or generic
**Mitigation**: Commission professional designer or use high-quality stock assets, gather team feedback early

---

## Phase 4: RAG Chatbot Backend Architecture

**Duration**: 4 weeks
**Dependencies**: Phase 2 complete (content available), Phase 1 backend ready
**Risk Level**: High (complex system, external APIs)

### Objectives

1. Build retrieval-augmented generation backend for chatbot
2. Integrate OpenAI Agents SDK with course content
3. Ensure fast, accurate responses with source citations

### Deliverables

#### 1. Document Ingestion Pipeline

**Purpose**: Convert course Markdown to embeddings stored in Qdrant

**Architecture**:
```
Course Content (Markdown)
  ↓
Document Loader (reads all .md files)
  ↓
Text Splitter (chunks into ~500 tokens with overlap)
  ↓
Embedding Generator (OpenAI text-embedding-3-small)
  ↓
Qdrant Vector Store (with metadata: chapter, module, URL)
  ↓
Neon Postgres Metadata (chapter_id, last_updated, embedding_count)
```

**Implementation** (`backend/app/services/ingestion.py`):
```python
from pathlib import Path
from openai import OpenAI
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, VectorParams, Distance
import hashlib

client = OpenAI()
qdrant = QdrantClient(url=settings.QDRANT_URL, api_key=settings.QDRANT_API_KEY)

COLLECTION_NAME = "course_content"
CHUNK_SIZE = 500  # tokens
CHUNK_OVERLAP = 50  # tokens

def ingest_course_content(content_dir: Path):
    """Ingest all Markdown files from content directory."""

    # Create Qdrant collection if not exists
    qdrant.recreate_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=1536, distance=Distance.COSINE)
    )

    for md_file in content_dir.rglob("*.md"):
        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Extract metadata
        module_name = md_file.parent.name
        chapter_slug = md_file.stem

        # Split into chunks
        chunks = split_text(content, CHUNK_SIZE, CHUNK_OVERLAP)

        for i, chunk in enumerate(chunks):
            # Generate embedding
            embedding = client.embeddings.create(
                input=chunk,
                model="text-embedding-3-small"
            ).data[0].embedding

            # Generate unique ID
            point_id = hashlib.md5(f"{chapter_slug}-{i}".encode()).hexdigest()

            # Upsert to Qdrant
            qdrant.upsert(
                collection_name=COLLECTION_NAME,
                points=[PointStruct(
                    id=point_id,
                    vector=embedding,
                    payload={
                        "text": chunk,
                        "module": module_name,
                        "chapter": chapter_slug,
                        "chunk_index": i,
                        "url": f"/docs/{module_name}/{chapter_slug}",
                    }
                )]
            )

        print(f"✅ Ingested {len(chunks)} chunks from {md_file.name}")

def split_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    """Split text into overlapping chunks."""
    # Implement sliding window chunking
    # (Use langchain.text_splitter.RecursiveCharacterTextSplitter)
    pass
```

**Triggering**:
- Manual: `python -m app.services.ingestion` during content updates
- Automated: GitHub Actions workflow after content push

**Owner**: RAGOrchestratorAgent + DocumentChunkingAgent
**Estimated Effort**: 1 week

#### 2. Chunking and Embedding Logic

**Chunking Strategy**:
- Use recursive character splitting (langchain)
- Preserve Markdown structure (don't split mid-code-block)
- Chunk size: ~500 tokens (~2000 characters)
- Overlap: 50 tokens (~200 characters) to maintain context across chunks

**Embedding Model**: OpenAI `text-embedding-3-small`
- Dimension: 1536
- Cost: $0.02 / 1M tokens
- Estimated cost for 56 chapters (~400K tokens): **$0.008** (negligible)

**Optimization**:
- Cache embeddings (only re-embed changed content)
- Batch embedding requests (100 chunks per API call)

**Owner**: EmbeddingAgent
**Estimated Effort**: 3 days

#### 3. Qdrant Vector Storage

**Collection Schema**:
```python
{
    "collection_name": "course_content",
    "vectors": {
        "size": 1536,
        "distance": "Cosine"
    },
    "payload": {
        "text": "string",           # Chunk content
        "module": "string",         # e.g., "module-2-ros2"
        "chapter": "string",        # e.g., "publisher-nodes"
        "chunk_index": "integer",
        "url": "string",            # e.g., "/docs/module-2-ros2/publisher-nodes"
        "content_hash": "string"    # SHA-256 for change detection
    }
}
```

**Query Example**:
```python
def search_similar_chunks(query: str, top_k: int = 5):
    """Semantic search for relevant chunks."""

    # Generate query embedding
    query_embedding = client.embeddings.create(
        input=query,
        model="text-embedding-3-small"
    ).data[0].embedding

    # Search Qdrant
    results = qdrant.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_embedding,
        limit=top_k,
        with_payload=True
    )

    return [
        {
            "text": hit.payload["text"],
            "url": hit.payload["url"],
            "score": hit.score
        }
        for hit in results
    ]
```

**Owner**: RAGOrchestratorAgent
**Estimated Effort**: 3 days

#### 4. Neon Postgres Metadata Store

**Schema** (`backend/app/models/chat.py`):
```python
from sqlalchemy import Column, Integer, String, DateTime, JSON, Text
from sqlalchemy.dialects.postgresql import UUID
import uuid

class ChatQuery(Base):
    __tablename__ = "chat_queries"

    query_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), nullable=True)  # Null for non-logged-in users
    query_text = Column(Text, nullable=False)
    query_mode = Column(String(20), nullable=False)  # 'global' or 'selection'
    selected_text = Column(Text, nullable=True)
    response_text = Column(Text, nullable=False)
    sources_cited = Column(JSON, nullable=False)  # [{"url": "...", "title": "..."}]
    response_time_ms = Column(Integer)
    user_feedback = Column(String(20), nullable=True)  # 'thumbs_up', 'thumbs_down', null
    created_at = Column(DateTime, default=datetime.utcnow)

class Chapter(Base):
    __tablename__ = "chapters"

    chapter_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    slug = Column(String(255), unique=True, nullable=False)
    title = Column(String(255), nullable=False)
    module_name = Column(String(100), nullable=False)
    content_hash = Column(String(64), nullable=False)  # SHA-256
    last_updated = Column(DateTime, default=datetime.utcnow)
    embedding_count = Column(Integer)  # Number of chunks embedded
```

**Migrations**:
```bash
cd backend
alembic init migrations
alembic revision --autogenerate -m "Create chat and chapter tables"
alembic upgrade head
```

**Owner**: RAGOrchestratorAgent
**Estimated Effort**: 2 days

#### 5. FastAPI Endpoints for Chat

**Endpoint**: `POST /api/chat/query`

**Request Body**:
```json
{
  "query": "How do I create a ROS 2 publisher?",
  "mode": "global",          // or "selection"
  "selected_text": null,     // Only for mode="selection"
  "user_id": "uuid-or-null"  // Null for non-logged-in users
}
```

**Response Body**:
```json
{
  "response": "To create a ROS 2 publisher, you need to...",
  "sources": [
    {
      "title": "ROS 2 Publisher Nodes",
      "url": "/docs/module-2-ros2/publisher-nodes",
      "excerpt": "...relevant excerpt from the chapter..."
    }
  ],
  "response_time_ms": 1200
}
```

**Implementation** (`backend/app/api/chat.py`):
```python
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from app.services.rag import generate_rag_response
from app.services.validation import validate_response

router = APIRouter()

class ChatRequest(BaseModel):
    query: str
    mode: str = "global"  # "global" or "selection"
    selected_text: str | None = None
    user_id: str | None = None

class ChatResponse(BaseModel):
    response: str
    sources: list[dict]
    response_time_ms: int

@router.post("/query", response_model=ChatResponse)
async def chat_query(request: ChatRequest):
    import time
    start_time = time.time()

    # Generate RAG response
    response = await generate_rag_response(
        query=request.query,
        mode=request.mode,
        selected_text=request.selected_text
    )

    # Validate response (check for hallucinations, citations)
    validated_response = validate_response(response)

    # Log to database
    log_chat_query(request, validated_response)

    response_time_ms = int((time.time() - start_time) * 1000)

    return ChatResponse(
        response=validated_response["text"],
        sources=validated_response["sources"],
        response_time_ms=response_time_ms
    )
```

**RAG Service** (`backend/app/services/rag.py`):
```python
from openai import OpenAI
from app.services.ingestion import search_similar_chunks

client = OpenAI()

async def generate_rag_response(query: str, mode: str, selected_text: str | None):
    """Generate response using RAG pattern."""

    # Step 1: Retrieve relevant chunks
    if mode == "selection" and selected_text:
        # Use selected text as context directly
        context_chunks = [{"text": selected_text, "url": "user-selected"}]
    else:
        # Semantic search for relevant chunks
        context_chunks = search_similar_chunks(query, top_k=5)

    # Step 2: Build prompt with context
    context_text = "\n\n".join([chunk["text"] for chunk in context_chunks])

    prompt = f"""You are a helpful teaching assistant for the Physical AI & Humanoid Robotics course.

Use the following context from the course to answer the student's question. Always cite sources by mentioning the chapter.

Context:
{context_text}

Student Question: {query}

Instructions:
- Answer based ONLY on the provided context
- If the context doesn't contain enough information, say "I don't have enough information about this in the current course content"
- Cite sources explicitly (e.g., "According to the ROS 2 Publisher Nodes chapter...")
- Be clear and concise
- Use code examples from the context when relevant

Answer:"""

    # Step 3: Generate response with OpenAI
    completion = client.chat.completions.create(
        model="gpt-4-turbo-preview",
        messages=[
            {"role": "system", "content": "You are a helpful teaching assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=1000
    )

    response_text = completion.choices[0].message.content

    # Step 4: Extract sources from chunks
    sources = [
        {"title": chunk.get("chapter", "Unknown"), "url": chunk.get("url", "#")}
        for chunk in context_chunks
        if chunk["url"] != "user-selected"
    ]

    return {
        "text": response_text,
        "sources": sources
    }
```

**Owner**: RAGOrchestratorAgent + AnswerValidationAgent
**Estimated Effort**: 1.5 weeks

### Agents Involved

- **RAGOrchestratorAgent**: Coordinates ingestion, retrieval, and generation
- **DocumentChunkingAgent**: Optimizes chunking strategy
- **EmbeddingAgent**: Manages embedding generation and caching
- **AnswerValidationAgent**: Validates responses for hallucinations and citation accuracy

### Exit Criteria

- [ ] Document ingestion pipeline processes all 56 chapters without errors
- [ ] Qdrant collection contains embeddings for all course content (~2,800 chunks)
- [ ] `/api/chat/query` endpoint responds within 3 seconds (p95 latency)
- [ ] Chatbot responses include source citations 100% of the time (automated test)
- [ ] Chatbot answers factual questions with >90% accuracy (eval on 100 test questions)
- [ ] Selection-based Q&A correctly constrains responses to selected text (tested)
- [ ] All API errors logged to Neon Postgres for monitoring

### Known Risks & Mitigations

**Risk**: OpenAI API rate limits during high usage
**Mitigation**: Implement request queuing, retry logic with exponential backoff, set hard rate limit (50 requests/minute)

**Risk**: Qdrant free tier storage insufficient (1GB limit)
**Mitigation**: Monitor usage, optimize embedding dimension if needed (reduce from 1536 to 512), upgrade to paid tier ($25/month)

**Risk**: Chatbot hallucinates despite RAG grounding
**Mitigation**: AnswerValidationAgent checks for hallucinations, implement user feedback loop ("Was this answer helpful?"), human review of low-confidence responses

**Risk**: Embedding costs exceed budget
**Mitigation**: Cache embeddings, only re-embed changed content (use content_hash), batch API requests

---

## Phase 5: Embedded Chat UI Integration

**Duration**: 2 weeks
**Dependencies**: Phase 3 UI complete, Phase 4 backend complete
**Risk Level**: Medium

### Objectives

1. Embed chatbot widget seamlessly into course pages
2. Implement selection-based Q&A
3. Ensure responsive design and graceful error handling

### Deliverables

#### 1. Chat UI Component

**Design**:
- Floating chat widget (bottom-right corner)
- Click to expand/collapse
- Message history preserved during session
- Loading indicator while waiting for response
- Source citations as clickable links

**Implementation** (`frontend/src/components/ChatWidget/index.tsx`):
```tsx
import React, { useState } from 'react';
import axios from 'axios';
import styles from './styles.module.css';

interface Message {
  role: 'user' | 'assistant';
  content: string;
  sources?: Array<{title: string, url: string}>;
}

export default function ChatWidget() {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const sendMessage = async () => {
    if (!input.trim()) return;

    // Add user message
    const userMessage: Message = { role: 'user', content: input };
    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      // Call backend API
      const response = await axios.post('/api/chat/query', {
        query: input,
        mode: 'global'
      });

      // Add assistant response
      const assistantMessage: Message = {
        role: 'assistant',
        content: response.data.response,
        sources: response.data.sources
      };
      setMessages(prev => [...prev, assistantMessage]);
    } catch (error) {
      // Error handling
      const errorMessage: Message = {
        role: 'assistant',
        content: 'Sorry, I encountered an error. Please try again.'
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className={styles.chatWidget}>
      {!isOpen && (
        <button onClick={() => setIsOpen(true)} className={styles.chatButton}>
          💬 Ask a Question
        </button>
      )}

      {isOpen && (
        <div className={styles.chatWindow}>
          <div className={styles.chatHeader}>
            <span>Course Assistant</span>
            <button onClick={() => setIsOpen(false)}>✕</button>
          </div>

          <div className={styles.chatMessages}>
            {messages.map((msg, idx) => (
              <div key={idx} className={styles[`message-${msg.role}`]}>
                <p>{msg.content}</p>
                {msg.sources && (
                  <div className={styles.sources}>
                    <strong>Sources:</strong>
                    {msg.sources.map((source, i) => (
                      <a key={i} href={source.url}>{source.title}</a>
                    ))}
                  </div>
                )}
              </div>
            ))}
            {isLoading && <div className={styles.loadingIndicator}>...</div>}
          </div>

          <div className={styles.chatInput}>
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
              placeholder="Ask about the course..."
            />
            <button onClick={sendMessage} disabled={isLoading}>Send</button>
          </div>
        </div>
      )}
    </div>
  );
}
```

**Integration with Docusaurus**:
- Add `<ChatWidget />` to `src/theme/Root.tsx` (global component)
- Ensure it appears on all doc pages but not on homepage

**Owner**: ChatUIAgent
**Estimated Effort**: 1 week

#### 2. Selection-Based Q&A Support

**Feature**: User highlights text in chapter → Right-click → "Ask about this" → Chatbot opens with context

**Implementation**:
```tsx
// Add event listener for text selection
useEffect(() => {
  const handleTextSelection = () => {
    const selection = window.getSelection();
    if (selection && selection.toString().length > 10) {
      // Show "Ask about this" button near selection
      showContextMenu(selection.toString());
    }
  };

  document.addEventListener('mouseup', handleTextSelection);
  return () => document.removeEventListener('mouseup', handleTextSelection);
}, []);

const askAboutSelection = async (selectedText: string) => {
  setIsOpen(true);
  setInput(`Explain: "${selectedText}"`);

  // Call API with mode="selection"
  const response = await axios.post('/api/chat/query', {
    query: input,
    mode: 'selection',
    selected_text: selectedText
  });

  // Display response
  // ...
};
```

**Owner**: ContextWindowAgent
**Estimated Effort**: 3 days

#### 3. Context-Aware Queries

**Feature**: Chatbot understands which chapter the user is viewing

**Implementation**:
- Extract chapter slug from URL (`window.location.pathname`)
- Include as metadata in API request
- Backend uses chapter context to prioritize relevant chunks

**Owner**: ChatUIAgent + ContextWindowAgent
**Estimated Effort**: 2 days

#### 4. Graceful Failure Handling

**Scenarios**:
- Backend API is down → Display "Chatbot temporarily unavailable. Try again later."
- OpenAI API rate limit hit → Display "Too many requests. Please wait a moment."
- No relevant context found → Display "I don't have enough information about this. Try rephrasing your question."
- Long response time (>10s) → Display "This is taking longer than expected..."

**Owner**: ChatUIAgent
**Estimated Effort**: 2 days

### Agents Involved

- **ChatUIAgent**: React component development, UX design
- **ContextWindowAgent**: Selection-based Q&A, chapter context detection

### Exit Criteria

- [ ] Chat widget appears on all doc pages
- [ ] Users can send messages and receive responses
- [ ] Selection-based Q&A works (highlight text → ask question → constrained response)
- [ ] Chapter context detected and included in API requests
- [ ] All error scenarios handled gracefully (tested)
- [ ] Responsive design works on mobile (tested on iPhone SE)
- [ ] Accessibility: keyboard navigation, screen reader compatible

### Known Risks & Mitigations

**Risk**: Chat widget blocks course content on small screens
**Mitigation**: Make widget collapsible, position outside main content area, reduce size on mobile

**Risk**: Selection-based Q&A doesn't work on mobile (no right-click)
**Mitigation**: Use long-press gesture or "Ask" button that appears near selection

**Risk**: Users abuse chatbot (spam requests)
**Mitigation**: Rate limiting (5 requests per minute per IP), require login for unlimited access

---

## Phase 6: Reusable Intelligence (Claude Subagents & Skills)

**Duration**: 2 weeks
**Dependencies**: Phase 2 complete (content authoring complete)
**Risk Level**: Low

### Objectives

1. Formalize Claude Code subagents used in content authoring
2. Document agent skills for reuse across project
3. Create agent invocation examples and best practices

### Deliverables

#### 1. Defined Claude Code Subagents

**Formalize 4 Agents**:
1. ConceptExplainerAgent
2. CodeExampleAgent
3. RoboticsRealityCheckAgent
4. PedagogyAgent

**Documentation** (`agents/claude/README.md`):
```markdown
# Claude Code Subagents

## ConceptExplainerAgent

**Purpose**: Generate clear, accurate explanations of robotics concepts with authoritative citations.

**Input Schema**:
- `concept_name` (string, required)
- `target_audience` (enum: beginner/intermediate/advanced, required)
- `max_word_count` (integer, optional, default: 500)
- `include_example` (boolean, optional, default: true)
- `citation_style` (enum: academic/url/inline, optional, default: inline)

**Output Schema**:
- `explanation` (string, markdown format)
- `citations` (array of strings)
- `example` (string or null)
- `confidence` (float, 0.0-1.0)
- `warnings` (array of strings)

**Example Invocation**:
\```python
from agents.claude import ConceptExplainerAgent

result = ConceptExplainerAgent.invoke({
    "concept_name": "Sim-to-Real Transfer",
    "target_audience": "intermediate",
    "max_word_count": 300,
    "include_example": True
})

print(result["explanation"])
# Output: "Sim-to-Real transfer is the process of..."
\```

**Success Criteria**:
- >85% of outputs rated "clear and accurate" by human reviewers
- Includes at least 2 authoritative citations in >95% of outputs
- Completes within 30 seconds (p95 latency)
```

(Similar docs for other 3 agents)

**Owner**: SubagentArchitectAgent
**Estimated Effort**: 3 days

#### 2. Agent Skill Contracts

**Define 5+ Skills**:

**Skill 1: ROS 2 Command Validation**
- **Input**: `{"command": "ros2 run package_name node_name"}`
- **Output**: `{"valid": true/false, "error_message": "...", "dependencies": [...]}`
- **Implementation**: Parse command syntax, check against ROS 2 docs

**Skill 2: Isaac Sim API Lookup**
- **Input**: `{"api_name": "SimulationContext.step"}`
- **Output**: `{"exists": true, "documentation_url": "...", "signature": "..."}`
- **Implementation**: Query Isaac Sim documentation

**Skill 3: Python Code Linting**
- **Input**: `{"code": "import rclpy\ndef main(): ..."}`
- **Output**: `{"lint_errors": [...], "style_score": 95}`
- **Implementation**: Run `black`, `flake8`, `mypy`

**Skill 4: Gazebo Physics Validation**
- **Input**: `{"claim": "Gazebo uses ODE physics engine by default"}`
- **Output**: `{"accurate": true, "source": "http://gazebosim.org/..."}`
- **Implementation**: Check against Gazebo documentation

**Skill 5: Markdown Citation Formatting**
- **Input**: `{"citations": ["ROS 2 Docs", "Isaac Sim Guide"], "style": "inline"}`
- **Output**: `{"formatted": "[1] ROS 2 Docs...\n[2] Isaac Sim Guide..."}`
- **Implementation**: Format according to style guide

**Documentation** (`agents/claude/skills.md`):
```markdown
# Agent Skills Registry

Skills are reusable capabilities that any agent can invoke. Each skill has a defined input/output contract.

## Skill: ROS 2 Command Validation

**Purpose**: Validate ROS 2 CLI commands for correct syntax and available packages.

**Input Schema**:
\```json
{
  "command": "string (required) - ROS 2 command to validate"
}
\```

**Output Schema**:
\```json
{
  "valid": "boolean - True if command is syntactically correct",
  "error_message": "string or null - Error description if invalid",
  "dependencies": "array of strings - Required ROS 2 packages"
}
\```

**Usage Example**:
\```python
from agents.skills import validate_ros2_command

result = validate_ros2_command({"command": "ros2 run turtlesim turtlesim_node"})
# Output: {"valid": true, "dependencies": ["turtlesim"]}
\```

**Test Cases**:
1. Valid command → `valid: true`
2. Invalid command syntax → `valid: false, error_message: "..."`
3. Non-existent package → `valid: false, dependencies: []`
```

**Owner**: SkillValidationAgent
**Estimated Effort**: 4 days

#### 3. Documentation for Reuse

**Create User Guide** (`docs/agent-guide.md`):
- How to invoke agents in content authoring workflow
- Best practices for prompt engineering
- How to add new agents/skills
- Troubleshooting common issues

**Create Developer Guide** (`agents/CONTRIBUTING.md`):
- How to implement a new agent
- How to test agent outputs
- How to register agent in registry
- Code review checklist for agent PRs

**Owner**: SubagentArchitectAgent
**Estimated Effort**: 3 days

### Agents Involved

- **SubagentArchitectAgent**: Formalizes agent architecture, creates contracts
- **SkillValidationAgent**: Tests and validates skill implementations

### Exit Criteria

- [ ] All 4 Claude Code subagents documented with input/output schemas
- [ ] 5+ agent skills defined with contracts
- [ ] Each skill has at least 5 test cases passing
- [ ] Agent invocation guide published in `docs/`
- [ ] Agent registry updated with all agents and skills
- [ ] At least 3 team members successfully invoke agents using docs (internal validation)

### Known Risks & Mitigations

**Risk**: Agents produce inconsistent outputs over time (model updates)
**Mitigation**: Pin OpenAI model versions, implement regression testing suite, maintain output samples for comparison

**Risk**: Skills become outdated (ROS 2/Isaac Sim updates)
**Mitigation**: Schedule quarterly skill audits, version skills alongside dependencies, deprecate gracefully

---

## Phase 7: Authentication & User Profiling

**Duration**: 3 weeks
**Dependencies**: Phase 1 complete (backend ready), Phase 4 complete (database available)
**Risk Level**: Medium (security critical)

### Objectives

1. Implement Better-Auth for secure authentication
2. Collect user profiles during signup
3. Store profiles securely in Neon Postgres

### Deliverables

#### 1. Better-Auth Integration

**Installation**:
```bash
cd backend
pip install better-auth[fastapi]
```

**Configuration** (`backend/app/core/auth.py`):
```python
from better_auth import BetterAuth
from better_auth.adapters.sqlalchemy import SQLAlchemyAdapter
from app.core.config import settings
from app.db.session import engine

auth = BetterAuth(
    secret=settings.AUTH_SECRET,
    base_url=settings.AUTH_URL,
    adapter=SQLAlchemyAdapter(engine),
    features={
        "email_verification": True,
        "password_reset": True,
        "session_management": True
    }
)
```

**Endpoints**:
- `POST /api/auth/signup` - Create account
- `POST /api/auth/signin` - Login
- `POST /api/auth/signout` - Logout
- `POST /api/auth/request-password-reset` - Request reset email
- `POST /api/auth/reset-password` - Set new password
- `GET /api/auth/verify-email/:token` - Verify email

**Owner**: AuthIntegrationAgent
**Estimated Effort**: 1 week

#### 2. Signup Questionnaire

**UI Flow**:
1. User enters email + password
2. Verification email sent
3. User clicks verification link
4. Redirected to profile setup page with 3 questions:
   - "What is your software experience?" (Beginner/Intermediate/Advanced)
   - "What hardware do you have access to?" (RTX GPU/Jetson Orin/Cloud Only/None)
   - "What is your robotics background?" (None/Student/Professional/Researcher)
5. Profile saved, user redirected to course homepage

**Frontend** (`frontend/src/components/ProfileSetup/index.tsx`):
```tsx
import React, { useState } from 'react';
import axios from 'axios';

export default function ProfileSetup() {
  const [profile, setProfile] = useState({
    software_experience: '',
    hardware_access: '',
    robotics_background: ''
  });

  const handleSubmit = async () => {
    await axios.post('/api/users/profile', profile);
    window.location.href = '/docs/intro';
  };

  return (
    <div className="profile-setup">
      <h2>Complete Your Profile</h2>

      <label>What is your software experience?</label>
      <select onChange={(e) => setProfile({...profile, software_experience: e.target.value})}>
        <option value="">Select...</option>
        <option value="beginner">Beginner</option>
        <option value="intermediate">Intermediate</option>
        <option value="advanced">Advanced</option>
      </select>

      <label>What hardware do you have access to?</label>
      <select onChange={(e) => setProfile({...profile, hardware_access: e.target.value})}>
        <option value="">Select...</option>
        <option value="rtx_gpu">RTX GPU</option>
        <option value="jetson_orin">Jetson Orin</option>
        <option value="cloud_only">Cloud Only</option>
        <option value="none">None</option>
      </select>

      <label>What is your robotics background?</label>
      <select onChange={(e) => setProfile({...profile, robotics_background: e.target.value})}>
        <option value="">Select...</option>
        <option value="none">None</option>
        <option value="student">Student</option>
        <option value="professional">Professional</option>
        <option value="researcher">Researcher</option>
      </select>

      <button onClick={handleSubmit}>Continue to Course</button>
    </div>
  );
}
```

**Owner**: AuthIntegrationAgent
**Estimated Effort**: 4 days

#### 3. Secure User Profile Storage

**Database Schema** (already defined in Phase 4):
```sql
CREATE TABLE users (
  user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  email_verified BOOLEAN DEFAULT FALSE,
  software_experience VARCHAR(20),
  hardware_access VARCHAR(20),
  robotics_background VARCHAR(20),
  created_at TIMESTAMP DEFAULT NOW(),
  last_login TIMESTAMP
);
```

**API Endpoint** (`backend/app/api/users.py`):
```python
@router.post("/profile")
async def save_profile(
    profile: UserProfile,
    current_user: User = Depends(get_current_user)
):
    # Update user profile
    db.query(User).filter(User.user_id == current_user.user_id).update({
        "software_experience": profile.software_experience,
        "hardware_access": profile.hardware_access,
        "robotics_background": profile.robotics_background
    })
    db.commit()

    return {"status": "success"}
```

**Owner**: UserProfileAgent
**Estimated Effort**: 3 days

#### 4. Integration with Chatbot

**UserProfileAgent**: Interpret user profile into personalization parameters

**Implementation** (`backend/app/services/personalization.py`):
```python
def get_personalization_parameters(user_profile: dict) -> dict:
    """Convert user profile to chatbot personalization parameters."""

    params = {
        "skip_python_basics": False,
        "skip_programming_concepts": False,
        "provide_detailed_comments": True,
        "can_run_gpu_examples": False,
        "prioritize_simulation": True,
        "use_industry_terminology": False
    }

    # Software experience
    if user_profile["software_experience"] == "advanced":
        params["skip_python_basics"] = True
        params["skip_programming_concepts"] = True
        params["provide_detailed_comments"] = False
    elif user_profile["software_experience"] == "beginner":
        params["provide_detailed_comments"] = True

    # Hardware access
    if user_profile["hardware_access"] in ["rtx_gpu", "jetson_orin"]:
        params["can_run_gpu_examples"] = True
        params["prioritize_simulation"] = False

    # Robotics background
    if user_profile["robotics_background"] in ["professional", "researcher"]:
        params["use_industry_terminology"] = True

    return params
```

**Modify RAG Service** to use personalization parameters:
```python
async def generate_rag_response(query: str, user_id: str | None):
    # Get user profile if logged in
    if user_id:
        user_profile = get_user_profile(user_id)
        params = get_personalization_parameters(user_profile)
    else:
        params = get_default_parameters()

    # Include params in prompt
    prompt = f"""You are a helpful teaching assistant.

User Profile: {params}

{context}

Question: {query}

Adjust your response based on the user profile. For example:
- If skip_python_basics=true, assume Python proficiency
- If can_run_gpu_examples=true, include GPU-accelerated examples
- If use_industry_terminology=true, use professional terms

Answer:"""

    # Generate response...
```

**Owner**: PersonalizationAgent + UserProfileAgent
**Estimated Effort**: 1 week

### Agents Involved

- **AuthIntegrationAgent**: Better-Auth setup, authentication flows
- **UserProfileAgent**: Profile interpretation, personalization parameters

### Exit Criteria

- [ ] Users can signup with email/password
- [ ] Email verification works (emails sent and links functional)
- [ ] Users can signin and signout
- [ ] Password reset flow works (tested end-to-end)
- [ ] Profile setup page collects all 3 fields
- [ ] Profiles stored securely in Neon Postgres
- [ ] Chatbot uses user profile to personalize responses (tested with 3 sample profiles)
- [ ] Security audit completed (OWASP Top 10 compliance)

### Known Risks & Mitigations

**Risk**: Email deliverability issues (verification emails land in spam)
**Mitigation**: Configure SPF/DKIM/DMARC records, use reputable email service (Resend), test with multiple email providers

**Risk**: Password reset vulnerability (token reuse, expiration)
**Mitigation**: Use Better-Auth's built-in security features, audit implementation, set token expiration to 1 hour

**Risk**: User profiles too simplistic (not enough personalization)
**Mitigation**: Start with 3 fields for MVP, add more fields in future iterations based on user feedback

---

## Phase 8: Chapter-Level Personalization

**Duration**: 2 weeks
**Dependencies**: Phase 7 complete (authentication), Phase 2 complete (content)
**Risk Level**: Low

### Objectives

1. Allow logged-in users to customize individual chapters
2. Override global profile settings for specific chapters
3. Persist preferences across sessions

### Deliverables

#### 1. Personalization UI Controls

**"Personalize Chapter" Button**: Add to every chapter page

**Modal UI**:
```tsx
import React, { useState } from 'react';
import Modal from '@theme/Modal';

export default function PersonalizeChapterButton({ chapterSlug }) {
  const [isOpen, setIsOpen] = useState(false);
  const [preferences, setPreferences] = useState({
    depth: 'balanced',
    example_focus: 'balanced',
    assumptions: 'balanced'
  });

  const handleSave = async () => {
    await axios.post(`/api/chapters/${chapterSlug}/preferences`, preferences);
    setIsOpen(false);
    alert('Chapter personalization saved!');
  };

  return (
    <>
      <button onClick={() => setIsOpen(true)}>⚙️ Personalize Chapter</button>

      <Modal isOpen={isOpen} onClose={() => setIsOpen(false)}>
        <h2>Personalize This Chapter</h2>

        <label>Depth</label>
        <select value={preferences.depth} onChange={(e) => setPreferences({...preferences, depth: e.target.value})}>
          <option value="overview">Overview (high-level)</option>
          <option value="balanced">Balanced</option>
          <option value="deep">Deep (technical details)</option>
        </select>

        <label>Example Focus</label>
        <select value={preferences.example_focus} onChange={(e) => setPreferences({...preferences, example_focus: e.target.value})}>
          <option value="software">Software-focused</option>
          <option value="balanced">Balanced</option>
          <option value="hardware">Hardware-focused</option>
        </select>

        <label>Assumptions</label>
        <select value={preferences.assumptions} onChange={(e) => setPreferences({...preferences, assumptions: e.target.value})}>
          <option value="beginner">Beginner-friendly</option>
          <option value="balanced">Balanced</option>
          <option value="advanced">Assumes prior knowledge</option>
        </select>

        <button onClick={handleSave}>Save</button>
        <button onClick={() => setIsOpen(false)}>Cancel</button>
      </Modal>
    </>
  );
}
```

**Owner**: ChapterAdaptationAgent
**Estimated Effort**: 4 days

#### 2. Chapter Content Adaptation Logic

**Backend** (`backend/app/services/chapter_personalization.py`):
```python
def apply_chapter_personalization(base_response: str, preferences: dict) -> str:
    """Adapt chatbot response based on chapter-specific preferences."""

    # Depth adjustments
    if preferences["depth"] == "overview":
        # Summarize, remove technical details
        pass
    elif preferences["depth"] == "deep":
        # Add edge cases, advanced features
        pass

    # Example focus
    if preferences["example_focus"] == "software":
        # Prioritize simulation/cloud examples
        pass
    elif preferences["example_focus"] == "hardware":
        # Prioritize physical deployment examples
        pass

    # Assumptions
    if preferences["assumptions"] == "beginner":
        # Include prerequisite explanations
        pass
    elif preferences["assumptions"] == "advanced":
        # Skip prerequisites
        pass

    return adapted_response
```

**Integration with RAG**:
- Detect chapter context from URL or query
- Retrieve chapter preferences from database
- Apply preferences before generating response

**Owner**: PersonalizationAgent
**Estimated Effort**: 5 days

#### 3. Real-Time Rendering Updates

**Not required for MVP**: Personalization affects chatbot responses only, not the static chapter content itself (would require dynamic rendering or client-side content switching, out of scope).

**Future Enhancement**: Generate multiple versions of each chapter (overview/balanced/deep) and switch client-side based on preferences.

### Agents Involved

- **ChapterAdaptationAgent**: UI components, preference management
- **PersonalizationAgent**: Adaptation logic, parameter application
- **UserContextAgent**: Chapter context detection

### Exit Criteria

- [ ] "Personalize Chapter" button appears on all chapters for logged-in users
- [ ] Modal UI allows setting depth, focus, assumptions
- [ ] Preferences saved to database (ChapterPreferences table)
- [ ] Chatbot responses reflect chapter preferences (tested with 3 chapters)
- [ ] Visual indicator shows which chapters have custom preferences
- [ ] Preferences persist across sessions (tested)

### Known Risks & Mitigations

**Risk**: Chatbot responses don't noticeably differ based on preferences
**Mitigation**: Implement clear adaptation logic with measurable differences, A/B test with users, gather feedback

**Risk**: Users set extreme preferences and lose learning coherence
**Mitigation**: Warn when >10 chapters set to "overview" or "deep", suggest balanced approach

---

## Phase 9: Urdu Translation Feature

**Duration**: 2 weeks
**Dependencies**: Phase 8 complete (authentication in place)
**Risk Level**: Medium (translation quality)

### Objectives

1. Enable chapter-level Urdu translation
2. Preserve technical accuracy with robotics glossary
3. Minimize API costs through caching

### Deliverables

#### 1. Translation Toggle

**"Translate to Urdu" Button**: Add to every chapter page

**Implementation**:
```tsx
export default function TranslateButton({ chapterSlug }) {
  const [isTranslating, setIsTranslating] = useState(false);
  const [translatedContent, setTranslatedContent] = useState(null);

  const handleTranslate = async () => {
    setIsTranslating(true);

    const response = await axios.post(`/api/chapters/${chapterSlug}/translate`, {
      target_language: 'ur'  // Urdu
    });

    setTranslatedContent(response.data.translated_content);
    setIsTranslating(false);
  };

  return translatedContent ? (
    <div>
      <button onClick={() => setTranslatedContent(null)}>View in English</button>
      <div dangerouslySetInnerHTML={{ __html: translatedContent }} />
    </div>
  ) : (
    <button onClick={handleTranslate} disabled={isTranslating}>
      {isTranslating ? 'Translating...' : 'Translate to Urdu'}
    </button>
  );
}
```

**Owner**: UrduTranslationAgent
**Estimated Effort**: 3 days

#### 2. Meaning-Preserving Urdu Content

**Translation Service** (`backend/app/services/translation.py`):
```python
import deepl  # or use Google Cloud Translation

translator = deepl.Translator(settings.DEEPL_API_KEY)

def translate_chapter_to_urdu(chapter_content: str, glossary: dict) -> str:
    """Translate chapter with technical term preservation."""

    # Step 1: Extract code blocks (don't translate)
    code_blocks, content_without_code = extract_code_blocks(chapter_content)

    # Step 2: Replace technical terms with placeholders
    for term, urdu_equivalent in glossary.items():
        content_without_code = content_without_code.replace(term, f"[[{term}]]")

    # Step 3: Translate with DeepL
    translated = translator.translate_text(
        content_without_code,
        target_lang="UR",
        formality="default"
    ).text

    # Step 4: Restore technical terms
    for term, urdu_equivalent in glossary.items():
        translated = translated.replace(f"[[{term}]]", urdu_equivalent or term)

    # Step 5: Re-insert code blocks
    translated_with_code = reinsert_code_blocks(translated, code_blocks)

    return translated_with_code
```

**Owner**: UrduTranslationAgent
**Estimated Effort**: 5 days

#### 3. Technical Terminology Validation

**Robotics Glossary** (`backend/data/robotics_glossary.json`):
```json
{
  "ROS 2": "ROS 2",  // Keep in English
  "publisher": "پبلشر",  // Transliteration
  "subscriber": "سبسکرائبر",
  "node": "نوڈ",
  "topic": "ٹاپک",
  "URDF": "URDF",  // Keep acronyms
  "Gazebo": "Gazebo",
  "Isaac Sim": "Isaac Sim",
  "reinforcement learning": "تقویتی سیکھنا"
}
```

**Validation**: TechnicalLanguageValidatorAgent checks that:
- All robotics terms use approved glossary translations
- Acronyms remain in English
- Code examples remain untranslated

**Owner**: TechnicalLanguageValidatorAgent
**Estimated Effort**: 4 days

### Agents Involved

- **UrduTranslationAgent**: Translation API integration, caching
- **TechnicalLanguageValidatorAgent**: Glossary compliance, quality checks

### Exit Criteria

- [ ] "Translate to Urdu" button on all chapters
- [ ] Translation completes within 30 seconds for average chapter
- [ ] Technical terms preserved per glossary (100% compliance)
- [ ] Code snippets remain untranslated (validated)
- [ ] Translations cached in database (cache hit rate >80% after first month)
- [ ] "View in English" switches back instantly
- [ ] Translation costs <$50/month (monitored)

### Known Risks & Mitigations

**Risk**: DeepL doesn't support Urdu well
**Mitigation**: Use Google Cloud Translation as primary, test quality with bilingual expert, allow user feedback

**Risk**: Translation API costs exceed budget
**Mitigation**: Aggressive caching (store in TranslationCache table), batch translations, set hard spending cap

**Risk**: Glossary insufficient (missing terms)
**Mitigation**: Log untranslated terms, expand glossary iteratively, allow admin to add terms via UI

---

## Phase 10: QA, Validation & Compliance Review

**Duration**: 2 weeks
**Dependencies**: All prior phases complete (Phases 0-9)
**Risk Level**: Low

### Objectives

1. Ensure all specifications are met
2. Validate performance benchmarks
3. Audit agent behavior for hallucinations

### Deliverables

#### 1. Spec Compliance Checklist

**Process**: Go through each feature spec's "Acceptance Checklist" section and validate

**Tool**: Automated checklist generator from spec files

**Example Checks**:
- [ ] All 56 chapters authored (count files in `frontend/docs/`)
- [ ] All code examples pass execution tests (run test suite)
- [ ] Chatbot response time <3s (run performance tests)
- [ ] All technical claims verified by RealityCheckAgent (check audit logs)
- [ ] Authentication flows work (manual testing)
- [ ] Translation costs within budget (check billing)

**Owner**: QAValidationAgent + SpecComplianceAgent
**Estimated Effort**: 1 week

#### 2. Performance Benchmarks

**Tests**:
- Page load time: <2s (Lighthouse)
- Chatbot response time: <3s (p95)
- Chapter preference retrieval: <50ms
- Translation cache hit rate: >80%

**Tools**: Lighthouse CI, k6 load testing, custom performance monitoring

**Owner**: QAValidationAgent
**Estimated Effort**: 3 days

#### 3. Agent Behavior Audits

**Tests**:
- RealityCheckAgent: Test with 50 known-incorrect claims → >95% detection rate
- ConceptExplainerAgent: Human review of 50 explanations → >85% rated "clear and accurate"
- CodeExampleAgent: Run 100 generated code examples → >90% execute without errors

**Owner**: QAValidationAgent
**Estimated Effort**: 4 days

#### 4. Hallucination Testing for Chatbot

**Process**:
- Create 100 test questions (mix of in-scope and out-of-scope)
- Chatbot must NOT hallucinate for out-of-scope questions
- Must respond "I don't have enough information..." when context insufficient

**Owner**: QAValidationAgent
**Estimated Effort**: 2 days

### Agents Involved

- **QAValidationAgent**: Runs all tests, generates reports
- **SpecComplianceAgent**: Validates against spec requirements

### Exit Criteria

- [ ] All acceptance criteria met (200+ checkpoints across 5 feature specs)
- [ ] Performance benchmarks achieved (page load, chatbot response, etc.)
- [ ] Agent audits pass (detection rates, accuracy, execution success)
- [ ] Zero hallucinations detected in chatbot testing
- [ ] Security audit completed (OWASP Top 10 compliance)

### Known Risks & Mitigations

**Risk**: Some acceptance criteria fail
**Mitigation**: Prioritize P1 criteria, document P2/P3 failures as known issues for future iterations

**Risk**: Performance benchmarks not met
**Mitigation**: Profile and optimize slow endpoints, upgrade infrastructure if needed (Neon/Qdrant paid tiers)

---

## Phase 11: Final Deployment & Release

**Duration**: 1 week
**Dependencies**: Phase 10 complete
**Risk Level**: Low

### Objectives

1. Deploy production-ready system
2. Publish final documentation
3. Create release notes

### Deliverables

#### 1. GitHub Pages Live Site

**Deployment**:
- Push to `main` branch triggers GitHub Actions
- Docusaurus build runs
- Deploys to `gh-pages` branch
- Site live at `https://yourusername.github.io/hackathon-1/`

**Verification**:
- All 56 chapters accessible
- Search works
- Dark mode works
- Mobile responsive

**Owner**: DeploymentAgent
**Estimated Effort**: 1 day

#### 2. Production API Endpoints

**Deployment**:
- Deploy FastAPI backend to cloud provider (Render, Fly.io, Railway)
- Configure environment variables
- Enable HTTPS
- Set up monitoring (Sentry for errors, Prometheus for metrics)

**Endpoints Live**:
- `/api/health` → 200 OK
- `/api/chat/query` → Functional
- `/api/auth/*` → Functional
- `/api/chapters/*` → Functional

**Owner**: DeploymentAgent
**Estimated Effort**: 2 days

#### 3. Final Documentation

**Documents**:
- `README.md`: Project overview, features, tech stack
- `docs/architecture.md`: System architecture diagram
- `docs/dev-setup.md`: Developer setup guide
- `docs/deployment.md`: Deployment guide
- `docs/agent-guide.md`: How to use AI agents
- `CHANGELOG.md`: All changes from v0.1.0 to v1.0.0

**Owner**: ReleaseManagerAgent
**Estimated Effort**: 2 days

#### 4. Release Notes

**Version**: v1.0.0
**Release Date**: [TBD]

**Highlights**:
- 300-point platform complete (100 base + 200 bonus)
- 56 chapters across 7 modules
- RAG chatbot with source citations
- User authentication and personalization
- Chapter-level customization
- Urdu translation

**Known Issues**: [List any P2/P3 acceptance criteria not yet met]

**Owner**: ReleaseManagerAgent
**Estimated Effort**: 1 day

### Agents Involved

- **DeploymentAgent**: Manages deployment pipelines
- **ReleaseManagerAgent**: Coordinates release process, documentation

### Exit Criteria

- [ ] Course website live on GitHub Pages
- [ ] Backend API deployed and functional
- [ ] All documentation complete
- [ ] Release notes published
- [ ] Announcement sent to stakeholders

---

## Summary: Phase Timeline & Effort

| Phase | Duration | Effort (person-weeks) | Dependencies |
|-------|----------|----------------------|--------------|
| 0. Governance & Foundation | 1 week | 1 | None |
| 1. Repository & Infrastructure | 2 weeks | 2 | Phase 0 |
| 2. Core Content Authoring | 8-10 weeks | 8-10 | Phase 1 |
| 3. Robotics-Themed UI | 3 weeks | 3 | Phase 1, partial Phase 2 |
| 4. RAG Chatbot Backend | 4 weeks | 4 | Phase 2, Phase 1 |
| 5. Embedded Chat UI | 2 weeks | 2 | Phase 3, Phase 4 |
| 6. Reusable Intelligence | 2 weeks | 2 | Phase 2 |
| 7. Authentication & Profiling | 3 weeks | 3 | Phase 1, Phase 4 |
| 8. Chapter Personalization | 2 weeks | 2 | Phase 7, Phase 2 |
| 9. Urdu Translation | 2 weeks | 2 | Phase 8 |
| 10. QA & Validation | 2 weeks | 2 | Phases 0-9 |
| 11. Final Deployment | 1 week | 1 | Phase 10 |

**Total**: 20-26 weeks (4.5-6 months)
**Total Effort**: 32-38 person-weeks

**With 2-3 developers**: 16-19 weeks (4-5 months) with parallel work

---

## Next Steps

1. **Stakeholder Approval**: Review and approve this plan
2. **Phase 0 Kickoff**: Finalize constitution and agent registry
3. **Phase 1 Execution**: Set up infrastructure (Week 1-2)
4. **Phase 2-3 Parallel**: Begin content authoring and UI development (Week 3-12)
5. **Monthly Reviews**: Track progress against plan, adjust as needed

---

**This implementation plan is now ready for conversion to `/sp.tasks` for detailed task breakdown and execution.**
