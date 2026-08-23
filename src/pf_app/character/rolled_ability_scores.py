from pf_app.dice import (
    Dice,
    DiceNotation,
)


def roll_ability_score() -> int:
    """
    Rolls 4d6, drops the lowest die, and returns the sum of the remaining three dice.
    """
    dice = Dice(DiceNotation(num_dice=4, sides=6))
    rolls = dice.roll()
    rolls.remove(min(rolls))
    return sum(rolls)


def roll_ability_scores() -> list[int]:
    """
    Rolls six ability scores using the roll_ability_score function.
    """
    return [roll_ability_score() for _ in range(6)]
