import pf_app.io.yaml_loaders
from pf_app.character.character_sheet import AbilityScores

MIN_ABILITY_SCORE = 7
MAX_ABILITY_SCORE = 18


class PointBuySystem:
    def __init__(self, campaign_type: str = "standard"):
        self.ability_score_costs = pf_app.io.yaml_loaders.load_point_buy_adjustments()
        self.campaign_points = pf_app.io.yaml_loaders.load_point_buy_campaign_points()

        campaign_type = campaign_type.lower()
        if campaign_type not in self.campaign_points:
            raise ValueError(f"Invalid campaign type: {campaign_type}")

        self.points = self.campaign_points[campaign_type]
        self.initial_ability_scores = AbilityScores(
            strength=10,
            dexterity=10,
            constitution=10,
            intelligence=10,
            wisdom=10,
            charisma=10,
        )

        self.adjustments = {
            "strength": 0,
            "dexterity": 0,
            "constitution": 0,
            "intelligence": 0,
            "wisdom": 0,
            "charisma": 0,
        }

    def calculate_cost(self, current_score: int, proposed_score: int) -> int:
        return (
            self.ability_score_costs[proposed_score]
            - self.ability_score_costs[current_score]
        )

    def adjust_ability_score(self, ability_name: str, adjustment: int):
        if ability_name not in self.initial_ability_scores.model_dump():
            raise ValueError(f"Invalid ability name: {ability_name}")

        current_score = (
            getattr(self.initial_ability_scores, ability_name)
            + self.adjustments[ability_name]
        )
        proposed_score = current_score + adjustment

        if proposed_score < MIN_ABILITY_SCORE or proposed_score > MAX_ABILITY_SCORE:
            raise ValueError(
                f"Proposed score {proposed_score} for {ability_name} is out of bounds ({MIN_ABILITY_SCORE}-{MAX_ABILITY_SCORE})"
            )

        cost = self.calculate_cost(current_score, proposed_score)

        if cost > self.points:
            raise ValueError(
                f"Not enough points to adjust {ability_name} to {proposed_score}. Required: {cost}, Available: {self.points}"
            )

        self.adjustments[ability_name] += adjustment
        self.points -= cost

    def finalize_ability_scores(self) -> AbilityScores:
        return self.current_ability_scores()

    def current_ability_scores(self) -> AbilityScores:
        current_scores = {
            ability: getattr(self.initial_ability_scores, ability)
            + self.adjustments[ability]
            for ability in self.adjustments
        }
        return AbilityScores(**current_scores)
