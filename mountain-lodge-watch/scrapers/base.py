from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class LodgeTarget:
    id: str
    name: str
    scraper: str
    url: str
    party_size: int
    room_type: str
    days_of_week: list[str]


@dataclass(frozen=True)
class AvailabilitySlot:
    lodge_id: str
    lodge_name: str
    stay_date: date
    room_type: str
    party_size: int
    detail_url: str

    def state_key(self) -> str:
        return f"{self.lodge_id}:{self.stay_date.isoformat()}:{self.room_type}:{self.party_size}"


class LodgeScraper:
    """1宿ぶんの空室スクレイパーが実装するインターフェース。"""

    def fetch_available_saturdays(self, target: LodgeTarget) -> list[AvailabilitySlot]:
        """target.days_of_week に該当する日付のうち、条件に合う空室を返す。

        サイト構造を確認できていないため、実装は各サブクラスでTODOのまま。
        ネットワーク制限のない環境で実サイトを確認してから実装すること。
        """
        raise NotImplementedError
