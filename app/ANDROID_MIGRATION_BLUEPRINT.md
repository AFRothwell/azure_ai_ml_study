# Android Migration Blueprint (Portrait-First)

## 1) Product Direction

Primary goals:
- Study questions on Android in portrait mode with smooth vertical scrolling.
- Edit content on-device by pasting trusted JSON patches for questions/glossary.
- Keep all content in local storage with explicit active/inactive flags.
- Never crash the UI because of malformed content; quarantine invalid records.

User workflows to support:
- Practice session: answer questions, open answer details, inspect relevant concepts.
- Content correction on the fly: paste JSON patch, validate, apply, and continue.
- Curation mode: mark question active/inactive, focus only one question if needed.

## 2) Architecture (High-Level)

Android app layers:
- `ui/`: Jetpack Compose screens (practice, browser, patch import, diagnostics)
- `repo/`: repository abstraction for question/glossary state + patch apply
- `validation/`: structural and semantic checks before content activation
- `model/`: typed question/glossary/patch models
- `storage/` (next phase): Room DB for persistent local content

Recommended baseline stack:
- Kotlin
- Jetpack Compose
- Room (local database)
- Kotlin Serialization (for patch JSON)
- Coroutines + Flow/StateFlow for UI state

## 3) Portrait UX Layout

Practice screen sections (single scroll column):
1. Header (`Question ID`, refs, status)
2. Stem card (paragraph spacing between scenario/context/prompt)
3. Options card
4. Actions row (`Check`, `Next`, `Show/Hide Details`)
5. Answer Details card:
   - `Correct Answer`
   - `Why Correct`
   - `Why Others Are Wrong`
   - `Concept Anchor`
6. Relevant Concepts cards (collapsible shorthand/longhand)

Browser screen:
- Search bar
- Filter chips (`All`, `Active`, `Inactive`, type)
- Table/list rows with ID + refs + score + status
- Row actions (`Open`, `Mark Inactive/Active`, `Keep Only This Active`)

Patch screen:
- JSON paste box
- `Validate` button
- Validation results list
- `Apply` button (enabled only when validation passes)

## 4) Content Patching Model

Edit pattern:
1. User pastes patch JSON generated externally (for example from GPT).
2. App validates:
   - schema shape
   - required markers for answer details
   - option/correct-answer consistency
   - glossary section quality minimums
3. On pass: apply patch atomically and write audit log.
4. On fail: reject patch and keep prior content untouched.

## 5) Safety and Error Gates

Rules:
- Invalid question never becomes active.
- Invalid glossary definition never replaces current active definition.
- If question references missing fields, show fallback error card and skip in queue.
- Keep `is_active` separate from data content; never hard-delete by default.

Quarantine strategy:
- Store rejected patch payload and validation errors.
- Keep timestamp and source note.
- Allow user to view and retry with corrected JSON.

## 6) Data Compatibility with Current System

Current source of truth now:
- `backend/question_bank.db`
- glossary + refs in `data/glossary/`

Migration approach:
- Phase 1 import script (outside this folder, later): export active data to JSON bundle.
- Phase 2 Android app imports JSON bundle into Room.
- Phase 3 in-app patching updates Room records and emits export bundle back to desktop.

## 7) Implementation Phases

Phase A (prototype):
- Question viewer + answer details rendering.
- Browser list with active/inactive filter.
- JSON patch validator and in-memory apply.

Phase B (MVP Android app):
- Room persistence.
- Import/export content bundle.
- Full patch audit history and rollback.

Phase C (production hardening):
- Offline backups.
- Patch signature checks (optional trust model).
- Conflict resolution if multiple devices edit content.

## 8) Acceptance Criteria for First Android Slice

- App runs in portrait and practice flow is scroll-friendly.
- User can paste patch JSON for one question and one glossary term.
- Invalid patch never breaks practice mode.
- User can mark all inactive except one target question.
- Answer details render with clear section spacing and markdown emphasis.
