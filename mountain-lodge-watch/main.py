from config import load_targets
from notifier import send_availability_email
from scrapers import SCRAPERS
from scrapers.base import AvailabilitySlot
from state_store import load_state, save_state


def collect_all_available(targets) -> list[AvailabilitySlot]:
    all_slots: list[AvailabilitySlot] = []
    for target in targets:
        scraper_cls = SCRAPERS[target.scraper]
        scraper = scraper_cls()
        try:
            all_slots.extend(scraper.fetch_available_saturdays(target))
        except NotImplementedError as e:
            print(f"[skip] {target.name}: {e}")
        except Exception as e:
            print(f"[error] {target.name}: {e}")
    return all_slots


def main() -> None:
    targets, email_to = load_targets()
    seen_keys = load_state()

    current_slots = collect_all_available(targets)
    new_slots = [s for s in current_slots if s.state_key() not in seen_keys]

    if new_slots:
        print(f"{len(new_slots)}件の新規空きを検知、通知を送信します。")
        send_availability_email(email_to, new_slots)
    else:
        print("新規の空きはありませんでした。")

    save_state({s.state_key() for s in current_slots})


if __name__ == "__main__":
    main()
