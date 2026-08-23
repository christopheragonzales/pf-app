# pf-app

Small Python utilities for Pathfinder character creation. The project currently
provides validated dice notation and rolling, Pathfinder-style ability score
generation, interactive assignment of scores, and Pydantic character-sheet
models.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/) for environment and dependency management

## Installation

Clone the repository and install the project with its development dependencies:

```bash
uv sync
```

## Usage

The package can be used directly from Python:

```python
from pf_app.character.character_sheet import CharacterSheet
from pf_app.character.rolled_ability_scores import roll_ability_scores
from pf_app.character.assign_ability_scores import generate_rolled_ability_scores

scores = roll_ability_scores()
ability_scores = generate_rolled_ability_scores(scores)
character = CharacterSheet(ability_scores=ability_scores)

print(character)
```

`roll_ability_scores()` rolls six scores using the Pathfinder-style `4d6`,
drop-the-lowest method. `generate_rolled_ability_scores()` prompts for each
ability in this order:

1. Strength
2. Dexterity
3. Constitution
4. Intelligence
5. Wisdom
6. Charisma

Scores are consumed as they are assigned, so each rolled score can be used only
once.

### Dice

`DiceNotation` accepts a number of dice from 1 through 20 and supports these die
sizes: d4, d6, d8, d10, d12, and d20.

```python
from pf_app.dice import Dice, DiceNotation

notation = DiceNotation.from_string("3d8")
rolls = Dice(notation).roll()
print(rolls)  # For example: [2, 7, 5]
```

Invalid notation, unsupported die sizes, and invalid dice counts raise
`ValueError` or Pydantic validation errors.

## Command-line entry point

The package installs a `pf-app` command:

```bash
uv run pf-app
```

The command currently prints a greeting. Character generation is available
through the Python API shown above.

## Testing

Run the test suite with:

```bash
uv run pytest
```

The tests cover dice validation and rolling, ability score generation, and
interactive score assignment.

## Project layout

```text
src/pf_app/
├── dice.py                         # Dice notation and rolling
└── character/
 ├── assign_ability_scores.py    # Interactive score assignment
 ├── character_sheet.py           # Pydantic character models
 └── rolled_ability_scores.py     # Pathfinder ability score rolls
tests/                               # Automated tests
```
