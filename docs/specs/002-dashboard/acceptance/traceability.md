# Dashboard Acceptance Traceability

Every acceptance ID maps to one unique named automated test. Manual release
checks supplement these tests but do not replace them.

## DFR-001 and DFR-002

| Acceptance | Test |
| --- | --- |
| DFR-001-AC-01 | `test_dashboard_default_loopback_health` |
| DFR-001-AC-02 | `test_dashboard_ephemeral_port_url` |
| DFR-001-AC-03 | `test_dashboard_state_dir_resolution` |
| DFR-001-AC-04 | `test_dashboard_browser_open_readiness_options` |
| DFR-001-AC-05 | `test_dashboard_expected_startup_errors` |
| DFR-001-AC-06 | `test_dashboard_graceful_shutdown` |
| DFR-001-AC-07 | `test_dashboard_rejects_non_loopback` |
| DFR-002-AC-01 | `test_shell_navigation_keyboard_breadcrumbs` |
| DFR-002-AC-02 | `test_url_state_back_forward_refresh` |
| DFR-002-AC-03 | `test_invalid_url_parameters_canonicalized` |
| DFR-002-AC-04 | `test_unknown_route_accessible_recovery` |
| DFR-002-AC-05 | `test_theme_locale_browser_storage_only` |
| DFR-002-AC-06 | `test_copied_context_url_restores_view` |

## DFR-003 and DFR-004

| Acceptance | Test |
| --- | --- |
| DFR-003-AC-01 | `test_dataset_discovery_terminal_deterministic` |
| DFR-003-AC-02 | `test_dataset_discovery_ignores_unsafe_entries` |
| DFR-003-AC-03 | `test_latest_run_timestamp_id_tiebreak` |
| DFR-003-AC-04 | `test_overview_counts_match_items` |
| DFR-003-AC-05 | `test_dataset_ui_search_status_filters` |
| DFR-003-AC-06 | `test_overview_first_run_empty_state` |
| DFR-003-AC-07 | `test_discovery_diagnostics_bounded_redacted` |
| DFR-004-AC-01 | `test_dataset_detail_matches_report` |
| DFR-004-AC-02 | `test_run_history_cursor_order` |
| DFR-004-AC-03 | `test_run_history_result_time_filters` |
| DFR-004-AC-04 | `test_run_history_baseline_marker` |
| DFR-004-AC-05 | `test_history_missing_profile_gap` |
| DFR-004-AC-06 | `test_dataset_not_found_recovery` |
| DFR-004-AC-07 | `test_dataset_api_excludes_snapshot_secrets` |

## DFR-005 and DFR-006

| Acceptance | Test |
| --- | --- |
| DFR-005-AC-01 | `test_four_golden_result_views` |
| DFR-005-AC-02 | `test_run_summary_matches_report` |
| DFR-005-AC-03 | `test_finding_default_order_preserved` |
| DFR-005-AC-04 | `test_finding_filter_matrix` |
| DFR-005-AC-05 | `test_finding_samples_bounded_source_rows` |
| DFR-005-AC-06 | `test_report_values_rendered_as_text` |
| DFR-005-AC-07 | `test_copy_actions_safe_allowlist` |
| DFR-005-AC-08 | `test_raw_view_download_same_redacted_report` |
| DFR-005-AC-09 | `test_run_missing_malformed_recovery` |
| DFR-006-AC-01 | `test_profile_exact_order_names` |
| DFR-006-AC-02 | `test_profile_types_counts_match_report` |
| DFR-006-AC-03 | `test_schema_comparison_category_matrix` |
| DFR-006-AC-04 | `test_comparison_not_evaluated_ui` |
| DFR-006-AC-05 | `test_threshold_decision_not_recomputed` |
| DFR-006-AC-06 | `test_chart_equivalent_table_keyboard` |
| DFR-006-AC-07 | `test_chart_reduced_motion` |

## DFR-007

| Acceptance | Test |
| --- | --- |
| DFR-007-AC-01 | `test_baseline_view_matches_pointer` |
| DFR-007-AC-02 | `test_baseline_eligibility_reason_matrix` |
| DFR-007-AC-03 | `test_baseline_confirmation_target_identity` |
| DFR-007-AC-04 | `test_baseline_accept_core_store_refresh` |
| DFR-007-AC-05 | `test_baseline_conflict_preserves_new_pointer` |
| DFR-007-AC-06 | `test_baseline_mutation_origin_csrf_matrix` |
| DFR-007-AC-07 | `test_baseline_double_submit_disabled` |
| DFR-007-AC-08 | `test_baseline_failure_pointer_atomicity` |

## DFR-008 and DFR-009

| Acceptance | Test |
| --- | --- |
| DFR-008-AC-01 | `test_primary_journeys_keyboard_only` |
| DFR-008-AC-02 | `test_primary_pages_axe_no_serious` |
| DFR-008-AC-03 | `test_status_monochrome_high_contrast` |
| DFR-008-AC-04 | `test_theme_contrast_focus_tokens` |
| DFR-008-AC-05 | `test_layout_360px_and_200_zoom` |
| DFR-008-AC-06 | `test_async_outcomes_live_announced` |
| DFR-008-AC-07 | `test_locale_dictionary_key_parity` |
| DFR-008-AC-08 | `test_locale_machine_values_unchanged` |
| DFR-009-AC-01 | `test_server_origin_cors_header_contract` |
| DFR-009-AC-02 | `test_state_path_attack_matrix` |
| DFR-009-AC-03 | `test_api_has_no_snapshot_file_endpoint` |
| DFR-009-AC-04 | `test_malformed_report_isolation` |
| DFR-009-AC-05 | `test_api_errors_redacted_no_traceback` |
| DFR-009-AC-06 | `test_page_payload_polling_limits` |
| DFR-009-AC-07 | `test_read_endpoints_no_state_side_effect` |
| DFR-009-AC-08 | `test_partial_failure_unaffected_navigation` |
| DFR-009-AC-09 | `test_obsolete_request_canceled_ignored` |

## Coverage rule

Document CI fails when an acceptance ID is missing, duplicated, unmapped, or
mapped to a duplicate test name. Implementation CI additionally fails when a
named test is absent after its owning task is complete.
