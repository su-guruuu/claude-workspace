from .base import AvailabilitySlot, LodgeScraper, LodgeTarget
from .raichoso import RaichosoScraper
from .mikuri import MikuriScraper
from .murodo_sanso import MurodoSansoScraper

SCRAPERS: dict[str, type[LodgeScraper]] = {
    "raichoso": RaichosoScraper,
    "mikuri": MikuriScraper,
    "murodo_sanso": MurodoSansoScraper,
}

__all__ = ["AvailabilitySlot", "LodgeScraper", "LodgeTarget", "SCRAPERS"]
