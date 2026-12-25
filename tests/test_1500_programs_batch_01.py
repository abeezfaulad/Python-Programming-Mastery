"""Import and behavior coverage for the 150 application expansion."""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = [
    ROOT / "applications" / "finance_planning" / "liquidity_runway.py",
    ROOT / "applications" / "finance_planning" / "debt_snowball_schedule.py",
    ROOT / "applications" / "finance_planning" / "savings_rate_report.py",
    ROOT / "applications" / "finance_planning" / "cash_conversion_cycle.py",
    ROOT / "applications" / "finance_planning" / "unit_economics_report.py",
    ROOT / "applications" / "finance_planning" / "loan_refinance_compare.py",
    ROOT / "applications" / "finance_planning" / "portfolio_allocation_drift.py",
    ROOT / "applications" / "finance_planning" / "invoice_payment_match.py",
    ROOT / "applications" / "finance_planning" / "budget_envelope_audit.py",
    ROOT / "applications" / "finance_planning" / "monthly_variance_bridge.py",
    ROOT / "applications" / "learning_science" / "spaced_recall_calendar.py",
    ROOT / "applications" / "learning_science" / "mastery_threshold_tracker.py",
    ROOT / "applications" / "learning_science" / "assessment_blueprint.py",
    ROOT / "applications" / "learning_science" / "learning_objective_mapper.py",
    ROOT / "applications" / "learning_science" / "study_interval_optimizer.py",
    ROOT / "applications" / "learning_science" / "question_difficulty_profile.py",
    ROOT / "applications" / "learning_science" / "concept_prerequisite_graph.py",
    ROOT / "applications" / "learning_science" / "revision_coverage_report.py",
    ROOT / "applications" / "learning_science" / "feedback_latency_audit.py",
    ROOT / "applications" / "learning_science" / "practice_streak_analysis.py",
    ROOT / "applications" / "language_engineering" / "token_frequency_profile.py",
    ROOT / "applications" / "language_engineering" / "unicode_normalization_audit.py",
    ROOT / "applications" / "language_engineering" / "sentence_boundary_report.py",
    ROOT / "applications" / "language_engineering" / "readability_grade_estimator.py",
    ROOT / "applications" / "language_engineering" / "phoneme_inventory_counter.py",
    ROOT / "applications" / "language_engineering" / "lexicon_coverage_report.py",
    ROOT / "applications" / "language_engineering" / "translation_key_auditor.py",
    ROOT / "applications" / "language_engineering" / "locale_fallback_resolver.py",
    ROOT / "applications" / "language_engineering" / "text_alignment_score.py",
    ROOT / "applications" / "language_engineering" / "glossary_consistency_check.py",
    ROOT / "applications" / "data_observability" / "freshness_sla_monitor.py",
    ROOT / "applications" / "data_observability" / "schema_evolution_report.py",
    ROOT / "applications" / "data_observability" / "null_drift_detector.py",
    ROOT / "applications" / "data_observability" / "distribution_shift_summary.py",
    ROOT / "applications" / "data_observability" / "duplicate_key_audit.py",
    ROOT / "applications" / "data_observability" / "late_arrival_report.py",
    ROOT / "applications" / "data_observability" / "partition_balance_check.py",
    ROOT / "applications" / "data_observability" / "metric_threshold_monitor.py",
    ROOT / "applications" / "data_observability" / "dataset_lineage_map.py",
    ROOT / "applications" / "data_observability" / "ingestion_volume_forecast.py",
    ROOT / "applications" / "work_management" / "capacity_allocation.py",
    ROOT / "applications" / "work_management" / "deadline_risk_score.py",
    ROOT / "applications" / "work_management" / "handoff_queue_report.py",
    ROOT / "applications" / "work_management" / "blocked_work_audit.py",
    ROOT / "applications" / "work_management" / "meeting_load_report.py",
    ROOT / "applications" / "work_management" / "focus_time_budget.py",
    ROOT / "applications" / "work_management" / "priority_score_calculator.py",
    ROOT / "applications" / "work_management" / "cycle_time_summary.py",
    ROOT / "applications" / "work_management" / "work_in_progress_limit.py",
    ROOT / "applications" / "work_management" / "weekly_commitment_check.py",
    ROOT / "applications" / "customer_intelligence" / "cohort_retention_curve.py",
    ROOT / "applications" / "customer_intelligence" / "customer_lifetime_value.py",
    ROOT / "applications" / "customer_intelligence" / "churn_risk_segmenter.py",
    ROOT / "applications" / "customer_intelligence" / "support_contact_rate.py",
    ROOT / "applications" / "customer_intelligence" / "repeat_purchase_interval.py",
    ROOT / "applications" / "customer_intelligence" / "customer_health_score.py",
    ROOT / "applications" / "customer_intelligence" / "feedback_topic_counter.py",
    ROOT / "applications" / "customer_intelligence" / "service_recovery_tracker.py",
    ROOT / "applications" / "customer_intelligence" / "segment_migration_report.py",
    ROOT / "applications" / "customer_intelligence" / "customer_value_tiers.py",
    ROOT / "applications" / "project_controls" / "critical_path_calculator.py",
    ROOT / "applications" / "project_controls" / "schedule_float_report.py",
    ROOT / "applications" / "project_controls" / "earned_value_summary.py",
    ROOT / "applications" / "project_controls" / "milestone_confidence_score.py",
    ROOT / "applications" / "project_controls" / "risk_register_ranker.py",
    ROOT / "applications" / "project_controls" / "change_impact_matrix.py",
    ROOT / "applications" / "project_controls" / "dependency_cycle_audit.py",
    ROOT / "applications" / "project_controls" / "resource_leveling_plan.py",
    ROOT / "applications" / "project_controls" / "scope_change_log.py",
    ROOT / "applications" / "project_controls" / "project_gate_checklist.py",
    ROOT / "applications" / "source_quality" / "python_complexity_estimator.py",
    ROOT / "applications" / "source_quality" / "function_inventory.py",
    ROOT / "applications" / "source_quality" / "import_cycle_detector.py",
    ROOT / "applications" / "source_quality" / "docstring_coverage.py",
    ROOT / "applications" / "source_quality" / "test_coverage_mapper.py",
    ROOT / "applications" / "source_quality" / "source_encoding_audit.py",
    ROOT / "applications" / "source_quality" / "unsafe_eval_scanner.py",
    ROOT / "applications" / "source_quality" / "dependency_layer_audit.py",
    ROOT / "applications" / "source_quality" / "public_api_inventory.py",
    ROOT / "applications" / "source_quality" / "dead_constant_finder.py",
    ROOT / "applications" / "climate_tools" / "heating_degree_days.py",
    ROOT / "applications" / "climate_tools" / "cooling_degree_days.py",
    ROOT / "applications" / "climate_tools" / "rainfall_runoff_estimator.py",
    ROOT / "applications" / "climate_tools" / "solar_panel_yield.py",
    ROOT / "applications" / "climate_tools" / "water_stress_index.py",
    ROOT / "applications" / "climate_tools" / "carbon_intensity_report.py",
    ROOT / "applications" / "climate_tools" / "heat_index_estimator.py",
    ROOT / "applications" / "climate_tools" / "wind_power_estimator.py",
    ROOT / "applications" / "climate_tools" / "drought_monitor.py",
    ROOT / "applications" / "climate_tools" / "emissions_pathway_gap.py",
    ROOT / "applications" / "board_games" / "connect_four_state.py",
    ROOT / "applications" / "board_games" / "checkers_piece_counter.py",
    ROOT / "applications" / "board_games" / "chess_material_balance.py",
    ROOT / "applications" / "board_games" / "sudoku_candidate_count.py",
    ROOT / "applications" / "board_games" / "boggle_word_path.py",
    ROOT / "applications" / "board_games" / "reversi_legal_moves.py",
    ROOT / "applications" / "board_games" / "nim_optimal_move.py",
    ROOT / "applications" / "board_games" / "tic_tac_toe_state.py",
    ROOT / "applications" / "board_games" / "game_score_standings.py",
    ROOT / "applications" / "board_games" / "round_robin_scheduler.py",
    ROOT / "applications" / "model_evaluation" / "binary_confusion_matrix.py",
    ROOT / "applications" / "model_evaluation" / "regression_residual_report.py",
    ROOT / "applications" / "model_evaluation" / "classification_thresholds.py",
    ROOT / "applications" / "model_evaluation" / "calibration_error_bins.py",
    ROOT / "applications" / "model_evaluation" / "ranking_precision_at_k.py",
    ROOT / "applications" / "model_evaluation" / "feature_drift_score.py",
    ROOT / "applications" / "model_evaluation" / "prediction_interval_width.py",
    ROOT / "applications" / "model_evaluation" / "cross_validation_fold_plan.py",
    ROOT / "applications" / "model_evaluation" / "class_imbalance_report.py",
    ROOT / "applications" / "model_evaluation" / "model_latency_budget.py",
    ROOT / "applications" / "security_audit" / "password_entropy_estimator.py",
    ROOT / "applications" / "security_audit" / "file_integrity_manifest.py",
    ROOT / "applications" / "security_audit" / "tls_certificate_inventory.py",
    ROOT / "applications" / "security_audit" / "security_header_policy.py",
    ROOT / "applications" / "security_audit" / "privilege_delta_report.py",
    ROOT / "applications" / "security_audit" / "secret_exposure_scanner.py",
    ROOT / "applications" / "security_audit" / "login_failure_window.py",
    ROOT / "applications" / "security_audit" / "dependency_advisory_match.py",
    ROOT / "applications" / "security_audit" / "audit_event_chain.py",
    ROOT / "applications" / "security_audit" / "incident_duration_report.py",
    ROOT / "applications" / "api_operations" / "http_retry_policy.py",
    ROOT / "applications" / "api_operations" / "pagination_cursor_validator.py",
    ROOT / "applications" / "api_operations" / "rate_limit_budget.py",
    ROOT / "applications" / "api_operations" / "request_payload_guard.py",
    ROOT / "applications" / "api_operations" / "response_latency_summary.py",
    ROOT / "applications" / "api_operations" / "idempotency_registry.py",
    ROOT / "applications" / "api_operations" / "webhook_delivery_audit.py",
    ROOT / "applications" / "api_operations" / "api_version_compatibility.py",
    ROOT / "applications" / "api_operations" / "origin_policy_matcher.py",
    ROOT / "applications" / "api_operations" / "endpoint_error_budget.py",
    ROOT / "applications" / "database_admin" / "foreign_key_orphan_report.py",
    ROOT / "applications" / "database_admin" / "index_selectivity_estimator.py",
    ROOT / "applications" / "database_admin" / "query_plan_cost_compare.py",
    ROOT / "applications" / "database_admin" / "migration_dependency_order.py",
    ROOT / "applications" / "database_admin" / "connection_pool_budget.py",
    ROOT / "applications" / "database_admin" / "backup_freshness_audit.py",
    ROOT / "applications" / "database_admin" / "table_growth_forecast.py",
    ROOT / "applications" / "database_admin" / "dead_letter_replay_plan.py",
    ROOT / "applications" / "database_admin" / "transaction_retry_schedule.py",
    ROOT / "applications" / "database_admin" / "retention_cutoff_report.py",
    ROOT / "applications" / "network_analysis" / "ipv4_subnet_calculator.py",
    ROOT / "applications" / "network_analysis" / "cidr_overlap_detector.py",
    ROOT / "applications" / "network_analysis" / "latency_percentile_report.py",
    ROOT / "applications" / "network_analysis" / "jitter_calculator.py",
    ROOT / "applications" / "network_analysis" / "packet_loss_window.py",
    ROOT / "applications" / "network_analysis" / "bandwidth_headroom.py",
    ROOT / "applications" / "network_analysis" / "dns_ttl_audit.py",
    ROOT / "applications" / "network_analysis" / "firewall_rule_matcher.py",
    ROOT / "applications" / "network_analysis" / "endpoint_inventory_diff.py",
    ROOT / "applications" / "network_analysis" / "network_capacity_forecast.py",
]


def _load(path):
    spec = importlib.util.spec_from_file_location("batch_" + path.stem, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_all_added_programs_import_and_run():
    assert len(FILES) == 150
    for path in FILES:
        module = _load(path)
        assert callable(module.run) and module.run({}) is not None


def test_largest_remainder_allocation():
    result = _load(
        ROOT / "applications" / "finance_planning" / "unit_economics_report.py"
    ).run({"weights": {"a": 1, "b": 1, "c": 1}, "units": 10})
    assert sum(result.values()) == 10


def test_cycle_detection():
    result = _load(
        ROOT / "applications" / "project_controls" / "change_impact_matrix.py"
    ).run({"dependencies": {"a": ["b"], "b": ["a"]}})
    assert result["has_cycle"]
