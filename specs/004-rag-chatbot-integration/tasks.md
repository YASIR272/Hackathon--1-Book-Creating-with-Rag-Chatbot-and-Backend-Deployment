---
description: "Task list for RAG Chatbot Integration feature implementation"
---

# Tasks: RAG Chatbot Integration

**Input**: Design documents from `/specs/004-rag-chatbot-integration/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create backend directory structure per implementation plan
- [X] T002 Create frontend_book directory structure per implementation plan
- [X] T003 [P] Initialize Python project with FastAPI dependencies in backend/requirements.txt
- [ ] T004 [P] Initialize Docusaurus project with React dependencies in frontend_book/package.json
- [ ] T005 [P] Configure linting and formatting tools for Python (backend/.flake8, backend/.prettierrc)
- [X] T006 Create .env.example file with required environment variables

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T007 Setup OpenRouter API client in backend/src/config/settings.py
- [X] T008 [P] Configure Qdrant Cloud connection in backend/src/config/settings.py
- [X] T009 [P] Setup Qwen embedding model configuration in backend/src/config/settings.py
- [X] T010 Create ChatQuery model in backend/src/models/query.py
- [X] T011 Create RetrievedContext model in backend/src/models/query.py
- [X] T012 Create GeneratedResponse model in backend/src/models/query.py
- [X] T013 Create DocumentEmbedding model in backend/src/models/document.py
- [X] T014 Setup FastAPI app structure in backend/src/api/main.py
- [X] T015 Configure CORS middleware for Docusaurus frontend integration

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - General Book Question Answering (Priority: P1) 🎯 MVP

**Goal**: Enable users to ask general questions about book content through a chatbot interface and receive answers based on book content within 10 seconds

**Independent Test**: Can be fully tested by asking various questions about book content and verifying that the chatbot provides accurate, contextually relevant answers based on the book's information.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T016 [P] [US1] Contract test for POST /api/v1/chat/query in backend/tests/contract/test_chat_api.py
- [X] T017 [P] [US1] Integration test for general book query in backend/tests/integration/test_rag_flow.py

### Implementation for User Story 1

- [X] T018 [P] [US1] Implement Qwen embedding generator in backend/src/services/embedding.py
- [X] T019 [P] [US1] Implement Qdrant similarity search in backend/src/services/retrieval.py
- [X] T020 [US1] Build a retrieval-augmented agent in backend/src/services/rag_agent.py
- [X] T021 [US1] Create FastAPI /chat endpoint in backend/src/api/v1/chat.py
- [X] T022 [US1] Create FastAPI /health endpoint in backend/src/api/v1/health.py
- [X] T023 [US1] Implement document loader to populate Qdrant in backend/src/services/document_loader.py
- [X] T024 [US1] Add error handling for general queries in backend/src/services/rag_agent.py
- [X] T025 [US1] Validate full RAG flow with real book content in backend/tests/integration/test_rag_flow.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Contextual Answering from Selected Text (Priority: P2)

**Goal**: Enable users to select specific text on any book page and ask questions about only that selected text, receiving responses exclusively from the selected text context

**Independent Test**: Can be fully tested by selecting text on a page, asking a question about that text, and verifying that the answer is strictly based on the selected content rather than the entire book.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T026 [P] [US2] Contract test for selected text query in backend/tests/contract/test_chat_api.py
- [X] T027 [P] [US2] Integration test for selected text query in backend/tests/integration/test_selected_text.py

### Implementation for User Story 2

- [X] T028 [P] [US2] Implement selected text handling in backend/src/services/rag_agent.py
- [X] T029 [US2] Modify retrieval service to filter by selected text context in backend/src/services/retrieval.py
- [X] T030 [US2] Update chat endpoint to handle selected text mode in backend/src/api/v1/chat.py
- [X] T031 [US2] Add frontend component to capture selected text in frontend_book/src/components/Chatbot/ChatInput.tsx
- [X] T032 [US2] Pass selected text + user query to backend in frontend_book/src/components/Chatbot/Chatbot.tsx
- [X] T033 [US2] Update UI to indicate selected text mode in frontend_book/src/components/Chatbot/Chatbot.tsx
- [X] T034 [US2] Add validation for selected text queries in backend/src/services/rag_agent.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Persistent Chat Interface (Priority: P3)

**Goal**: Ensure the chatbot is consistently available and functional on every page of the Docusaurus book, providing access to help regardless of where the user is in the documentation

**Independent Test**: Can be fully tested by navigating to different pages of the book and verifying that the chat interface is consistently present and functional.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T035 [P] [US3] Integration test for chatbot availability across pages in frontend_book/tests/e2e/test_chatbot_integration.js
- [ ] T036 [P] [US3] Component test for chatbot persistence in frontend_book/tests/unit/test_chatbot_component.js

### Implementation for User Story 3

- [X] T037 [P] [US3] Create main chatbot component in frontend_book/src/components/Chatbot/Chatbot.tsx
- [X] T038 [P] [US3] Create chat message component in frontend_book/src/components/Chatbot/ChatMessage.tsx
- [X] T039 [P] [US3] Create chat input component with text selection support in frontend_book/src/components/Chatbot/ChatInput.tsx
- [X] T040 [US3] Create chat history component in frontend_book/src/components/Chatbot/ChatHistory.tsx
- [X] T041 [US3] Integrate chatbot into Docusaurus theme in frontend_book/src/theme/MDXComponents.js
- [X] T042 [US3] Update Docusaurus config to include chatbot globally in frontend_book/docusaurus.config.ts
- [X] T043 [US3] Add CSS styling for chatbot interface in frontend_book/src/css/chatbot.css
- [X] T044 [US3] Add responsive design for chatbot component in frontend_book/src/components/Chatbot/Chatbot.tsx

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T045 [P] Documentation updates in docs/
- [X] T046 Code cleanup and refactoring
- [X] T047 Performance optimization across all stories
- [X] T048 [P] Additional unit tests (if requested) in backend/tests/unit/
- [X] T049 Security hardening
- [X] T050 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for POST /api/v1/chat/query in backend/tests/contract/test_chat_api.py"
Task: "Integration test for general book query in backend/tests/integration/test_rag_flow.py"

# Launch all models for User Story 1 together:
Task: "Implement Qwen embedding generator in backend/src/services/embedding.py"
Task: "Implement Qdrant similarity search in backend/src/services/retrieval.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence