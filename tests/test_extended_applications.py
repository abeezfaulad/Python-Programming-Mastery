"""Import and behavior tests for the 97 newly added applications."""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NEW_FILES = [
    ROOT / "applications" / "healthcare_admin" / "appointment_gap_report.py",
    ROOT / "applications" / "healthcare_admin" / "clinic_queue_estimator.py",
    ROOT / "applications" / "healthcare_admin" / "medical_inventory_reorder.py",
    ROOT / "applications" / "healthcare_admin" / "staff_shift_coverage.py",
    ROOT / "applications" / "healthcare_admin" / "patient_feedback_topics.py",
    ROOT / "applications" / "healthcare_admin" / "clinic_invoice_balance.py",
    ROOT / "applications" / "healthcare_admin" / "appointment_reminder_queue.py",
    ROOT / "applications" / "healthcare_admin" / "clinic_room_utilization.py",
    ROOT / "applications" / "healthcare_admin" / "referral_status_dashboard.py",
    ROOT / "applications" / "healthcare_admin" / "service_capacity_planner.py",
    ROOT / "applications" / "energy" / "electricity_bill_estimator.py",
    ROOT / "applications" / "energy" / "solar_daily_yield_estimator.py",
    ROOT / "applications" / "energy" / "energy_intensity_report.py",
    ROOT / "applications" / "energy" / "peak_demand_window.py",
    ROOT / "applications" / "energy" / "carbon_emissions_estimator.py",
    ROOT / "applications" / "energy" / "battery_runtime_estimator.py",
    ROOT / "applications" / "energy" / "power_factor_corrector.py",
    ROOT / "applications" / "energy" / "utility_meter_anomaly.py",
    ROOT / "applications" / "energy" / "charging_session_cost.py",
    ROOT / "applications" / "energy" / "renewable_mix_report.py",
    ROOT / "applications" / "agriculture" / "crop_calendar_scheduler.py",
    ROOT / "applications" / "agriculture" / "harvest_loss_estimator.py",
    ROOT / "applications" / "agriculture" / "farm_input_costing.py",
    ROOT / "applications" / "agriculture" / "soil_sample_summary.py",
    ROOT / "applications" / "agriculture" / "livestock_feed_planner.py",
    ROOT / "applications" / "agriculture" / "produce_grade_distribution.py",
    ROOT / "applications" / "agriculture" / "field_yield_comparator.py",
    ROOT / "applications" / "agriculture" / "pesticide_application_log.py",
    ROOT / "applications" / "events" / "event_budget_variance.py",
    ROOT / "applications" / "events" / "event_registration_capacity.py",
    ROOT / "applications" / "events" / "event_run_of_show.py",
    ROOT / "applications" / "events" / "vendor_payment_tracker.py",
    ROOT / "applications" / "events" / "event_feedback_score.py",
    ROOT / "applications" / "events" / "session_room_allocator.py",
    ROOT / "applications" / "events" / "event_task_deadline_report.py",
    ROOT / "applications" / "events" / "sponsor_deliverable_audit.py",
    ROOT / "applications" / "events" / "event_transport_manifest.py",
    ROOT / "applications" / "ecommerce" / "cart_abandonment_report.py",
    ROOT / "applications" / "ecommerce" / "product_margin_calculator.py",
    ROOT / "applications" / "ecommerce" / "discount_stack_validator.py",
    ROOT / "applications" / "ecommerce" / "order_fulfillment_queue.py",
    ROOT / "applications" / "ecommerce" / "return_rate_by_sku.py",
    ROOT / "applications" / "ecommerce" / "product_catalog_completeness.py",
    ROOT / "applications" / "ecommerce" / "coupon_redemption_summary.py",
    ROOT / "applications" / "ecommerce" / "shipping_fee_estimator.py",
    ROOT / "applications" / "ecommerce" / "stockout_risk_report.py",
    ROOT / "applications" / "ecommerce" / "order_reconciliation.py",
    ROOT / "applications" / "logistics" / "vehicle_fuel_efficiency.py",
    ROOT / "applications" / "logistics" / "delivery_window_planner.py",
    ROOT / "applications" / "logistics" / "fleet_maintenance_due.py",
    ROOT / "applications" / "logistics" / "shipment_weight_audit.py",
    ROOT / "applications" / "logistics" / "route_distance_summary.py",
    ROOT / "applications" / "logistics" / "delivery_success_rate.py",
    ROOT / "applications" / "logistics" / "dispatch_manifest_builder.py",
    ROOT / "applications" / "logistics" / "freight_cost_allocator.py",
    ROOT / "applications" / "logistics" / "warehouse_pick_path.py",
    ROOT / "applications" / "logistics" / "delivery_delay_analyzer.py",
    ROOT / "applications" / "media" / "subtitle_timing_validator.py",
    ROOT / "applications" / "media" / "audio_loudness_summary.py",
    ROOT / "applications" / "media" / "video_render_time_estimator.py",
    ROOT / "applications" / "media" / "media_asset_manifest.py",
    ROOT / "applications" / "media" / "podcast_episode_scheduler.py",
    ROOT / "applications" / "media" / "image_dimension_audit.py",
    ROOT / "applications" / "media" / "transcript_speaker_index.py",
    ROOT / "applications" / "media" / "content_release_calendar.py",
    ROOT / "applications" / "media" / "video_aspect_ratio_report.py",
    ROOT / "applications" / "media" / "media_storage_forecast.py",
    ROOT / "applications" / "education_tools" / "exam_seating_allocator.py",
    ROOT / "applications" / "education_tools" / "assignment_late_submission_report.py",
    ROOT / "applications" / "education_tools" / "course_prerequisite_validator.py",
    ROOT / "applications" / "education_tools" / "class_attendance_summary.py",
    ROOT / "applications" / "education_tools" / "question_bank_balance.py",
    ROOT / "applications" / "education_tools" / "study_session_planner.py",
    ROOT / "applications" / "education_tools" / "certificate_eligibility_checker.py",
    ROOT / "applications" / "education_tools" / "learning_objective_coverage.py",
    ROOT / "applications" / "education_tools" / "classroom_resource_scheduler.py",
    ROOT / "applications" / "education_tools" / "grade_boundary_analyzer.py",
    ROOT / "applications" / "research" / "experiment_run_comparator.py",
    ROOT / "applications" / "research" / "dataset_split_auditor.py",
    ROOT / "applications" / "research" / "confidence_interval_mean.py",
    ROOT / "applications" / "research" / "citation_key_generator.py",
    ROOT / "applications" / "research" / "survey_response_cleaner.py",
    ROOT / "applications" / "research" / "missing_data_profile.py",
    ROOT / "applications" / "research" / "study_sample_size_summary.py",
    ROOT / "applications" / "research" / "research_task_tracker.py",
    ROOT / "applications" / "research" / "bibliography_duplicate_finder.py",
    ROOT / "applications" / "research" / "metric_regression_report.py",
    ROOT / "applications" / "data_quality" / "schema_required_field_check.py",
    ROOT / "applications" / "data_quality" / "numeric_range_validator.py",
    ROOT / "applications" / "data_quality" / "date_format_auditor.py",
    ROOT / "applications" / "data_quality" / "duplicate_record_detector.py",
    ROOT / "applications" / "data_quality" / "categorical_value_profiler.py",
    ROOT / "applications" / "data_quality" / "whitespace_normalizer.py",
    ROOT / "applications" / "data_quality" / "foreign_key_integrity_check.py",
    ROOT / "applications" / "data_quality" / "csv_row_width_auditor.py",
    ROOT / "applications" / "data_quality" / "outlier_iqr_report.py",
    ROOT / "applications" / "data_quality" / "null_rate_dashboard.py",
]


def load(path):
    spec = importlib.util.spec_from_file_location("suite_" + path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_all_97_new_applications_import_and_expose_run():
    assert len(NEW_FILES) == 97
    assert all(path.is_file() for path in NEW_FILES)
    assert all(callable(load(path).run) for path in NEW_FILES)


def test_solar_yield_estimate():
    assert (
        load(ROOT / "applications/energy/solar_daily_yield_estimator.py").run(
            {"capacity_kw": 5, "sun_hours": 4, "efficiency": 0.8}
        )
        == 16
    )


def test_agricultural_irrigation_volume():
    assert callable(
        load(ROOT / "applications/agriculture/irrigation_volume_calculator.py").run
    )


def test_event_capacity_and_waitlist():
    assert load(ROOT / "applications/events/event_registration_capacity.py").run(
        {"capacity": 2, "registrations": [1, 2, 3]}
    ) == {"registered": 3, "available": 0, "waitlist": 1}


def test_product_margin():
    assert load(ROOT / "applications/ecommerce/product_margin_calculator.py").run(
        {"selling_price": 100, "unit_cost": 60}
    ) == {"margin": 40, "margin_percent": 40}


def test_foreign_key_integrity():
    assert load(ROOT / "applications/data_quality/foreign_key_integrity_check.py").run(
        {"parent_keys": [1, 2], "children": [{"id": 1}, {"id": 3}], "foreign_key": "id"}
    ) == [1]


def test_research_split_overlap():
    result = load(ROOT / "applications/research/dataset_split_auditor.py").run(
        {"splits": {"train": [1, 2], "test": [2, 3]}}
    )
    assert result["overlaps"] == {"train:test": [2]}
