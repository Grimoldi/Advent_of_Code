import sys
from collections.abc import Iterator
from itertools import groupby

from loguru import logger

import data_loader

FILENAME = "01_input"

logger.remove()
logger.add(
    sys.stdout,
    colorize=True,
    # level="DEBUG",
    level="INFO",
)


def group_by_number(data: list[int]) -> Iterator:
    """Group list by occurrence."""
    return groupby(sorted(data))


def count_by_occurrence(
    groups: Iterator,
    most: bool = True,
) -> list[tuple[int, int]]:
    """Count of many occurrence for a number."""
    counter: list[tuple[int, int]] = []
    for number, group in groups:
        occurrence = list(group)
        key = len(occurrence)
        counter.append((key, number))
        logger.debug(f"Added tuple for {number} with {key} occurrence.")
    key_func = lambda x: x[0]
    data = sorted(counter, reverse=most, key=key_func)
    return data


def multiply_most_common_occurrence(data: list[tuple[int, int]], top: int = 3) -> int:
    """Function for first question."""
    top_occurrence = data[0:top]
    logger.info(
        "Proceding with multipling number at "
        f" {[x for x in top_occurrence]} occurrence."
    )
    product = 1
    for occurrence in top_occurrence:
        factor = occurrence[1]
        logger.debug(f"Multiplied by {factor}")
        product *= factor
    return product


def first_question(filename=FILENAME) -> None:
    """Function to solve the first question."""
    instructions = [int(x) for x in data_loader.load_input_data(filename)]
    # counted_zeros = _rotate_dial(instructions)

    print(f"First question answer. The counted number of '0' is: {instructions}")


def second_question(filename=FILENAME) -> None:
    """Function to solve the second question."""
    instructions = [int(x) for x in data_loader.load_input_data(filename)]
    # counted_zeros = _rotate_dial_secure_password(instructions)

    print(f"Second question answer. The counted number of '0' is: {instructions}")


def main() -> None:
    # first_question()
    second_question()
    # 7243 too high


if __name__ == "__main__":
    main()
