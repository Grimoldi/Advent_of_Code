import pytest
from loguru import logger

import data_loader
import day_01 as d1

EXAMPLE = "01_test"
REAL = "01_input"


@pytest.fixture
def testing_data() -> list[int]:
    return [int(x) for x in data_loader.load_input_data(EXAMPLE)]


@pytest.fixture
def real_data() -> list[int]:
    return [int(x) for x in data_loader.load_input_data(REAL)]


def test_first_question(testing_data: list[int]) -> None:
    """Test the first question with example data."""
    counter = d1.count_by_occurrence(d1.group_by_number(testing_data))
    actual = d1.multiply_most_common_occurrence(counter)
    expected = 186276
    assert actual == expected


def test_first_question_real(real_data: list[int]) -> None:
    """Test the first question with real data."""
    counter = d1.count_by_occurrence(d1.group_by_number(real_data))
    actual = d1.multiply_most_common_occurrence(counter)
    logger.info(actual)


def test_count_by(testing_data: list[int]) -> None:
    """Test that count by works as expected."""
    occurrence = d1.count_by_occurrence(d1.group_by_number(testing_data))
    logger.info(f"{occurrence=}")
    assert occurrence[0] == (6, 57)
    assert occurrence[1] == (5, 43)


def test_second_question(testing_data: list[int]) -> None:
    """Test the first question with example data."""
    counter = d1.count_by_occurrence(d1.group_by_number(testing_data), False)
    actual = d1.multiply_most_common_occurrence(counter)
    expected = 193050
    assert actual == expected


def test_second_question_real(real_data: list[int]) -> None:
    """Test the second question with real data."""
    counter = d1.count_by_occurrence(d1.group_by_number(real_data), False)
    actual = d1.multiply_most_common_occurrence(counter)
    logger.info(actual)
