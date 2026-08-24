import pytest

from pf_app.dice import Dice, DiceNotation, _Die


# Test cases for DiceNotation
def test_dice_notation_valid():
    notation = DiceNotation(num_dice=2, sides=6)

    assert notation.num_dice == 2
    assert notation.sides == 6


def test_dice_notation_invalid_sides():
    with pytest.raises(ValueError):
        DiceNotation(num_dice=2, sides=5)  # Invalid sides


def test_dice_notation_invalid_num_dice():
    with pytest.raises(ValueError):
        DiceNotation(num_dice=0, sides=6)  # Invalid number of dice


def test_dice_notation_from_string_valid():
    notation = DiceNotation.from_string("3d8")

    assert notation.num_dice == 3
    assert notation.sides == 8


def test_dice_notation_from_string_invalid_sides():
    with pytest.raises(ValueError):
        DiceNotation.from_string("3d5")


def test_dice_notation_from_string_invalid_num_dice():
    with pytest.raises(ValueError):
        DiceNotation.from_string("0d6")


def test_dice_notation_from_string_invalid_format():
    with pytest.raises(ValueError):
        DiceNotation.from_string("invalid")


# Test cases for _Die
@pytest.mark.parametrize("sides", [4, 6, 8, 10, 12, 20])
def test_die_sides(sides):
    die = _Die(sides=sides)

    assert die.sides == sides


@pytest.mark.parametrize("sides", [4, 6, 8, 10, 12, 20])
def test_die_roll_range(sides):
    die = _Die(sides=sides)
    roll_result = die.roll()

    assert 1 <= roll_result <= sides


# Test cases for Dice
def test_dice_roll():
    notation = DiceNotation(num_dice=3, sides=6)
    dice = Dice(notation)

    rolls = dice.roll()

    assert len(rolls) == 3
    for roll in rolls:
        assert 1 <= roll <= 6
