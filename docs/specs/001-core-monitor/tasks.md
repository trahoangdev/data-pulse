# Core Dataset Monitor — Ordered Tasks

Tasks are ordered unless an explicit dependency permits parallel work. A task is
complete only with its named tests and documentation.

## M0 — Foundation and contract freeze

**Context:** `README.md`, `spec.md`, `plan.md`, both JSON schemas.

- [ ] T001 Create repository root files and `src/` package layout.
- [ ] T002 Add `pyproject.toml` with Hatchling and `datapulse` console entry.
- [ ] T003 Add runtime/optional-development dependency groups.
- [ ] T004 Configure Ruff formatting/lint rules.
- [ ] T005 Configure Pyright strict project settings.
- [ ] T006 Configure Pytest markers and test directories.
- [ ] T007 Add Linux/macOS/Windows Python 3.12 CI matrix.
- [ ] T008 Add Linux newest-supported-Python CI job.
- [ ] T009 Add package build and wheel-install smoke test.
- [ ] T010 Add version module and `datapulse version` skeleton.
- [ ] T011 Add JSON Schema parse/validation test harness.
- [ ] T012 Validate `dataset-spec-v1.schema.json` as draft 2020-12.
- [ ] T013 Validate `report-v1.schema.json` as draft 2020-12.
- [ ] T014 Add finding-registry parser and duplicate-code test.
- [ ] T015 Add document-link and acceptance-ID uniqueness checks.
- [ ] T016 Add golden YAML/report contract test placeholders.
- [ ] T017 Define common UTC timestamp and ID utilities.
- [ ] T018 Define common registered-code `Finding` model skeleton.
- [ ] T019 Define expected domain error hierarchy.
- [ ] T020 Verify M0 install/lint/type/test/build exit condition.

## M1A — Minimal local CSV vertical slice

**Context:** requirements 01–04 and 06, dataset/report schemas, filesystem state.

- [ ] T021 Implement strict dataset/spec Pydantic identity models.
- [ ] T022 Implement local/HTTP source discriminated models.
- [ ] T023 Implement CSV/XLSX parser discriminated models.
- [ ] T024 Implement schema/column models and defaults.
- [ ] T025 Implement explicit rule models for four v1 rule types.
- [ ] T026 Implement change/reporting models and defaults.
- [ ] T027 Implement Pydantic cross-field validators.
- [ ] T028 Implement 1-MiB YAML preflight.
- [ ] T029 Implement safe YAML event restrictions.
- [ ] T030 Implement YAML-to-Pydantic error field paths.
- [ ] T031 Implement canonical specification JSON and SHA-256.
- [ ] T032 Implement redacted specification report view.
- [ ] T033 Add FR-001 unit/contract tests.
- [ ] T034 Implement filesystem path resolver and state layout.
- [ ] T035 Implement atomic file writer and create-new helper.
- [ ] T036 Implement run creation/finalization store.
- [ ] T037 Implement local source regular-file/stat checks.
- [ ] T038 Implement streamed local snapshot commit and SHA-256.
- [ ] T039 Add local snapshot transaction integration tests.
- [ ] T040 Implement configured-format preflight interface.
- [ ] T041 Implement CSV decoding/BOM/header reader.
- [ ] T042 Implement physical source-row mapping for multiline CSV.
- [ ] T043 Implement minimal `ParsedTable` raw vectors.
- [ ] T044 Implement declared string/integer conversion.
- [ ] T045 Implement missing/unexpected column checks.
- [ ] T046 Implement string/integer type findings.
- [ ] T047 Implement minimal ReportV1 Pydantic models.
- [ ] T048 Implement deterministic finding ordering.
- [ ] T049 Implement canonical JSON serializer/persistence.
- [ ] T050 Implement exit-code calculator.
- [ ] T051 Implement orchestrator minimal stage flow.
- [ ] T052 Implement `datapulse spec validate`.
- [ ] T053 Implement `datapulse check` local path flow.
- [ ] T054 Add expected-failure CLI output without traceback.
- [ ] T055 Add valid/invalid minimal CSV fixtures.
- [ ] T056 Add M1A end-to-end pass/fail/fatal tests.
- [ ] T057 Verify M1A vertical-slice exit condition.

## M1B — Full parsing, inference and local rules

**Context:** requirements 03–04, inference and rule semantics contracts.

- [ ] T058 Complete `SourceKind` and conversion-code enums.
- [ ] T059 Complete all declared-type conversion vectors.
- [ ] T060 Add numeric overflow/underflow/non-finite tests.
- [ ] T061 Add date/datetime and configured-format conversion.
- [ ] T062 Implement null classification policies.
- [ ] T063 Complete immutable `ParsedTable` invariants.
- [ ] T064 Implement inference-v1 CSV candidates/precedence.
- [ ] T065 Implement inference-v1 XLSX-kind reduction API.
- [ ] T066 Implement deterministic null/distinct/example profiling.
- [ ] T067 Add profile serialization and policy metadata.
- [ ] T068 Implement stable inline rule-ID generation.
- [ ] T069 Implement nullable/type/date-format rule pass.
- [ ] T070 Implement unique/min/max rules.
- [ ] T071 Implement allowed-values/regex rules.
- [ ] T072 Implement null-percentage exact-ratio rule.
- [ ] T073 Implement unique-combination rule.
- [ ] T074 Implement raw duplicate-rows rule.
- [ ] T075 Implement missing-column not-evaluated findings.
- [ ] T076 Implement rule compiler and immutable validation context.
- [ ] T077 Add pass/fail/empty/null/type contract fixture matrix.
- [ ] T078 Add sample-limit 0/20/truncation tests.
- [ ] T079 Add deterministic rerun/profile/report payload test.
- [ ] T080 Verify M1B local CSV rule exit condition.

## M2 — HTTP and XLSX

**Context:** requirements 02–03 and 07, filesystem state, plan parser sections.

- [ ] T081 Implement HTTPX streamed source retriever.
- [ ] T082 Implement explicit redirect inspection/count/loop detection.
- [ ] T083 Implement URL credential/scheme validation.
- [ ] T084 Implement TLS-mandatory and timeout configuration.
- [ ] T085 Implement `Content-Length` early size rejection.
- [ ] T086 Implement decoded-byte streaming size enforcement.
- [ ] T087 Implement allowlisted/redacted HTTP metadata.
- [ ] T088 Add mock-server success/status/redirect/timeout tests.
- [ ] T089 Add no-content-length and decoded-size-overflow tests.
- [ ] T090 Implement XLSX ZIP structure/format detection.
- [ ] T091 Implement XLSX uncompressed-size preflight.
- [ ] T092 Implement sheet selector/default visible sheet.
- [ ] T093 Implement OpenPyXL formula/cache dual pass.
- [ ] T094 Implement XLSX raw/source-kind vectors.
- [ ] T095 Implement XLSX row/column limit enforcement.
- [ ] T096 Aggregate missing cached-formula warnings.
- [ ] T097 Add XLSX native type, sheet and formula fixtures.
- [ ] T098 Add active/external-content non-execution tests.
- [ ] T099 Add HTTP-to-XLSX snapshot end-to-end test.
- [ ] T100 Verify M2 remote CSV/XLSX exit condition.

## M3 — Baseline, change detection and Markdown

**Context:** requirements 05–06, filesystem state and report contract.

- [ ] T101 Implement completed-run comparison subset.
- [ ] T102 Implement baseline pointer Pydantic model.
- [ ] T103 Implement FileLock dataset lock wrapper.
- [ ] T104 Implement baseline pointer atomic read/write.
- [ ] T105 Implement baseline resolution before retrieval.
- [ ] T106 Implement automatic eligibility policy.
- [ ] T107 Implement manual/newer-run compare-and-set precedence.
- [ ] T108 Implement `baseline show`.
- [ ] T109 Implement `baseline accept`.
- [ ] T110 Add invalid/cross-dataset/fatal acceptance tests.
- [ ] T111 Add concurrent automatic/manual baseline tests.
- [ ] T112 Implement no-baseline finding/state.
- [ ] T113 Implement checksum comparison.
- [ ] T114 Implement exact row-count calculation/special cases.
- [ ] T115 Implement added/removed/reordered column comparison.
- [ ] T116 Implement declared/inferred type comparisons.
- [ ] T117 Implement comparison failure isolation.
- [ ] T118 Complete ReportV1 baseline/profile/comparison models.
- [ ] T119 Implement escaped Markdown renderer.
- [ ] T120 Implement Markdown optional-delivery warnings.
- [ ] T121 Add multi-run pass→fail→baseline-preserved E2E test.
- [ ] T122 Add deterministic comparison golden report tests.
- [ ] T123 Verify M3 meaningful-difference explanation exit condition.

## M4 — Vietnamese administrative references

**Context:** requirement 04, rule semantics, finding registry.

- [ ] T124 Identify and approve authoritative administrative source.
- [ ] T125 Record source URL/publisher/retrieval/effective metadata.
- [ ] T126 Review and approve redistribution/license terms.
- [ ] T127 Define packaged reference version naming.
- [ ] T128 Normalize codes as exact strings without fuzzy transformation.
- [ ] T129 Generate deterministic packaged data and SHA-256.
- [ ] T130 Implement reference registry and bundled resolver.
- [ ] T131 Implement exact reference validation rule.
- [ ] T132 Add unavailable-version fatal behavior.
- [ ] T133 Add leading-zero/known/unknown/null fixtures.
- [ ] T134 Add reference metadata in canonical reports.
- [ ] T135 Document reference update procedure.
- [ ] T136 Verify M4 official-code-validation exit condition.

## M5 — Batch, GitHub Actions, demo and release

**Context:** requirement 06, all acceptance documents and examples.

- [ ] T137 Implement deterministic recursive YAML discovery.
- [ ] T138 Exclude directory symlinks and non-lowercase suffixes.
- [ ] T139 Implement sequential continue-after-failure batch runner.
- [ ] T140 Implement highest-precedence batch exit.
- [ ] T141 Implement stable batch terminal summary.
- [ ] T142 Add empty/no-spec directory behavior.
- [ ] T143 Implement GitHub Step Summary append.
- [ ] T144 Add GitHub Markdown escaping/delivery-failure tests.
- [ ] T145 Complete valid/invalid population demo fixtures.
- [ ] T146 Complete passed/failed/fatal/internal golden reports.
- [ ] T147 Add scheduled/workflow-dispatch example workflow.
- [ ] T148 Add artifact upload for reports only.
- [ ] T149 Run full cross-platform acceptance matrix.
- [ ] T150 Verify at least 85% core branch coverage.
- [ ] T151 Complete README/install/spec/rule/reference documentation.
- [ ] T152 Run wheel installation and CLI smoke test.
- [ ] T153 Run complete documented three-to-five-minute demo.
- [ ] T154 Prepare `v0.1.0` release checklist and changelog.
- [ ] T155 Verify Definition of MVP Complete.

## Task completion evidence

Every completed task must reference:

* Changed source files.
* Named tests from `acceptance/traceability.md`.
* Relevant contract/requirement IDs.
* Test/lint/type-check results.

Tasks that alter public YAML/report/finding behavior must update contracts and
golden examples in the same change.
