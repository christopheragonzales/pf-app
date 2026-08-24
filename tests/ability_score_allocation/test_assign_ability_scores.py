import pf_app.ability_score_allocation.assign_ability_scores
import pf_app.character.character_sheet


# Test the generate_rolled_ability_scores function
def test_generate_rolled_ability_scores(monkeypatch):
    # Prepare the input scores and expected output
    input_scores = [15, 14, 13, 12, 10, 8]
    expected_output = pf_app.character.character_sheet.AbilityScores(
        strength=15,
        dexterity=14,
        constitution=13,
        intelligence=12,
        wisdom=10,
        charisma=8,
    )

    # Create a list of inputs to simulate user input
    inputs = iter([str(score) for score in input_scores])

    # Monkeypatch the input function to return values from the inputs iterator
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    # Call the function and get the result
    result = pf_app.ability_score_allocation.assign_ability_scores.generate_rolled_ability_scores(
        scores=input_scores.copy()
    )

    # Assert that the result matches the expected output
    assert result == expected_output


def test_generate_rolled_ability_scores_rejects_unavailable_score(monkeypatch):
    input_scores = [15, 14, 13, 12, 10, 8]

    inputs = iter(
        [
            "99",  # invalid for strength
            "15",  # valid for strength
            "14",
            "13",
            "12",
            "10",
            "8",
        ]
    )

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = pf_app.ability_score_allocation.assign_ability_scores.generate_rolled_ability_scores(
        scores=input_scores.copy()
    )

    assert result.strength == 15


def test_generate_rolled_ability_scores_rejects_non_numeric(monkeypatch):
    input_scores = [15, 14, 13, 12, 10, 8]

    inputs = iter(
        [
            "abc",  # invalid for strength
            "15",  # valid for strength
            "14",
            "13",
            "12",
            "10",
            "8",
        ]
    )

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = pf_app.ability_score_allocation.assign_ability_scores.generate_rolled_ability_scores(
        scores=input_scores.copy()
    )

    assert result.strength == 15
