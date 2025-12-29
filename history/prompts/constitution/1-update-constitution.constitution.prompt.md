---
id: 1
title: Update Constitution
stage: constitution
date: 2025-12-28
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: main
user: Claude Code User
command: /sp.constitution
labels: [constitution, spec-first, ai-native]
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

```text
/sp.constitution

Project:
AI-Native Book Creation with Embedded RAG Chatbot

Purpose:
Create a technical book using Claude Code and Spec-Kit Plus, published with Docusaurus and deployed to GitHub Pages, with an embedded RAG chatbot for book-grounded Q&A.

Core Principles:
- Spec-first, AI-native development
- Grounded, non-hallucinatory content
- Reproducible and deployable outputs
- Developer-focused clarity

Standards:
- Authoring: Claude Code + Spec-Kit Plus workflows
- Book framework: Docusaurus (MDX)
- Deployment: GitHub Pages
- Chatbot stack:
  - FastAPI backend
  - OpenAI Agents / ChatKit SDKs
  - Qdrant Cloud (Free Tier)
  - Neon Serverless Postgres

RAG Rules:
- Default answers use full indexed book content
- Selected-text mode answers strictly from user-selected text
- If context is missing, respond with "information not found"

Constraints:
- One unified technical book
- Runnable, documented code examples
- No paid services beyond free tiers
- Secure handling of secrets

Success Criteria:
- Bo
```

## Response snapshot

Updated the project constitution with the specified principles and constraints for the AI-Native Book Creation with Embedded RAG Chatbot project. Created a comprehensive constitution document with six core principles, technical standards, development workflow, and governance rules.

## Outcome

- ✅ Impact: Updated project constitution with 6 core principles and governance structure
- 🧪 Tests: No tests required for constitution update
- 📁 Files: Updated .specify/memory/constitution.md with new principles
- 🔁 Next prompts: Continue with spec creation using /sp.spec
- 🧠 Reflection: Constitution now properly reflects the project requirements and constraints

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A