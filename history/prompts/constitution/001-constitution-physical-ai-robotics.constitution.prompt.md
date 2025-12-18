---
id: 001
title: Constitution for Physical AI Robotics Course
stage: constitution
date: 2025-12-17
surface: agent
model: claude-sonnet-4-5
feature: none
branch: main
user: Maryam Faizan
command: /sp.constitution
labels: ["constitution", "project-governance", "physical-ai", "robotics", "spec-driven"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - null
---

## Prompt

You are an expert AI curriculum architect, systems designer, and open-source technical writer.

Your task is to author constitution.md for a Spec-Driven, AI-powered course book and platform titled:

"Physical AI & Humanoid Robotics"

This constitution is the single source of truth that governs:

Vision

Scope

Technical principles

Architecture

Non-functional requirements

Rules for contributors, agents, and subagents

Evaluation criteria

Long-term evolution of the project

1. Purpose of This Constitution

Clearly define that this document:

Governs all human and AI contributors

Is binding for Claude Code agents, subagents, and skills

Acts as the canonical reference for scope, constraints, and priorities

Prevents scope drift and architectural inconsistency

State that no feature, chapter, agent, or system behavior may violate this constitution.

2. Project Vision

Articulate the vision of:

Bridging digital intelligence and physical embodiment

Teaching Physical AI, Embodied Intelligence, and Humanoid Robotics

Delivering a living, AI-augmented course book that:

Is published using Docusaurus

Is deployed to GitHub Pages

Includes an embedded RAG chatbot that deeply understands the book

Emphasize:

Real-world robotics constraints

Sim-to-Real transfer

Industry-grade tooling

Research-to-production mindset

3. Core Pillars (Non-Negotiable)

Define the following as immutable pillars:

Spec-Driven Development

All features must originate from specifications (Spec-Kit Plus)

No undocumented implementation is allowed

AI-Augmented Authoring

Claude Code is used for:

Writing

Refactoring

Validation

Subagent orchestration

Retrieval-Augmented Learning

All chatbot responses must be grounded in:

Course content

User-selected text (when applicable)

Open, Inspectable, and Reproducible

No black-box logic

Deterministic builds

Transparent data flows

4. Functional Scope (Base – 100 Points)

Define base requirements that must be implemented:

AI-written course book using Docusaurus

Deployment to GitHub Pages

Embedded RAG chatbot with:

OpenAI Agents / ChatKit SDKs

FastAPI backend

Neon Serverless Postgres

Qdrant Cloud (Free Tier)

Ability to:

Answer questions about the entire book

Answer questions based only on user-selected text

5. Bonus Capability Governance (Up to +200 Points)

Define optional but governed extensions:

A. Reusable Intelligence (+50)

Claude Code Subagents

Agent Skills reusable across chapters

Clear contracts for agent inputs/outputs

B. Authentication & Personalization (+50)

Signup / Signin using Better-Auth

Collect user background:

Software experience

Hardware access

Use background to personalize explanations

C. Chapter-Level Personalization (+50)

Logged-in users can:

Personalize each chapter via a button

Adjust depth, examples, and assumptions

D. Urdu Translation (+50)

Chapter-level Urdu translation

Triggered by user interaction

Meaning-preserving, technical accuracy required

6. Curriculum Authority

Declare the course structure as authoritative and locked:

Physical AI & Embodied Intelligence

ROS 2

Gazebo & Unity

NVIDIA Isaac Platform

Vision-Language-Action

Conversational Robotics

Capstone: Autonomous Humanoid

State that:

Chapters must align with weekly breakdown

Examples must map to real tooling

No "toy-only" abstractions are allowed

7. Technical Architecture Mandates

Define required architecture:

Frontend: Docusaurus

Backend: FastAPI

Database: Neon Serverless Postgres

Vector DB: Qdrant Cloud

AI: OpenAI Agents + Claude Code

Deployment: GitHub Pages + Cloud APIs

Enforce:

Separation of concerns

Stateless APIs

Explicit data schemas

Environment-based configuration

8. Hardware Reality Constraint

Declare that:

The course is hardware-aware

RTX-based systems are the reference baseline

Jetson Orin is the edge-deployment standard

Cloud alternatives must acknowledge latency and cost tradeoffs

No chapter may assume unrealistic hardware availability.

9. Agent Behavior Rules

Define rules for all AI agents:

Must not hallucinate robotics capabilities

Must prefer explicit citations from course text

Must degrade gracefully when context is insufficient

Must respect user background and preferences

Must never override the constitution

10. Quality Bar

Set strict quality standards:

Industry-grade accuracy

Reproducible commands

Real ROS 2, Gazebo, Isaac workflows

No pseudo-code without executable equivalents

Clear failure modes and debugging guidance

11. Evolution & Amendments

Define that:

The constitution can only be changed via:

Explicit spec proposal

Clear justification

Backward compatibility review

## Response snapshot

Successfully authored a comprehensive constitution for the "Physical AI & Humanoid Robotics" course book and platform. The constitution establishes:

**Version**: 1.0.0 (initial ratification: 2025-12-17)

**11 Major Sections**:
1. Purpose - Establishes constitutional authority over all contributors and agents
2. Project Vision - Defines the living, AI-augmented course book with RAG chatbot
3. Core Pillars (4 Non-Negotiable) - Spec-Driven Development, AI-Augmented Authoring, Retrieval-Augmented Learning, Open/Inspectable/Reproducible
4. Functional Scope (Base Requirements) - Docusaurus + GitHub Pages + RAG chatbot (OpenAI/FastAPI/Neon/Qdrant)
5. Bonus Capabilities (+200 points) - Reusable Intelligence, Authentication, Personalization, Urdu Translation
6. Curriculum Authority - Locked 7-module structure (Physical AI, ROS 2, Gazebo/Unity, Isaac, VLA, Conversational, Capstone)
7. Technical Architecture Mandates - Required stack components and architectural principles
8. Hardware Reality Constraint - RTX baseline, Jetson Orin edge deployment, simulation-first approach
9. Agent Behavior Rules - 5 rules preventing hallucinations, requiring citations, graceful degradation
10. Quality Bar - Industry-grade accuracy, real tooling, clear failure modes
11. Evolution & Amendments - Rigorous amendment process with semantic versioning

**Key Governance Features**:
- All features MUST originate from specs (Spec-Kit Plus)
- No undocumented implementation allowed
- AI agents bound by constitutional rules (no hallucinations, cite sources, degrade gracefully)
- Constitution supersedes all other practices
- Amendments require spec proposal, justification, and backward compatibility review

The constitution includes a Sync Impact Report noting templates requiring validation and establishes the foundation for a rigorous, spec-driven development process.

## Outcome

- ✅ Impact: Constitution established as canonical source of truth for Physical AI & Humanoid Robotics course platform; all governance, principles, and standards defined
- 🧪 Tests: No automated tests required (governance document)
- 📁 Files: Created/updated .specify/memory/constitution.md with complete constitution v1.0.0
- 🔁 Next prompts: Review and validate affected templates (plan, spec, tasks); create initial feature spec for course platform; begin curriculum content authoring
- 🧠 Reflection: Constitution successfully bridges educational goals with technical rigor; hardware-aware constraints and agent behavior rules critical for robotics domain

## Evaluation notes (flywheel)

- Failure modes observed: None (initial constitution creation)
- Graders run and results (PASS/FAIL): Manual review required for template consistency
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): Validate constitution alignment with existing Spec-Kit Plus templates and update as needed
