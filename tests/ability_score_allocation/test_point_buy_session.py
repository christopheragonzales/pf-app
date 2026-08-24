from pf_app.ability_score_allocation.point_buy_session import build_point_buy_session


def test_build_point_buy_session_default_scores_when_done_immediately(monkeypatch):
    inpts = iter(["", "done"])

    monkeypatch.setattr("builtins.input", lambda _: next(inpts))

    scores = build_point_buy_session()

    assert scores.strength == 10
    assert scores.dexterity == 10
    assert scores.constitution == 10
    assert scores.intelligence == 10
    assert scores.wisdom == 10
    assert scores.charisma == 10


def test_build_point_buy_session_applies_adjustment(monkeypatch):
    inputs = iter(["", "strength", "2", "done"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    scores = build_point_buy_session()

    assert scores.strength == 12
    assert scores.dexterity == 10


def test_build_point_buy_session_recovers_from_invalid_adjustment(monkeypatch):
    inputs = iter(
        [
            "",
            "strength",
            "not-a-number",
            "strength",
            "2",
            "done",
        ]
    )

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    scores = build_point_buy_session()

    assert scores.strength == 12
