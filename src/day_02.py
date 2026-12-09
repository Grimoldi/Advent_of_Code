import sys

from loguru import logger

logger.remove()
logger.add(
    sys.stdout,
    colorize=True,
    # level="DEBUG",
    level="INFO",
)

DEFAULT_PROGRAM = "roygbv"
DISTANCE_WEIGHT = {
    "r": 6,
    "v": 5,
    "b": 4,
    "g": 3,
    "y": 2,
    "o": 1,
}


def calculate_travel_distance(
    program: str,
    instruction: str,
) -> tuple[int, str]:
    """
    Calculate how much the robot has traveled to the next program.
    Returns the number of the steps and the remaining program.
    """
    distance = program.index(instruction, 1)
    return (distance, program[distance:])


def calculate_total_distance(
    instructions: str,
) -> int:
    """Given a program and a set of instructions, calculate the total distance."""
    distance = 0
    extended_program = DEFAULT_PROGRAM
    for instruction in instructions:
        try:
            distance_sprint, remaining_program = calculate_travel_distance(
                extended_program,
                instruction,
            )
        except ValueError:
            distance_sprint, remaining_program = calculate_travel_distance(
                f"{extended_program}{DEFAULT_PROGRAM}",
                instruction,
            )

        distance += distance_sprint
        extended_program = f"{remaining_program}{DEFAULT_PROGRAM}"
        logger.debug(
            f"For instruction {instruction} the robot has traveled {distance_sprint}"
            f" adding to the previous {distance - distance_sprint} for a total of {distance}"
        )
    return distance


def build_weighten_instructions(instructions: str) -> str:
    """
    Reorder the instruction by weigth.
    I know a way with sorted an lambda must exists though!
    """
    weighten_instructions = ""
    remaining_instructions = instructions
    for weight in DISTANCE_WEIGHT:

        while weight in remaining_instructions:
            weighten_instructions += weight
            index = remaining_instructions.index(weight)
            if index == 0:
                left_instructions = ""
                right_instructions = remaining_instructions[index + 1 :]
            else:
                left_instructions = remaining_instructions[0:index]
                right_instructions = remaining_instructions[index + 1 :]
            remaining_instructions = f"{left_instructions}{right_instructions}"

    return weighten_instructions
