# Decision Snapshot

- generated_utc: 2026-03-17T13:09:26Z
- decision_status: eligible
- clean_cycle: true
- clean_cycle_streak: 1
- clean_streak_target: 3

## Gate checks

- blind_preflight_passed: true
- restricted_leakage_count: 0
- content_eligibility_enforced: true
- accepted_hard_fail_count: 0
- accepted_warning_heavy_count: 0
- accepted_warning_heavy_rate_percent: 0.000
- warning_heavy_cap_percent: 1.000
- manual_override: false

## Clean cycle definition

A clean cycle requires:
- blind preflight pass
- no restricted artifact leakage
- content-first eligibility enforcement
- no accepted hard-fail rows
- warning-heavy accepted rows at/below cap
- decision without manual override

## Completion criterion

- required clean cycle streak: 3
- current clean cycle streak: 1
