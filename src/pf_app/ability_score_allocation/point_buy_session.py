from pf_app.ability_score_allocation.point_buy_system import PointBuySystem
from pf_app.character.character_sheet import AbilityScores


def build_point_buy_session() -> AbilityScores:
    campagin_type = (
        input("Enter campaign type (low, standard, high, epic (default:standard)): ")
        .strip()
        .lower()
    )

    session = PointBuySystem(
        campaign_type=campagin_type if campagin_type else "standard"
    )

    while True:
        current_scores = session.current_ability_scores()
        print(f"Points remaining: {session.points}")

        for ability, score in current_scores.model_dump().items():
            print(f"{ability.capitalize()}: {score}")

        ability_name = (
            input("Enter ability name to adjust (or 'done' to finish): ")
            .strip()
            .lower()
        )

        if ability_name == "done":
            break

        try:
            adjustment = int(
                input(f"Enter adjustment for {ability_name} (positive or negative): ")
            )
            session.adjust_ability_score(ability_name, adjustment)

            print(f"Remaining points: {session.points}")
        except ValueError as e:
            print(f"Error: {e}")

    return session.finalize_ability_scores()
