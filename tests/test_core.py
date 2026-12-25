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
