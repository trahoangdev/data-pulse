# Acceptance Traceability

Every acceptance ID must map to at least one named automated test before its
implementation task is complete.

## FR-001

| Acceptance | Test |
| --- | --- |
| FR-001-AC-01 | `test_spec_v1_valid_defaults` |
| FR-001-AC-02 | `test_spec_unsupported_version_path_error` |
| FR-001-AC-03 | `test_spec_missing_required_fields` |
| FR-001-AC-04 | `test_spec_unknown_fields_every_level` |
| FR-001-AC-05 | `test_yaml_rejects_duplicate_alias_merge_and_tag` |
| FR-001-AC-06 | `test_yaml_size_limit_before_parse` |
| FR-001-AC-07 | `test_dataset_and_rule_id_constraints` |
| FR-001-AC-08 | `test_rule_tag_and_column_list_uniqueness` |
| FR-001-AC-09 | `test_rule_columns_must_be_declared` |
| FR-001-AC-10 | `test_parser_source_cross_field_paths` |
| FR-001-AC-11 | `test_two_base_path_resolution` |
| FR-001-AC-12 | `test_canonical_spec_cross_platform_golden` |
| FR-001-AC-13 | `test_spec_report_view_redaction` |
| FR-001-AC-14 | `test_spec_validate_has_no_state_side_effect` |

## FR-002 and FR-003

| Acceptance | Test |
| --- | --- |
| FR-002-AC-01 | `test_http_and_https_direct_success` |
| FR-002-AC-02 | `test_http_redirects_within_limit` |
| FR-002-AC-03 | `test_http_redirect_failure_matrix` |
| FR-002-AC-04 | `test_url_credentials_rejected_and_redacted` |
| FR-002-AC-05 | `test_tls_cannot_be_disabled` |
| FR-002-AC-06 | `test_http_timeout_categories` |
| FR-002-AC-07 | `test_http_non_2xx_fatal` |
| FR-002-AC-08 | `test_http_declared_and_decoded_size_limits` |
| FR-002-AC-09 | `test_http_no_content_length_size_limit` |
| FR-002-AC-10 | `test_local_regular_and_symlink_file` |
| FR-002-AC-11 | `test_local_mutation_during_copy` |
| FR-002-AC-12 | `test_partial_retrieval_never_snapshot` |
| FR-002-AC-13 | `test_http_metadata_allowlist` |
| FR-003-AC-01 | `test_snapshot_atomic_commit_and_hash` |
| FR-003-AC-02 | `test_parse_invalid_file_retains_snapshot` |
| FR-003-AC-03 | `test_same_second_snapshot_ids_unique` |
| FR-003-AC-04 | `test_identical_bytes_separate_snapshot_records` |
| FR-003-AC-05 | `test_snapshot_never_overwrites` |
| FR-003-AC-06 | `test_remote_filename_cannot_control_path` |
| FR-003-AC-07 | `test_snapshot_metadata_excludes_profile` |

## FR-004 and FR-005

| Acceptance | Test |
| --- | --- |
| FR-004-AC-01 | `test_csv_xlsx_happy_path_contract` |
| FR-004-AC-02 | `test_format_hints_not_authoritative` |
| FR-004-AC-03 | `test_actual_format_mismatch_fatal` |
| FR-004-AC-04 | `test_duplicate_and_empty_headers_fatal` |
| FR-004-AC-05 | `test_utf8_bom_equivalence` |
| FR-004-AC-06 | `test_invalid_encoding_line_context` |
| FR-004-AC-07 | `test_csv_delimiter_and_header_row` |
| FR-004-AC-08 | `test_multiline_csv_source_start_row` |
| FR-004-AC-09 | `test_leading_zero_string_preserved` |
| FR-004-AC-10 | `test_xlsx_sheet_resolution_matrix` |
| FR-004-AC-11 | `test_xlsx_missing_sheet_fatal` |
| FR-004-AC-12 | `test_xlsx_formula_cached_without_evaluation` |
| FR-004-AC-13 | `test_xlsx_missing_formula_cache_warning` |
| FR-004-AC-14 | `test_parser_resource_limit_matrix` |
| FR-005-AC-01 | `test_profile_order_names_and_types` |
| FR-005-AC-02 | `test_profile_all_null_unknown` |
| FR-005-AC-03 | `test_profile_mixed_column_string` |
| FR-005-AC-04 | `test_profile_null_and_unique_counts` |
| FR-005-AC-05 | `test_profile_bounded_source_order_examples` |
| FR-005-AC-06 | `test_profile_deterministic_payload` |

## FR-006 through FR-009

| Acceptance | Test |
| --- | --- |
| FR-006-AC-01 | `test_missing_required_column_per_column` |
| FR-006-AC-02 | `test_unexpected_columns_policy` |
| FR-006-AC-03 | `test_column_order_not_contract_failure` |
| FR-006-AC-04 | `test_exact_case_sensitive_column_match` |
| FR-006-AC-05 | `test_original_and_nfc_names_separate` |
| FR-006-AC-06 | `test_generated_rule_id_stability` |
| FR-007-AC-01 | `test_builtin_column_rule_contract_matrix` |
| FR-007-AC-02 | `test_primary_failure_suppresses_downstream_noise` |
| FR-007-AC-03 | `test_finding_sample_stability` |
| FR-007-AC-04 | `test_sample_limit_zero` |
| FR-007-AC-05 | `test_numeric_edge_type_findings` |
| FR-007-AC-06 | `test_regex_and_date_format_spec_errors` |
| FR-007-AC-07 | `test_percentage_exact_ratio_and_rounding` |
| FR-008-AC-01 | `test_unique_combination_counts_all_rows` |
| FR-008-AC-02 | `test_unique_combination_excludes_null_and_type_error` |
| FR-008-AC-03 | `test_duplicate_rows_before_conversion` |
| FR-008-AC-04 | `test_duplicate_rows_evidence_privacy` |
| FR-009-AC-01 | `test_reference_known_codes_pass` |
| FR-009-AC-02 | `test_reference_unknown_codes_finding` |
| FR-009-AC-03 | `test_reference_leading_zero_exact` |
| FR-009-AC-04 | `test_reference_metadata_complete` |
| FR-009-AC-05 | `test_reference_unavailable_version_fatal` |
| FR-009-AC-06 | `test_reference_no_fuzzy_or_temporal_match` |

## FR-010 and FR-014

| Acceptance | Test |
| --- | --- |
| FR-010-AC-01 | `test_first_run_no_baseline_info` |
| FR-010-AC-02 | `test_baseline_fixed_for_run` |
| FR-010-AC-03 | `test_comparison_payload_deterministic` |
| FR-010-AC-04 | `test_comparison_exact_original_names` |
| FR-010-AC-05 | `test_comparison_reorder_metadata_only` |
| FR-010-AC-06 | `test_comparison_rename_added_removed` |
| FR-010-AC-07 | `test_row_count_zero_denominator_matrix` |
| FR-010-AC-08 | `test_row_threshold_equal_and_greater` |
| FR-010-AC-09 | `test_row_display_rounding_not_threshold` |
| FR-010-AC-10 | `test_comparison_error_preserves_findings` |
| FR-014-AC-01 | `test_baseline_show_metadata` |
| FR-014-AC-02 | `test_automatic_baseline_after_report` |
| FR-014-AC-03 | `test_ineligible_run_preserves_baseline` |
| FR-014-AC-04 | `test_manual_accept_error_run` |
| FR-014-AC-05 | `test_manual_accept_rejection_matrix` |
| FR-014-AC-06 | `test_baseline_concurrent_precedence` |
| FR-014-AC-07 | `test_baseline_pointer_atomicity` |

## FR-011 through FR-015

| Acceptance | Test |
| --- | --- |
| FR-011-AC-01 | `test_golden_reports_validate_schema` |
| FR-011-AC-02 | `test_early_report_nullable_sections` |
| FR-011-AC-03 | `test_report_finding_sample_order` |
| FR-011-AC-04 | `test_report_rejects_nonstandard_numbers` |
| FR-011-AC-05 | `test_report_same_second_no_overwrite` |
| FR-011-AC-06 | `test_markdown_escaping` |
| FR-011-AC-07 | `test_report_sample_limit_zero` |
| FR-011-AC-08 | `test_required_optional_report_failure_matrix` |
| FR-012-AC-01 | `test_exit_code_matrix_precedence` |
| FR-012-AC-02 | `test_fail_on_warning_semantics` |
| FR-012-AC-03 | `test_expected_failure_no_traceback` |
| FR-013-AC-01 | `test_github_summary_append_escaped` |
| FR-013-AC-02 | `test_github_summary_failure_warning` |
| FR-015-AC-01 | `test_check_all_cross_platform_order` |
| FR-015-AC-02 | `test_check_all_ignores_directory_symlinks` |
| FR-015-AC-03 | `test_check_all_continues_after_failure` |
| FR-015-AC-04 | `test_check_all_exit_precedence` |
| FR-015-AC-05 | `test_check_all_empty_directory_fatal` |

## Cross-cutting security

| Acceptance | Test |
| --- | --- |
| SEC-AC-01 | `test_security_yaml_matrix` |
| SEC-AC-02 | `test_security_network_matrix` |
| SEC-AC-03 | `test_security_filename_path_containment` |
| SEC-AC-04 | `test_security_xlsx_active_content` |
| SEC-AC-05 | `test_security_linear_regex_contract` |
| SEC-AC-06 | `test_security_redaction_all_outputs` |
| SEC-AC-07 | `test_security_markdown_html_escape` |
| SEC-AC-08 | `test_security_report_evidence_privacy` |
| SEC-AC-09 | `test_security_resource_boundary_matrix` |
| SEC-AC-10 | `test_security_atomic_write_fault_injection` |

## Coverage rule

CI document validation fails when:

* An acceptance ID exists in requirements but not this file.
* An ID is duplicated.
* A named test is absent after its implementation task is marked complete.
* A finding code used in a golden report is absent from the registry.
