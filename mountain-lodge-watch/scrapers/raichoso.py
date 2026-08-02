import requests
from bs4 import BeautifulSoup

from .base import AvailabilitySlot, LodgeScraper, LodgeTarget

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
}


class RaichosoScraper(LodgeScraper):
    """雷鳥荘: 公式サイトにオンライン予約・空室確認あり。

    TODO(要現地確認): reserve.html の空室カレンダーの実際のHTML構造
    （日付ごとの空室数/満室表示がどのタグ・クラスに入っているか）を
    ネットワーク制限のない環境で確認してから実装する。
    """

    def fetch_available_saturdays(self, target: LodgeTarget) -> list[AvailabilitySlot]:
        response = requests.get(target.url, headers=HEADERS, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "lxml")

        raise NotImplementedError(
            "雷鳥荘の空室カレンダーのHTML構造が未確認のため未実装。"
            "reserve.html を実際に取得して、日付×空室のマークアップを特定すること。"
        )
