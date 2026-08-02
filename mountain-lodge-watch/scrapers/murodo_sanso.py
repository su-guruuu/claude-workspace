import requests
from bs4 import BeautifulSoup

from .base import AvailabilitySlot, LodgeScraper, LodgeTarget

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
}


class MurodoSansoScraper(LodgeScraper):
    """室堂山荘: 予約ページURL・空室確認方法とも未確認。

    TODO(要現地確認): 公式サイトを確認し、予約システムの提供元
    （自社システムか、外部の山小屋予約プラットフォームか）を特定してから実装する。
    """

    def fetch_available_saturdays(self, target: LodgeTarget) -> list[AvailabilitySlot]:
        response = requests.get(target.url, headers=HEADERS, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "lxml")

        raise NotImplementedError(
            "室堂山荘の予約ページ・空室確認方法が未確認のため未実装。"
        )
