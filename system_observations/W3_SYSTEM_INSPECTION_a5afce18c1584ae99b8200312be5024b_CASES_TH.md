Name : รายงานผลตรวจ W3 รายเคส
AM Ⅲ - OBSERVE : ผลตรวจจาก JUnit ของ System Inspection
Log time : 2026-12-24T05:13:20.942076Z · ID : a5afce18c1584ae99b8200312be5024b
Reserved : ผลที่ตรวจย้อนได้ตามรันที่ระบุ

## Body — ขอบเขตและผล

ผลรวม **PASS** จากชุดที่ลงทะเบียนใน System Inspection
ใช้ผลของรันที่ระบุในการสรุป รายการอื่นตามประกาศต้องมีหลักฐานจากการตรวจของรายการนั้น

[ผลรัน](../repo_events/system_inspections/runs/a5afce18c1584ae99b8200312be5024b/report.json) · [ใบงานและผลตรวจ Gemini](../requests/results/RQ-W3-SYSTEM-INSPECTION-A-20261224-001_RESULT.json)

## Movement — ผลรายเคส

### MPCP · PASS

[JUnit](../repo_events/system_inspections/runs/a5afce18c1584ae99b8200312be5024b/MPCP/junit.xml)

| เคส | ผล |
|---|---|
| tests.test_mpcp_agent_sandbox.SandboxTests.test_blueprint_keeps_declared_mode_and_validates_it | PASS |
| tests.test_mpcp_agent_sandbox.SandboxTests.test_each_w3lgu_run_has_its_own_trace | PASS |
| tests.test_mpcp_agent_sandbox.SandboxTests.test_malformed_request_retains_error_evidence | PASS |
| tests.test_mpcp_agent_sandbox.SandboxTests.test_no_agreement_waits_without_side_effects | PASS |
| tests.test_mpcp_agent_sandbox.SandboxTests.test_output_is_never_overwritten | PASS |
| tests.test_mpcp_agent_sandbox.SandboxTests.test_real_setup_and_preserved_source | PASS |
| tests.test_mpcp_agent_sandbox.SandboxTests.test_stop_and_review_do_not_execute | PASS |
| tests.test_mpcp_agent_sandbox.SandboxTests.test_timeout_retains_result_and_log | PASS |
| tests.test_mpcp_agent_sandbox.SandboxTests.test_traversal_is_stopped_before_writes | PASS |
| tests.test_mpcp_agent_sandbox.SandboxTests.test_unknown_blueprint_capabilities_are_not_silently_ignored | PASS |
| tests.test_mpcp_agent_sandbox.SandboxTests.test_unsupported_target_reports_gap | PASS |
| tests.test_mpcp_paper_runtime.test_two_papers_create_real_files_via_file_void_and_return_to_one_event | PASS |
| tests.test_mpcp_paper_runtime.test_no_permit_waits_and_a_subset_can_be_distributed | PASS |
| tests.test_mpcp_paper_runtime.test_host_can_distribute_to_two_different_worksites | PASS |
| tests.test_mpcp_paper_runtime.test_forged_paper_authority_and_changed_permit_do_not_run | PASS |
| tests.test_mpcp_paper_runtime.test_preflight_bad_second_paper_never_executes_first | PASS |
| tests.test_mpcp_paper_runtime.test_saved_event_cannot_be_rebound_to_changed_commands | PASS |
| tests.test_mpcp_paper_runtime.test_interrupted_execution_is_not_replayed | PASS |
| tests.test_mpcp_paper_runtime.test_final_save_failure_retains_effects_and_reconciles_without_rewrite | PASS |
| tests.test_mpcp_paper_runtime.test_tampered_completed_artifact_is_rechecked_and_never_silently_recreated | PASS |
| tests.test_mpcp_paper_runtime.test_text_equipment_rejects_escape_or_unsupported_format[../escape.md] | PASS |
| tests.test_mpcp_paper_runtime.test_text_equipment_rejects_escape_or_unsupported_format[/escape.md] | PASS |
| tests.test_mpcp_paper_runtime.test_text_equipment_rejects_escape_or_unsupported_format[a/../../escape.md] | PASS |
| tests.test_mpcp_paper_runtime.test_text_equipment_rejects_escape_or_unsupported_format[out.pdf] | PASS |
| tests.test_mpcp_paper_runtime.test_reference_resolution_is_explicit_and_preserves_provenance | PASS |
| tests.test_mpcp_paper_runtime.test_review_requires_exact_successful_saved_result | PASS |
| tests.test_mpcp_paper_runtime.test_two_cli_processes_do_not_execute_papers_twice | PASS |
| tests.test_mpcp_paper_runtime.test_condien_scope_honors_layer_and_key_read_deny | PASS |
| tests.test_mpcp_condien_equipment.test_full_state_roundtrip_keeps_native_semantics_without_changing_inspection | PASS |
| tests.test_mpcp_condien_equipment.test_store_restores_layers_and_carry_after_a_new_process | PASS |
| tests.test_mpcp_condien_equipment.test_immutable_versions_and_stale_writer_conflict | PASS |
| tests.test_mpcp_condien_equipment.test_previous_context_link_survives_restart | PASS |
| tests.test_mpcp_condien_equipment.test_unsaved_predecessor_changes_cannot_hide_behind_an_old_reference | PASS |
| tests.test_mpcp_condien_equipment.test_corrupted_snapshot_is_not_treated_as_context | PASS |
| tests.test_mpcp_condien_equipment.test_reading_missing_store_does_not_create_database | PASS |
| tests.test_mpcp_condien_equipment.test_storage_refuses_lossy_or_non_json_data_before_writing[nan] | PASS |
| tests.test_mpcp_condien_equipment.test_storage_refuses_lossy_or_non_json_data_before_writing[value1] | PASS |
| tests.test_mpcp_condien_equipment.test_storage_refuses_lossy_or_non_json_data_before_writing[value2] | PASS |
| tests.test_mpcp_condien_equipment.test_storage_refuses_lossy_or_non_json_data_before_writing[value3] | PASS |
| tests.test_mpcp_condien_equipment.test_unknown_state_fields_and_layer_identity_do_not_disappear | PASS |
| tests.test_mpcp_condien_equipment.test_equipment_registry_distinguishes_declared_names_from_real_builders | PASS |
| tests.test_mpcp_condien_equipment.test_equipment_cannot_silently_replace_another_host_route | PASS |
| tests.test_mpcp_condien_equipment.test_core_model_does_not_require_storage_equipment_to_be_installed | PASS |
| tests.test_mpcp_condien_equipment.test_storage_cli_then_paper_cli_reads_only_allowed_persisted_values | PASS |
| tests.test_mpcp_condien_equipment.test_concurrent_storage_writers_keep_one_revision | PASS |
| w3_tool_store.agent_workbench.experiments.ep_signal_mpcp.test_probe.test_context_controls_signal_reuse_through_mpcp | PASS |
| w3_tool_store.agent_workbench.experiments.ep_signal_mpcp.test_probe.test_partner_returns_verified_signal_to_original_stage | PASS |

### E-CS · PASS

[JUnit](../repo_events/system_inspections/runs/a5afce18c1584ae99b8200312be5024b/E-CS/junit.xml)

| เคส | ผล |
|---|---|
| tests.test_ecs_native_inspection.test_native_ecs_preserves_event_and_routes_confidence[Confidence.CLEAR-CONTINUE-inspection_NEXT-CrossState.ACTIVE] | PASS |
| tests.test_ecs_native_inspection.test_native_ecs_preserves_event_and_routes_confidence[Confidence.AMBIGUOUS-UNCLEAR-REVIEW_OR_OBSERVE-CrossState.REVIEW] | PASS |
| tests.test_ecs_native_inspection.test_native_ecs_preserves_event_and_routes_confidence[Confidence.UNCLEAR-STOP-WAIT-CrossState.STANDBY] | PASS |
| tests.test_event_chain.test_build_event_chain_records_order_and_contracts | PASS |
| tests.test_event_chain.test_build_event_chain_rejects_unsafe_identifier | PASS |
| tests.test_event_chain.test_inactive_system_is_recorded_without_execution | PASS |
| tests.test_event_chain.test_bind_event_return_returns_new_chain_without_mutating_original | PASS |
| tests.test_event_chain.test_bind_event_return_rejects_terminal_double_bind | PASS |
| tests.test_event_chain.test_waiting_event_can_resume_with_return_history | PASS |
| tests.test_event_chain.test_stopped_event_sets_chain_state_to_stopped | PASS |

### W3Lgu · PASS

[JUnit](../repo_events/system_inspections/runs/a5afce18c1584ae99b8200312be5024b/W3Lgu/junit.xml)

| เคส | ผล |
|---|---|
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_dtml_builds_review_trace | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_dtml_reviews_unknown_and_cross_routes | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_dtml_reviews_yellow_risk | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_dtml_stops_red_risk_before_downstream_execution | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_dtml_waits_on_unclear_trace | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_lrc2_creates_checkpoint_preview | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_lrc2_detects_memory_record_phase | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_lrc2_missing_identity_creates_explicit_unknown | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_lrc2_records_route_stamp_and_identity | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_minimum_chain | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_psp2_classifies_w3db_and_w3db_append_as_cross_series | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_psp2_creates_route_stamp | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_psp2_generate_px_stamp_matches_route_package | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_psp2_infers_lrc2_route_from_memory | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_psp2_preserves_cross_route_for_review | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_psp2_preserves_unknown_route_for_review | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_psp2_resolve_node_returns_first_route_target | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_psp2_unwraps_redr_package_before_route_classification | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_redr_classifies_memory_event | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_redr_classifies_risk_event | PASS |
| tests.test_w3lgu_mfc_logic.TestW3LguMFCLogic.test_redr_preserves_identity_from_nested_request_payload | PASS |
| tests.test_w3lgu_operational.test_production_template_exposes_exactly_27_numbered_laws_and_six_rooms | PASS |
| tests.test_w3lgu_operational.test_px_notation_maps_horizontal_position_and_room_vertical_axis | PASS |
| tests.test_w3lgu_operational.test_operational_runtime_classifies_all_six_rooms[CAUSE:rain,ROOM:CA-CA] | PASS |
| tests.test_w3lgu_operational.test_operational_runtime_classifies_all_six_rooms[CAUSE:rain,RESULT:flood-CU] | PASS |
| tests.test_w3lgu_operational.test_operational_runtime_classifies_all_six_rooms[RESULT:stable-RE] | PASS |
| tests.test_w3lgu_operational.test_operational_runtime_classifies_all_six_rooms[SITUATION:offline-SI] | PASS |
| tests.test_w3lgu_operational.test_operational_runtime_classifies_all_six_rooms[APPEARANCE:latency-AP] | PASS |
| tests.test_w3lgu_operational.test_operational_runtime_classifies_all_six_rooms[EVENT:sync-EV] | PASS |
| tests.test_w3lgu_operational.test_operational_chain_performs_four_roles_and_records_every_stage | PASS |
| tests.test_w3lgu_operational.test_half_confidence_is_review_not_truth_or_failure | PASS |
| tests.test_w3lgu_operational.test_unresolved_marker_stops_but_is_still_recorded | PASS |
| tests.test_w3lgu_operational.test_lrc2_append_is_idempotent_and_hash_linked | PASS |
| tests.test_w3lgu_operational.test_explicit_px_must_match_room_and_confidence_must_be_valid | PASS |
| tests.test_w3lgu_operational.test_stable_derived_px_and_ids_make_replay_observable | PASS |

### Cross-X · PASS

[JUnit](../repo_events/system_inspections/runs/a5afce18c1584ae99b8200312be5024b/Cross-X/junit.xml)

| เคส | ผล |
|---|---|
| tests.test_cross_x_config.test_w3_config_bundle_covers_current_ecosystem | PASS |
| tests.test_cross_x_config.test_cross_x_plan_builds_full_non_mutating_chain | PASS |
| tests.test_cross_x_config.test_cross_x_rejects_unsupported_modes | PASS |
| tests.test_cross_x_config.test_cross_x_rejects_w3lgu_unsafe_cross_ids[foo,CHAIN_ID:evil] | PASS |
| tests.test_cross_x_config.test_cross_x_rejects_w3lgu_unsafe_cross_ids[foo\nCHAIN_ID:evil] | PASS |
| tests.test_cross_x_config.test_cross_x_rejects_w3lgu_unsafe_cross_ids[] | PASS |
| tests.test_cross_x_config.test_cross_x_request_is_immutable | PASS |
| tests.test_cross_x_config.test_event_chain_rejects_duplicate_system_handoffs | PASS |

### CROLL · PASS

[JUnit](../repo_events/system_inspections/runs/a5afce18c1584ae99b8200312be5024b/CROLL/junit.xml)

| เคส | ผล |
|---|---|
| croll.test_contracts.TestCrollContracts.test_all_schema_files_are_json_schema_2020_12 | PASS |
| croll.test_contracts.TestCrollContracts.test_boundary_requires_w3_scope_and_minimum_denies | PASS |
| croll.test_contracts.TestCrollContracts.test_contract_version_is_locked | PASS |
| croll.test_contracts.TestCrollContracts.test_dispatch_plan_cannot_enable_execution_or_mutation | PASS |
| croll.test_contracts.TestCrollContracts.test_dispatch_schema_reference_exists | PASS |
| croll.test_contracts.TestCrollContracts.test_nested_safety_permissions_must_remain_false | PASS |
| croll.test_contracts.TestCrollContracts.test_shipped_examples_satisfy_runtime_contracts | PASS |
| croll.test_cross_l_dispatcher.TestCrossLDispatcher.test_cross_code_dispatch_binds_plan_to_ecs_event | PASS |
| croll.test_cross_l_dispatcher.TestCrossLDispatcher.test_cross_code_dispatch_requires_trace_identity | PASS |
| croll.test_cross_l_dispatcher.TestCrossLDispatcher.test_dispatch_box_suggestion_falls_back_to_none | PASS |
| croll.test_cross_l_dispatcher.TestCrossLDispatcher.test_dispatch_can_include_read_only_box_suggestion | PASS |
| croll.test_cross_l_dispatcher.TestCrossLDispatcher.test_dispatch_invalid_px_requires_review | PASS |
| croll.test_cross_l_dispatcher.TestCrossLDispatcher.test_dispatch_px_1_1_rock_fast_patch | PASS |
| croll.test_cross_l_dispatcher.TestCrossLDispatcher.test_dispatch_px_2_1_jazz_adaptive_rule | PASS |
| croll.test_cross_l_dispatcher.TestCrossLDispatcher.test_dispatch_px_3_1_edm_runner | PASS |
| croll.test_cross_l_dispatcher.TestCrossLDispatcher.test_dispatch_unknown_px_requires_review | PASS |
| croll.test_cross_l_dispatcher.TestCrossLDispatcher.test_dispatch_with_paper_context_marker | PASS |

### Table-X · PASS

[JUnit](../repo_events/system_inspections/runs/a5afce18c1584ae99b8200312be5024b/Table-X/junit.xml)

| เคส | ผล |
|---|---|
| croll.test_table_x.TestTableX.test_invalid_px_format | PASS |
| croll.test_table_x.TestTableX.test_list_px_is_deterministic | PASS |
| croll.test_table_x.TestTableX.test_paper_context_marker | PASS |
| croll.test_table_x.TestTableX.test_parse_px_is_case_insensitive_and_whitespace_tolerant | PASS |
| croll.test_table_x.TestTableX.test_parse_px_rejects_lossy_or_unsafe_coordinates | PASS |
| croll.test_table_x.TestTableX.test_parse_px_string | PASS |
| croll.test_table_x.TestTableX.test_parse_px_tuple_and_list | PASS |
| croll.test_table_x.TestTableX.test_px_1_1_rock_fast_patch | PASS |
| croll.test_table_x.TestTableX.test_px_2_1_jazz_adaptive_rule | PASS |
| croll.test_table_x.TestTableX.test_px_3_1_edm_pulse_loop | PASS |
| croll.test_table_x.TestTableX.test_px_4_1_ballad_memory_note | PASS |
| croll.test_table_x.TestTableX.test_px_5_1_rnb_human_report | PASS |
| croll.test_table_x.TestTableX.test_px_6_1_string_knowledge_chain | PASS |
| croll.test_table_x.TestTableX.test_px_not_found_fallback | PASS |

### PX · PASS

[JUnit](../repo_events/system_inspections/runs/a5afce18c1584ae99b8200312be5024b/PX/junit.xml)

| เคส | ผล |
|---|---|
| tests.test_px_w3db_append_flow.test_px_anchor_from_five_line_is_immutable_and_reference_only | PASS |
| tests.test_px_w3db_append_flow.test_append_envelope_is_deterministic_and_append_only | PASS |
| tests.test_px_w3db_append_flow.test_append_px_to_w3db_creates_relation_records_and_idempotent_replay | PASS |
| tests.test_px_w3db_append_flow.test_append_envelope_to_w3db_rejects_duplicate_when_not_idempotent | PASS |
| tests.test_px_w3db_append_flow.test_w3_api_trace_plan_includes_px_and_append_envelope_without_mutation | PASS |

**ผู้จัดทำ** — Copilot-GM ผ่าน W3 runtime
**ผู้ดูแล** — BBX19
