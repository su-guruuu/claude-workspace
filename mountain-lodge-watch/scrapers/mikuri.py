import requests
from bs4 import BeautifulSoup

from .base import AvailabilitySlot, LodgeScraper, LodgeTarget

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
}


class MikuriScraper(LodgeScraper):
    """みくりが池温泉: 公式は電話予約中心、オンラインはじゃらん等の代理店経由。

    TODO(要現地確認):
    - 公式サイトに空室状況ページがあるか
    - 無ければ、じゃらん(jalan.net)の空室カレンダーをスクレイピング対象にする
      （代理店サイトは利用規約でスクレイピング可否を確認すること）
    """

    def fetch_available_saturdays(self, target: LodgeTarget) -> list[AvailabilitySlot]:
        response = requests.get(target.url, headers=HEADERS, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "lxml")

        raise NotImplementedError(
            "みくりが池温泉の空室確認方法が未確定のため未実装。"
            "公式ページとじゃらん経由のどちらを使うか決めてから実装すること。"
        )
