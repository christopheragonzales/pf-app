import pathlib

import yaml

DATA_PATH = pathlib.Path(__file__).parent.parent / "data"


def load_point_buy_adjustments() -> dict[int, int]:
    """Load point-buy ability score costs."""
    path = DATA_PATH / "point_buy_system.yml"

    with path.open("r", encoding="utf-8") as file:
        content = yaml.safe_load(file)
        return content["ability_score_costs"]


def load_point_buy_campaign_points() -> dict[str, int]:
    """Load point-buy campaign points."""
    path = DATA_PATH / "point_buy_system.yml"

    with path.open("r", encoding="utf-8") as file:
        content = yaml.safe_load(file)
        campaign_points = content["ability_score_points"]
        campaign_points = {k.lower(): v for k, v in campaign_points.items()}

        return campaign_points
