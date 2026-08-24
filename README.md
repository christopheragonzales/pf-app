# pf-app

Small Python utilities for Pathfinder character creation. The project currently
provides validated dice notation and rolling, Pathfinder-style rolled ability
score generation, interactive assignment of rolled scores, point-buy ability
score allocation, and Pydantic character-sheet models.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/) for environment and dependency management

## Setup

Install the project and its development dependencies with `uv`:

```bash
uv sync
```

## Usage

The package is currently most useful as a Python API.

### Rolled Ability Scores

```python
from pf_app.character.character_sheet import CharacterSheet
from pf_app.ability_score_allocation.assign_ability_scores import (
    generate_rolled_ability_scores,
)
from pf_app.ability_score_allocation.rolled_ability_scores import roll_ability_scores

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

Scores are consumed as they are assigned, so each rolled score can be assigned
only once.

### Point Buy

`PointBuySystem` starts each ability at 10 and applies Pathfinder point-buy
costs from `src/pf_app/data/point_buy_system.yml`.

```python
from pf_app.ability_score_allocation.point_buy_system import PointBuySystem
from pf_app.character.character_sheet import CharacterSheet

session = PointBuySystem(campaign_type="standard")
session.adjust_ability_score("strength", 2)
session.adjust_ability_score("dexterity", 1)

ability_scores = session.finalize_ability_scores()
character = CharacterSheet(ability_scores=ability_scores)

print(character)
```

Supported campaign types are:

| Campaign type | Points |
| --- | ---: |
| low | 10 |
| standard | 15 |
| high | 20 |
| epic | 25 |

Point-buy scores can range from 7 through 18. Adjustments may be positive or
negative, and lowering an ability score refunds points according to the point-buy
cost table.

For an interactive point-buy prompt, call:

```python
from pf_app.ability_score_allocation.point_buy_session import build_point_buy_session

ability_scores = build_point_buy_session()
```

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

The command currently prints a greeting. Character generation and ability score
allocation are available through the Python API shown above.

## Development

Run the test suite with:

```bash
uv run pytest
```

Run the configured linter and type checker with:

```bash
uv run ruff check
uv run pyright
```

The tests cover dice validation and rolling, rolled ability score generation,
interactive rolled score assignment, and point-buy allocation.

## Project layout

```text
src/pf_app/
├── ability_score_allocation/
│   ├── assign_ability_scores.py     # Interactive rolled score assignment
│   ├── point_buy_session.py         # Interactive point-buy prompt
│   ├── point_buy_system.py          # Point-buy rules and state
│   └── rolled_ability_scores.py     # Pathfinder ability score rolls
├── character/
│   └── character_sheet.py           # Pydantic character models
├── data/
│   └── point_buy_system.yml         # Point-buy costs and campaign budgets
├── io/
│   └── yaml_loaders.py              # YAML data loaders
└── dice.py                          # Dice notation and rolling
tests/                               # Automated tests
```
