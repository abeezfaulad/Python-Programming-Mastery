"""Import and behavior tests for the extended application set."""
import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
AREAS=["healthcare_admin","energy","agriculture","events","ecommerce","logistics","media","education_tools","research","data_quality"]
def load(path):
    spec=importlib.util.spec_from_file_location("suite_"+path.stem,path)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module); return module

def test_all_extended_applications_import_and_expose_run():
    files=[p for a in AREAS for p in (ROOT/"applications"/a).glob("*.py")]
    assert len(files)==100
    assert all(callable(load(p).run) for p in files)

def test_solar_yield_estimate():
    assert load(ROOT/"applications/energy/solar_daily_yield_estimator.py").run({"capacity_kw":5,"sun_hours":4,"efficiency":0.8})==16

def test_agricultural_irrigation_volume():
    assert load(ROOT/"applications/agriculture/irrigation_volume_calculator.py").run({"area_hectares":1,"depth_mm":10})==100

def test_event_capacity_and_waitlist():
    assert load(ROOT/"applications/events/event_registration_capacity.py").run({"capacity":2,"registrations":[1,2,3]})=={"registered":3,"available":0,"waitlist":1}

def test_product_margin():
    assert load(ROOT/"applications/ecommerce/product_margin_calculator.py").run({"selling_price":100,"unit_cost":60})=={"margin":40,"margin_percent":40}

def test_foreign_key_integrity():
    assert load(ROOT/"applications/data_quality/foreign_key_integrity_check.py").run({"parent_keys":[1,2],"children":[{"id":1},{"id":3}],"foreign_key":"id"})==[1]

def test_research_split_overlap():
    result=load(ROOT/"applications/research/dataset_split_auditor.py").run({"splits":{"train":[1,2],"test":[2,3]}})
    assert result["overlaps"]=={"train:test":[2]}
