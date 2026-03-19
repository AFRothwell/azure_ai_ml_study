# App Journal

Project: Android lift-and-shift planning + prototype  
Folder scope: `app/` only

---

## 2026-03-14 10:48:11 +00:00 (UTC 2026-03-14 10:48:11Z)
- Created `app/` workspace for Android migration work.
- Added planning artifacts:
  - `README.md`
  - `ANDROID_MIGRATION_BLUEPRINT.md`
  - `JSON_PATCH_SPEC.md`
- Next step in this same pass: add a lightweight Android prototype scaffold showing portrait practice flow, patch validation, and inactive-question handling.

## 2026-03-14 10:52:12 +00:00 (UTC 2026-03-14 10:52:12Z)
- Added lightweight Android prototype scaffold under `android-prototype/`:
  - `MainActivity.kt`
  - model classes (`QuestionModels.kt`, `ContentPatch.kt`)
  - validation gate (`ContentValidator.kt`)
  - in-memory content repo with patch apply + quarantine (`InMemoryRepository.kt`)
  - portrait-first UI stubs (`QuestionScreen.kt`, `QuestionBrowserScreen.kt`)
- Added example patch payload:
  - `sample_patches/q13_replace_answer_details.json`
- Kept all work isolated to `app/` only.
