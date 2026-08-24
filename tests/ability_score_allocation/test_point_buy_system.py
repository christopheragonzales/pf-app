# test_point_buy_system.py
import pytest

from pf_app.ability_score_allocation.point_buy_system import PointBuySystem


@pytest.mark.parametrize(
    "campaign_type, expected_points",
    [
        ("low", 10),
        ("standard", 15),
        ("high", 20),
        ("epic", 25),
    ],
)
def test_point_buy_system_initialization(campaign_type, expected_points):
    session = PointBuySystem(campaign_type=campaign_type)
    assert session.points == expected_points


def test_invalid_campaign_type():
    with pytest.raises(ValueError):
        PointBuySystem(campaign_type="invalid")


def test_adjust_ability_score_updates_adjustments_and_points():
    session = PointBuySystem()

    session.adjust_ability_score("strength", 2)

    assert session.adjustments["strength"] == 2
    assert session.points == 13


def test_repeated_adjustment_charges_only_difference():
    session = PointBuySystem()

    session.adjust_ability_score("strength", 2)
    session.adjust_ability_score("strength", 1)

    assert session.adjustments["strength"] == 3
    assert session.points == 12


def test_lowering_ability_score_refunds_points():
    session = PointBuySystem()

    session.adjust_ability_score("strength", 2)
    session.adjust_ability_score("strength", -1)

    assert session.adjustments["strength"] == 1
    assert session.points == 14


def test_score_cannot_cannot_exceed_maximum():
    session = PointBuySystem()

    with pytest.raises(ValueError):
        session.adjust_ability_score("strength", 10)


def test_score_cannot_cannot_go_below_minimum():
    session = PointBuySystem()

    with pytest.raises(ValueError):
        session.adjust_ability_score("strength", -10)


def test_invalid_ability_name():
    session = PointBuySystem()

    with pytest.raises(ValueError):
        session.adjust_ability_score("invalid_ability", 2)


def test_current_ability_scores_returns_current_session_state():
    session = PointBuySystem()

    session.adjust_ability_score("strength", 2)
    session.adjust_ability_score("dexterity", 1)

    current_scores = session.current_ability_scores()

    assert current_scores.strength == 12
    assert current_scores.dexterity == 11
    assert current_scores.constitution == 10
    assert current_scores.intelligence == 10
    assert current_scores.wisdom == 10
    assert current_scores.charisma == 10


def test_finalize_ability_scores_returns_final_scores():
    session = PointBuySystem()

    session.adjust_ability_score("strength", 2)
    session.adjust_ability_score("dexterity", 1)

    final_scores = session.finalize_ability_scores()

    assert final_scores == session.current_ability_scores()
