from pathlib import Path

import yaml

from scrapers.base import LodgeTarget

CONFIG_PATH = Path(__file__).parent / "config.yaml"


def load_targets(path: Path = CONFIG_PATH) -> tuple[list[LodgeTarget], str]:
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    defaults = raw["default_conditions"]
    email_to = raw["notify"]["email_to"]

    targets = [
        LodgeTarget(
            id=t["id"],
            name=t["name"],
            scraper=t["scraper"],
            url=t["url"],
            party_size=t.get("party_size", defaults["party_size"]),
            room_type=t.get("room_type", defaults["room_type"]),
            days_of_week=t.get("days_of_week", defaults["days_of_week"]),
        )
        for t in raw["targets"]
    ]
    return targets, email_to
