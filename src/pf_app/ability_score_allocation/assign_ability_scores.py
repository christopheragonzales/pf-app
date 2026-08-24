import pf_app.character.character_sheet

ABILITY_NAMES = (
    "strength",
    "dexterity",
    "constitution",
    "intelligence",
    "wisdom",
    "charisma",
)


def generate_rolled_ability_scores(
    scores: list[int],
) -> pf_app.character.character_sheet.AbilityScores:
    assigned_scores: dict[str, int] = {}

    for ability in ABILITY_NAMES:
        while True:
            selected_score = input(f"Assign score to {ability}: ")

            try:
                score = int(selected_score)
            except ValueError:
                print("Please enter a valid integer.")
                continue

            if score not in scores:
                print("Please enter one of the remaining scores.")
                continue

            assigned_scores[ability] = score
            scores.remove(score)
            break

    return pf_app.character.character_sheet.AbilityScores(**assigned_scores)
