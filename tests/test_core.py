"""Regression tests for the first reusable Python mastery modules."""

from algorithms.binary_search import binary_search
from algorithms.merge_sort import merge_sort
from fundamentals.grade_calculator import letter_grade
from fundamentals.prime_checker import is_prime
from fundamentals.temperature_converter import convert
from libraries.statistics_tool import summarize
from libraries.unit_converter import convert_length


def test_grade_boundaries() -> None:
    assert letter_grade(90) == "A"
    assert letter_grade(59.9) == "F"


def test_prime_edges() -> None:
    assert not is_prime(-7)
    assert not is_prime(1)
    assert is_prime(2)
    assert is_prime(97)
    assert not is_prime(99)


def test_temperature_conversion() -> None:
    assert round(convert(0, "c", "f"), 2) == 32.00
    assert round(convert(32, "f", "c"), 2) == 0.00


def test_binary_search_found_and_missing() -> None:
    assert binary_search([1, 3, 5, 7], 5) == 2
    assert binary_search([1, 3, 5, 7], 4) == -1


def test_merge_sort() -> None:
    assert merge_sort([4, 1, 3, 1]) == [1, 1, 3, 4]


def test_statistics_summary() -> None:
    result = summarize([1, 2, 3])
    assert result["mean"] == 2
    assert result["median"] == 2


def test_unit_conversion() -> None:
    assert round(convert_length(1, "km", "m"), 6) == 1000


def test_coin_change_accepts_generator_input() -> None:
    from algorithms.coin_change import minimum_coins

    coins = (coin for coin in [1, 3, 4])
    assert minimum_coins(coins, 6) == 2


def test_coin_change_rejects_invalid_denominations_and_amounts() -> None:
    import pytest

    from algorithms.coin_change import minimum_coins

    with pytest.raises(ValueError):
        minimum_coins([0, 1], 4)
    with pytest.raises(ValueError):
        minimum_coins([1, 2], -1)
    with pytest.raises(ValueError):
        minimum_coins([1, 2], 2.5)


def test_numeric_range_validator_reports_out_of_range_values() -> None:
    from applications.data_quality.numeric_range_validator import run

    result = run(
        {
            "records": [{"score": 12}, {"score": 5}, {"other": 4}],
            "ranges": {"score": (0, 10)},
        }
    )
    assert result == [{"row": 0, "field": "score", "value": 12}]


def test_contrast_ratio_black_and_white() -> None:
    from applications.accessibility.contrast_ratio_calculator import run

    assert round(run({"foreground": "#000000", "background": "#ffffff"}), 2) == 21.0


def test_mqtt_topic_matcher_supports_single_and_multi_level_wildcards() -> None:
    from applications.iot_sim.mqtt_topic_matcher import run

    result = run(
        {
            "filters": ["sensors/+/temperature", "sensors/#"],
            "topics": [
                "sensors/room1/temperature",
                "sensors/room2/humidity",
                "sensors/temperature",
            ],
        }
    )
    assert result["sensors/+/temperature"] == ["sensors/room1/temperature"]
    assert result["sensors/#"] == [
        "sensors/room1/temperature",
        "sensors/room2/humidity",
        "sensors/temperature",
    ]


def test_bisection_root_finder_approximates_square_root_two() -> None:
    import math

    from applications.math.bisection_root_finder import run

    root = run({"coefficients": [1, 0, -2], "interval": [0, 2], "iterations": 60})
    assert math.isclose(root, math.sqrt(2), rel_tol=0, abs_tol=1e-10)


def test_numerical_derivative_uses_central_difference() -> None:
    from applications.math.numerical_derivative import run

    assert abs(run({"coefficients": [1, 0, 0], "x": 3}) - 6) < 1e-6


def test_subtitle_duration_parses_milliseconds() -> None:
    from applications.media.subtitle_duration import run

    assert run({"start": "00:00:01,200", "end": "00:00:02,750"}) == 1550
