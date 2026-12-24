# W3 Group A · ผลตรวจระบบย่อยเพิ่มเติม

| รายการ | ค่า |
|---|---|
| Name | W3 Group A Subsystem Inspection |
| Log time | 24 ธันวาคม 2569 เวลา 12:52 น. ICT |
| ID | W3-GROUP-A-SUBSYSTEM-INSPECTION-20261224 |
| Owner | BBX19 |
| Maker | ChatGPT / Codex |
| Branch ที่บันทึกรายงาน | `refactor/v0.2` |

## Body — ขอบเขตและผลตรวจ

ตรวจ 7 ระบบผ่าน Agent Workbench ด้วย `run_suite` ให้แต่ละชุดรัน pytest บนสำเนาซอร์สแยกกัน ใช้ snapshot ที่เริ่มจาก `dc9a16c` และมีไฟล์ที่อัปเดตภายหลัง ผลจึงอ้างอิงไฟล์ที่ Workbench ใช้ในรอบนี้ การยืนยันผลบน HEAD ของสาขาและการรันใน production ยังอยู่นอกขอบเขตของรอบนี้

| ระบบ | จุดอ้างอิง | ผ่าน | เวลา subprocess (วินาที) |
|---|---|---:|---:|
| W3-API | [w3_api/main.py](../w3_api/main.py) | 21 | 4.084 |
| W3DB | [src/w3db/append_flow.py](../src/w3db/append_flow.py) | 5 | 1.308 |
| EP_SIGNAL-Rytm | [protocol/EP_SIGNAL/rytm.py](../protocol/EP_SIGNAL/rytm.py) | 16 | 1.071 |
| File.void | [protocol/files_void/core.py](../protocol/files_void/core.py) | 5 | 1.015 |
| WX | [wx/engine_index.py](../wx/engine_index.py) | 12 | 1.645 |
| Hospitication | [tools/run_hospitication.py](../tools/run_hospitication.py) | 26 | 4.482 |
| G-State | [docs/governance/G_STATE_PAPER.md](../docs/governance/G_STATE_PAPER.md) | 5 | 1.167 |

รวม **90 เคสผ่าน** ในรอบนี้ ทั้ง 7 ชุดจบด้วย exit code 0 และมี failure, error และ skip อย่างละ 0 เวลาที่บันทึกรวมค่าเริ่ม subprocess และ pytest จำนวนเคสเป็นยอดของรอบนี้ ชุด PX → W3DB อาจซ้ำกับผลตรวจ PX ก่อนหน้า

## Movement — เส้นทางตรวจสอบ

### W3-API

`python -m pytest tests/test_w3_api_cross.py tests/test_w3_api_cross_plan.py tests/test_w3_api_ecs_boundary_diagnostic.py tests/test_w3_api_gateway.py tests/test_w3_api_mfc_integration.py tests/test_w3_api_orchestration_bridge.py -q -o addopts=`

ผลรายเคสจาก JUnit (21 ผ่าน)

- `test_w3_cross_returns_traceable_five_line_packet`
- `test_w3_cross_defaults_to_observe_and_auto_target`
- `test_w3_cross_does_not_mutate_w3db_store`
- `test_w3_cross_validates_required_fields`
- `test_w3_cross_rejects_empty_intent`
- `test_w3_cross_encodes_packet_delimiters_from_external_input`
- `test_w3_cross_plan_valid_px_returns_dispatch_plan`
- `test_w3_cross_plan_px_format_with_prefix`
- `test_w3_cross_plan_invalid_px_returns_review_plan`
- `test_w3_cross_plan_missing_px_is_validation_error`
- `test_w3_cross_plan_with_paper_context_marker`
- `test_api_accepts_inspection_intent_but_does_not_claim_execution`
- `test_ecs_can_plan_handoffs_but_is_not_an_executor`
- `test_health_endpoint_reports_online_without_mutation`
- `test_root_main_reuses_canonical_app`
- `test_w3_cross_accepts_minimal_request_and_returns_gateway_contract`
- `test_w3_cross_keeps_focus_inside_payload_trace`
- `test_api_packet_reaches_lrc2_checkpoint_without_persistence`
- `test_bridge_denies_unauthorized_execution`
- `test_bridge_correlates_host_result_and_ecs_returns`
- `test_bridge_keeps_human_waiting_visible`

### W3DB

`python -m pytest tests/test_px_w3db_append_flow.py -q -o addopts=`

ผลรายเคสจาก JUnit (5 ผ่าน)

- `test_px_anchor_from_five_line_is_immutable_and_reference_only`
- `test_append_envelope_is_deterministic_and_append_only`
- `test_append_px_to_w3db_creates_relation_records_and_idempotent_replay`
- `test_append_envelope_to_w3db_rejects_duplicate_when_not_idempotent`
- `test_w3_api_trace_plan_includes_px_and_append_envelope_without_mutation`

### EP_SIGNAL-Rytm

`python -m pytest tests/test_ep_signal_rytm.py protocol/EP_SIGNAL/test_ep_signal_integration.py -q -o addopts=`

ผลรายเคสจาก JUnit (16 ผ่าน)

- `test_rytm_signal_round_trips_binary_and_keeps_meta_tokens`
- `test_ep_signal_can_be_exposed_as_immutable_rytm_packet`
- `test_rytm_preview_is_non_mutating_and_reversible`
- `test_rytm_rejects_invalid_or_non_reversible_packets`
- `test_basic_encode_decode`
- `test_failure_invalid_header`
- `test_failure_missing_payload`
- `test_failure_unknown_format`
- `test_failure_wrong_verify`
- `test_group_a_basic`
- `test_group_b_alternating`
- `test_group_c_repeated_blocks`
- `test_group_d_example`
- `test_mpcp_interop`
- `test_roundtrip_random_binary`
- `test_w3lgu_interop`

### File.void

`python -m pytest tests/test_file_void_tool.py -q -o addopts=`

ผลรายเคสจาก JUnit (5 ผ่าน)

- `test_file_void_manifest_preserves_source_and_creates_temporary_artifact`
- `test_file_void_rejects_manifest_before_resolve`
- `test_file_void_save_is_handoff_not_direct_write`
- `test_mpcp_adapter_can_call_file_void_from_context`
- `test_mpcp_pillar_stage_shape_returns_success_payload`

### WX

`python -m pytest wx/test_engine_index.py tests/test_box_integration.py -q -o addopts=`

ผลรายเคสจาก JUnit (12 ผ่าน)

- `test_combined_filters_return_only_matching_reference`
- `test_indexor_never_grants_copy_or_execution`
- `test_portdc_exports_data_without_writing`
- `test_portdc_rejects_unknown_template`
- `test_registry_is_valid_and_paths_exist`
- `test_registry_rejects_front_matter_drift`
- `test_registry_rejects_repository_escape`
- `test_search_by_px_is_normalized_and_deterministic`
- `test_box_registry_is_readable_and_validated`
- `test_cross_plan_can_include_box_suggestion_without_new_authority`
- `test_cross_plan_preserves_default_response_when_box_is_not_requested`
- `test_cross_plan_unknown_px_returns_null_suggestion_and_review`

### Hospitication

`python -m pytest tests/test_hospitication_cli.py tests/test_hospitication_core.py tests/test_hospitication_observation_scope.py tests/test_hospitication_runner.py -q -o addopts=`

ผลรายเคสจาก JUnit (26 ผ่าน)

- `test_cli_json_stdout`
- `test_cli_output_file`
- `test_observer_is_read_only_and_deterministic`
- `test_signal_envelope_and_node_are_immutable`
- `test_report_pipeline_emits_deterministic_json_and_markdown`
- `test_detector_and_recovery_boundaries_do_not_diagnose_or_mutate`
- `test_binary_and_external_prototype_do_not_change_w3_metrics`
- `test_scope_boundaries_are_exact_and_overrides_reach_analyzers`
- `test_symlinks_are_not_observed_and_large_files_are_counted`
- `test_missing_root_is_not_a_successful_empty_scan`
- `test_non_python_code_cannot_dilute_python_import_metric`
- `test_single_snapshot_does_not_claim_temporal_oscillation`
- `test_semantic_and_replay_terms_reach_metric_evidence`
- `test_cli_scope_and_prototype_opt_in_are_explicit`
- `test_invalid_exclusions_are_rejected[..]`
- `test_invalid_exclusions_are_rejected[/tmp]`
- `test_invalid_exclusions_are_rejected[.]`
- `test_invalid_exclusions_are_rejected[a/../../b]`
- `test_invalid_exclusions_are_rejected[a\\b]`
- `test_invalid_file_limits_are_rejected[0]`
- `test_invalid_file_limits_are_rejected[-1]`
- `test_invalid_file_limits_are_rejected[True]`
- `test_hospitication_runner_is_callable_and_read_only`
- `test_runner_exposes_partial_coverage_even_without_pressure_warnings[file]`
- `test_runner_exposes_partial_coverage_even_without_pressure_warnings[directory]`
- `test_runner_exposes_partial_coverage_even_without_pressure_warnings[both]`

### G-State

`python -m pytest tests/test_g_state_foundation.py -q -o addopts=`

ผลรายเคสจาก JUnit (5 ผ่าน)

- `test_g_state_paper_defines_awareness_not_execution`
- `test_g_state_paper_declares_canonical_states_and_integration_boundaries`
- `test_g_state_examples_are_human_readable_and_non_runtime`
- `test_v0_2_to_v0_3_readiness_locks_truth_and_gateway_boundaries`
- `test_g_state_culture_link_is_advisory_context_not_authority`


## ส่วนที่ยังต้องตรวจ

- ความครอบคลุมของเครื่องมือ Agent Workbench ตามรายการประกาศ
- ผลของกลุ่ม B และ C ตามขอบเขตของแต่ละกลุ่ม

งานก่อนหน้าอยู่ใน [รายงาน Cross-X / Cross-L](W3_GROUP_A_CROSS_ROUTES_20261224_TH.md)
