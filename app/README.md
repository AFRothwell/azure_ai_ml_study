# Android Lift-and-Shift Workspace

This folder is a self-contained planning and prototype area for moving the study app to Android in portrait mode.

Scope for this folder:
- Android migration blueprint
- JSON-based content patch format for on-device edits
- Validation and safety gate design so bad content is hidden, not rendered
- Lightweight Android prototype scaffold (Kotlin + Compose style)
- Local journal of all work done in this folder

Non-goal for this pass:
- No production Android build setup
- No edits outside `app/`

Start here:
1. `ANDROID_MIGRATION_BLUEPRINT.md`
2. `JSON_PATCH_SPEC.md`
3. `android-prototype/README.md`
4. `app_journal.md`
