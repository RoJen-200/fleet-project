import json
import logging

from app.fleet import total_km_by_vehicle

logger = logging.getLogger(__name__)


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    try:
        with open("data/trips.json", "r", encoding="utf-8") as f:
            trips = json.load(f)
    except FileNotFoundError:
        logger.error("Файл data/trips.json не найден")
        raise SystemExit(1)

    print(f"Рейсов в файле: {len(trips)}")
    for vehicle, km in total_km_by_vehicle(trips).items():
        print(f"{vehicle}: {km:.1f} км")


if __name__ == "__main__":
    main()