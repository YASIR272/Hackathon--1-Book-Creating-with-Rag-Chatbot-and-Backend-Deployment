<!--
Sync Impact Report:
- Version change: N/A → 1.0.0
- Added principles: Spec-First, AI-Native Development; Grounded, Non-Hallucinatory Content; Reproducible and Deployable Outputs; Developer-Focused Clarity; Secure Handling of Secrets; RAG-First Architecture
- Added sections: Technical Standards and Constraints; Development Workflow
- Templates requiring updates: ⚠ pending (.specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md)
- Follow-up TODOs: None
-->
# AI-Native Book Creation with Embedded RAG Chatbot Constitution

## Core Principles

### Spec-First, AI-Native Development
All development starts with comprehensive specifications using Claude Code and Spec-Kit Plus. AI-native workflows are prioritized to accelerate development while maintaining quality and clarity.

### Grounded, Non-Hallucinatory Content
All content must be factually accurate and grounded in the source material. No hallucinations or fabricated information is acceptable in the generated book content.

### Reproducible and Deployable Outputs
All code examples and processes must be reproducible and deployable. Every feature should work as documented with clear deployment instructions.

### Developer-Focused Clarity
All content and code must prioritize developer understanding. Clear explanations, runnable examples, and comprehensive documentation are mandatory.

### Secure Handling of Secrets
All secrets and sensitive information must be handled securely using proper environment variables and secure storage practices. No hardcoding of credentials.

### RAG-First Architecture
All chatbot interactions must be grounded in retrieved content from the book. Default answers use full indexed book content, selected-text mode answers from user-selected text, and respond with 'information not found' when context is missing.

## Technical Standards and Constraints
Authoring: Claude Code + Spec-Kit Plus workflows; Book framework: Docusaurus (MDX); Deployment: GitHub Pages; Chatbot stack: FastAPI backend, OpenAI Agents/ChatKit SDKs, Qdrant Cloud (Free Tier), Neon Serverless Postgres; No paid services beyond free tiers.

## Development Workflow
Spec-first approach using Spec-Kit Plus; All features must have runnable, documented code examples; Compliance with RAG rules for chatbot functionality; Regular testing and validation of all examples.

## Governance
Constitution supersedes all other practices; All development must follow spec-first approach; Amendments require documentation and approval; All PRs/reviews must verify compliance with RAG rules and security practices.

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28