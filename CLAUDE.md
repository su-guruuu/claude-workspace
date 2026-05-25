# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A specification + data repository for a personal pipeline that imports TANITA FIT body composition measurements (taken on a gym scale, viewed in the TANITA FIT iPhone app) into Apple Health. There is **no application code, build system, or test suite here** — only Markdown specs, a JSON Schema, and per-measurement JSON files. User-facing documentation is in Japanese.

## End-to-end data flow

The pipeline crosses three artifacts; understanding it requires reading all three together:

1. **User pastes TANITA FIT screenshots into a Claude chat.** Claude is expected to return a JSON object conforming to `tanita-health-bridge/schema.json`.
2. **The JSON is saved as `tanita-health-bridge/measurements/YYYY-MM-DD.json`** (filename = the measurement date, see `2026-04-27.json` for the canonical example).
3. **The user copies the JSON to the iPhone clipboard and runs the iOS Shortcut "タニタ取り込み"** defined in `tanita-health-bridge/shortcut-spec.md`. The Shortcut parses the clipboard and writes five samples to Apple Health.

`tanita-health-bridge/apple-health-mapping.md` is the contract between step 2 and step 3: it lists exactly which JSON fields map to which HealthKit identifiers.

## Key invariants when editing

- **Only five fields cross into Apple Health**, all under `whole_body`: `weight_kg`, `bmi`, `body_fat_percent`, `fat_free_mass_kg`, `basal_metabolism_kcal`. Every other schema field is stored in JSON for future custom dashboards but has no HealthKit equivalent. If you add a new schema field, decide which bucket it belongs to and update `apple-health-mapping.md` accordingly.
- **`fat_free_mass_kg` → `leanBodyMass`** is intentional. TANITA's `muscle_mass_kg` is *not* what Apple Health calls lean body mass; do not re-wire this mapping.
- **`basal_metabolism_kcal` is a per-day value.** The Shortcut spec requires its sample's start/end times to span 00:00–23:59 of the measurement date, while the other four samples use the exact measurement timestamp. Preserve this distinction in any edits to `shortcut-spec.md`.
- **`schema.json` uses `additionalProperties: false`** on `whole_body`, `regional_muscle_mass_kg`, and `phase_angle`. Any new field generated from screenshots must be added to the schema first or it will be rejected by a strict validator.
- **Dates in `measurements/*.json` are ISO 8601 with timezone offset** (e.g. `+09:00`), not bare local times — the Shortcut's "Get Date" step depends on this.

## Working with measurement files

- Filename convention: `tanita-health-bridge/measurements/YYYY-MM-DD.json`, one file per measurement session.
- New files should validate against `schema.json` (draft 2020-12). The minimal required structure is `{ "date": "...", "whole_body": { ... } }`; all other top-level objects are optional but should be included when the data is available in the screenshots.
- `2026-04-27.json` is the reference fixture used by the "動作確認" (verification) section of `shortcut-spec.md` — do not modify it unless you're updating that walkthrough in lockstep.

## Branch convention

Development happens on the branch specified in the task prompt (currently `claude/claude-md-docs-aWHDR`). Push to that branch and open a draft PR; do not push to `main` directly.
