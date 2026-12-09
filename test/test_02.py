import pytest
from loguru import logger

import data_loader
import day_02 as d2

EXAMPLE = "02_test"
REAL = "02_input"


@pytest.fixture
def testing_data() -> list[str]:
    return data_loader.load_input_data(EXAMPLE)


@pytest.fixture
def real_data() -> list[str]:
    return data_loader.load_input_data(REAL)


@pytest.mark.parametrize(
    "instructions,expected",
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_first_question(instructions: str, expected: int) -> None:
    """Test the first question with example data."""
    actual = d2.calculate_total_distance(instructions)
    assert actual == expected


def test_first_question_real(real_data: list[str]) -> None:
    """Test the first question with real data."""
    actual = d2.calculate_total_distance("".join(real_data))
    logger.info(actual)


@pytest.mark.parametrize(
    "instructions,expected",
    [
        ("rybryb", "rrbbyy"),
        ("vrvbvg", "rvvvbg"),
    ],
)
def test_weighten_instructions(instructions: str, expected: str) -> None:
    """Test the construction of weighten instructions."""
    actual = d2.build_weighten_instructions(instructions)
    assert actual == expected


@pytest.mark.parametrize(
    "instructions,expected",
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_second_question(instructions: str, expected: int) -> None:
    """Test the second question with example data."""
    reordered_instructions = d2.build_weighten_instructions(instructions)
    actual = d2.calculate_total_distance(reordered_instructions)
    assert actual == expected


def test_second_question_real(real_data: list[str]) -> None:
    """Test the second question with example data."""
    reordered_instructions = d2.build_weighten_instructions("".join(real_data))
    actual = d2.calculate_total_distance(reordered_instructions)
    logger.info(actual)
