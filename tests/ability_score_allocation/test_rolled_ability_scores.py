from pf_app.ability_score_allocation import rolled_ability_scores


# Test roll_ability_score function
def test_roll_ability_score():
    score = rolled_ability_scores.roll_ability_score()
    assert (
        3 <= score <= 18
    )  # The minimum possible score is 3 (1+1+1) and the maximum is 18 (6+6+6)


# Test roll_ability_scores function
def test_roll_ability_scores_length():
    scores = rolled_ability_scores.roll_ability_scores()
    assert len(scores) == 6  # Should return a list of six ability scores


# Test that each score is within the valid range
def test_roll_ability_scores_output():
    scores = rolled_ability_scores.roll_ability_scores()
    for score in scores:
        assert 3 <= score <= 18  # Each score should be between 3 and 18
