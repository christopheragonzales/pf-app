import random
import re

import pydantic

VALID_DICE_SIDES = (4, 6, 8, 10, 12, 20)
MIN_DICE = 1
# To the best of my knowledge, the maximum number of dice that can be rolled at
# once is 20.
MAX_DICE = 20


class DiceNotation(pydantic.BaseModel):
    """
    A class representing ndX dice notation, where n is the number of dice and
    X is the number of sides on each die.
    """

    num_dice: int = pydantic.Field(ge=MIN_DICE, le=MAX_DICE)
    sides: int

    @pydantic.field_validator("sides")
    @classmethod
    def validate_sides(cls, value: int) -> int:
        if value not in VALID_DICE_SIDES:
            raise ValueError(
                f"Invalid number of sides: {value}. Valid options are: {VALID_DICE_SIDES}"
            )
        return value

    @classmethod
    def from_string(cls, notation: str) -> DiceNotation:
        match = re.fullmatch(r"(\d+)d(\d+)", notation)
        if not match:
            raise ValueError(
                f"Invalid dice notation: {notation}. Must be in the form 'ndX', where n is the number of dice and X is the number of sides."
            )
        num_dice, sides = map(int, match.groups())
        return cls(num_dice=num_dice, sides=sides)


class _Die:
    """A class representing a single die with a specified number of sides."""

    def __init__(self, sides: int):
        # Because I cannot guarantee that this class will never be instantiated
        # directly, I will validate the number of sides here as well.
        if sides not in VALID_DICE_SIDES:
            raise ValueError(
                f"Invalid number of sides: {sides}. Valid options are: {VALID_DICE_SIDES}"
            )

        self.sides = sides

    def roll(self) -> int:
        return random.randint(1, self.sides)


class Dice:
    """A class representing n dice of X sides."""

    def __init__(self, notation: DiceNotation):
        self.num_dice = notation.num_dice
        self.sides = notation.sides
        self._die = _Die(notation.sides)

    def roll(self) -> list[int]:
        return [self._die.roll() for _ in range(self.num_dice)]
