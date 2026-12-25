"""Import and behavior tests for the systems and computing batch."""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = [
    ROOT / "applications" / "database_engineering" / "migration_dependency_map.py",
    ROOT / "applications" / "database_engineering" / "index_candidate_ranker.py",
    ROOT / "applications" / "database_engineering" / "bind_parameter_checker.py",
    ROOT / "applications" / "database_engineering" / "pool_capacity_estimator.py",
    ROOT / "applications" / "database_engineering" / "backup_checksum_auditor.py",
    ROOT / "applications" / "database_engineering" / "schema_field_diff.py",
    ROOT / "applications" / "database_engineering" / "deterministic_seed_selector.py",
    ROOT
    / "applications"
    / "database_engineering"
    / "transaction_backoff_calculator.py",
    ROOT / "applications" / "database_engineering" / "retention_policy_report.py",
    ROOT / "applications" / "database_engineering" / "storage_growth_projection.py",
    ROOT / "applications" / "platform_ops" / "process_snapshot_report.py",
    ROOT / "applications" / "platform_ops" / "disk_exhaustion_forecast.py",
    ROOT / "applications" / "platform_ops" / "service_prerequisite_checker.py",
    ROOT / "applications" / "platform_ops" / "log_retention_scheduler.py",
    ROOT / "applications" / "platform_ops" / "environment_key_auditor.py",
    ROOT / "applications" / "platform_ops" / "permission_mode_report.py",
    ROOT / "applications" / "platform_ops" / "cron_field_validator.py",
    ROOT / "applications" / "platform_ops" / "directory_size_inventory.py",
    ROOT / "applications" / "platform_ops" / "archive_manifest_checker.py",
    ROOT / "applications" / "platform_ops" / "availability_objective_report.py",
    ROOT / "applications" / "release_engineering" / "version_order_validator.py",
    ROOT / "applications" / "release_engineering" / "release_note_compiler.py",
    ROOT / "applications" / "release_engineering" / "tag_sequence_auditor.py",
    ROOT / "applications" / "release_engineering" / "license_notice_inventory.py",
    ROOT / "applications" / "release_engineering" / "dependency_pin_checker.py",
    ROOT / "applications" / "release_engineering" / "config_drift_detector.py",
    ROOT / "applications" / "release_engineering" / "dotenv_duplicate_finder.py",
    ROOT / "applications" / "release_engineering" / "api_compatibility_auditor.py",
    ROOT / "applications" / "release_engineering" / "schema_required_fields.py",
    ROOT / "applications" / "release_engineering" / "artifact_checksum_builder.py",
    ROOT / "applications" / "numerical_methods" / "composite_trapezoid_integrator.py",
    ROOT / "applications" / "numerical_methods" / "bracketed_bisection_solver.py",
    ROOT / "applications" / "numerical_methods" / "rectangular_matrix_transposer.py",
    ROOT / "applications" / "numerical_methods" / "piecewise_linear_interpolator.py",
    ROOT / "applications" / "numerical_methods" / "signal_rms_analyzer.py",
    ROOT / "applications" / "numerical_methods" / "exponential_smoother.py",
    ROOT / "applications" / "numerical_methods" / "monte_carlo_pi.py",
    ROOT / "applications" / "numerical_methods" / "uncertainty_combiner.py",
    ROOT / "applications" / "numerical_methods" / "bootstrap_sample_generator.py",
    ROOT / "applications" / "numerical_methods" / "standard_score_report.py",
    ROOT / "applications" / "personal_workflows" / "monthly_budget_book.py",
    ROOT / "applications" / "personal_workflows" / "reading_velocity_log.py",
    ROOT / "applications" / "personal_workflows" / "household_asset_register.py",
    ROOT / "applications" / "personal_workflows" / "study_block_allocator.py",
    ROOT / "applications" / "personal_workflows" / "recipe_batch_costing.py",
    ROOT / "applications" / "personal_workflows" / "volunteer_roster_planner.py",
    ROOT / "applications" / "personal_workflows" / "book_loan_register.py",
    ROOT / "applications" / "personal_workflows" / "backup_snapshot_catalog.py",
    ROOT / "applications" / "personal_workflows" / "garden_job_calendar.py",
    ROOT / "applications" / "personal_workflows" / "subscription_renewal_audit.py",
    ROOT / "applications" / "manufacturing_ops" / "first_pass_yield_report.py",
    ROOT / "applications" / "manufacturing_ops" / "downtime_reason_summary.py",
    ROOT / "applications" / "manufacturing_ops" / "work_order_ranker.py",
    ROOT / "applications" / "manufacturing_ops" / "batch_traceability_auditor.py",
    ROOT / "applications" / "manufacturing_ops" / "scrap_cost_report.py",
    ROOT / "applications" / "manufacturing_ops" / "machine_capacity_estimator.py",
    ROOT / "applications" / "manufacturing_ops" / "quality_hold_tracker.py",
    ROOT / "applications" / "manufacturing_ops" / "shift_output_comparison.py",
    ROOT / "applications" / "manufacturing_ops" / "material_shortage_detector.py",
    ROOT / "applications" / "manufacturing_ops" / "maintenance_due_calculator.py",
    ROOT / "applications" / "civic_administration" / "permit_application_queue.py",
    ROOT / "applications" / "civic_administration" / "service_request_sla_audit.py",
    ROOT / "applications" / "civic_administration" / "community_asset_register.py",
    ROOT / "applications" / "civic_administration" / "grant_spend_tracker.py",
    ROOT / "applications" / "civic_administration" / "venue_capacity_checker.py",
    ROOT / "applications" / "civic_administration" / "inspection_followup_report.py",
    ROOT / "applications" / "civic_administration" / "caseworkload_balancer.py",
    ROOT / "applications" / "civic_administration" / "facility_booking_conflicts.py",
    ROOT / "applications" / "civic_administration" / "response_time_distribution.py",
    ROOT / "applications" / "civic_administration" / "records_expiry_report.py",
    ROOT / "applications" / "finance_operations" / "invoice_aging_buckets.py",
    ROOT / "applications" / "finance_operations" / "weekly_cash_position.py",
    ROOT / "applications" / "finance_operations" / "payment_waterfall_allocator.py",
    ROOT / "applications" / "finance_operations" / "ledger_reconciliation_report.py",
    ROOT / "applications" / "finance_operations" / "expense_policy_checker.py",
    ROOT
    / "applications"
    / "finance_operations"
    / "progressive_withholding_estimator.py",
    ROOT / "applications" / "finance_operations" / "budget_commitment_audit.py",
    ROOT / "applications" / "finance_operations" / "vendor_concentration_report.py",
    ROOT / "applications" / "finance_operations" / "receivables_priority_queue.py",
    ROOT / "applications" / "finance_operations" / "currency_net_exposure.py",
    ROOT
    / "applications"
    / "academic_administration"
    / "course_requirement_completion.py",
    ROOT / "applications" / "academic_administration" / "assessment_weight_auditor.py",
    ROOT / "applications" / "academic_administration" / "classroom_seat_allocator.py",
    ROOT / "applications" / "academic_administration" / "feedback_queue_ranker.py",
    ROOT / "applications" / "academic_administration" / "scholarship_rule_checker.py",
    ROOT / "applications" / "academic_administration" / "lab_checkout_register.py",
    ROOT / "applications" / "academic_administration" / "exam_schedule_conflicts.py",
    ROOT / "applications" / "academic_administration" / "student_progress_flags.py",
    ROOT / "applications" / "academic_administration" / "faculty_hours_balancer.py",
    ROOT / "applications" / "academic_administration" / "course_delivery_cost.py",
    ROOT / "applications" / "sustainability_metrics" / "waste_diversion_calculator.py",
    ROOT / "applications" / "sustainability_metrics" / "water_intensity_report.py",
    ROOT / "applications" / "sustainability_metrics" / "fleet_emission_summary.py",
    ROOT / "applications" / "sustainability_metrics" / "building_energy_baseline.py",
    ROOT
    / "applications"
    / "sustainability_metrics"
    / "recycling_contamination_check.py",
    ROOT / "applications" / "sustainability_metrics" / "tree_survival_dashboard.py",
    ROOT / "applications" / "sustainability_metrics" / "food_waste_costing.py",
    ROOT / "applications" / "sustainability_metrics" / "renewable_capacity_factor.py",
    ROOT / "applications" / "sustainability_metrics" / "journey_carbon_estimator.py",
    ROOT / "applications" / "sustainability_metrics" / "target_gap_analyzer.py",
]


def test_all_new_programs_import_and_run():
    assert len(FILES) == 100
    for path in FILES:
        spec = importlib.util.spec_from_file_location("milestone_" + path.stem, path)
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        assert callable(module.run) and module.run({}) is not None


def test_interval_conflict_detection():
    path = ROOT / "applications" / "numerical_methods" / "monte_carlo_pi.py"
    spec = importlib.util.spec_from_file_location("overlap_check", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.run({"intervals": [[0, 4], [3, 6], [7, 9]]})["count"] == 1


def test_weighted_mean_calculation():
    path = ROOT / "applications" / "database_engineering" / "index_candidate_ranker.py"
    spec = importlib.util.spec_from_file_location("weighted_check", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert (
        module.run(
            {"records": [{"value": 10, "weight": 1}, {"value": 20, "weight": 3}]}
        )["weighted_mean"]
        == 17.5
    )
