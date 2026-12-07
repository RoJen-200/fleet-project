import logging

logger = logging.getLogger(__name__)


def trip_class(km: float) -> str:
    if km > 100:
        return "Длинный рейс"
    elif km >= 30:
        return "Средний рейс"
    else:
        return "Короткий рейс"


def average(values: list[float]) -> float:
    total = 0
    count = 0
    for v in values:
        total = total + v
        count += 1
    return total / count


def total_km_by_vehicle(trips: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = {}
    for trip in trips:
        if "km" not in trip:
            logger.warning("Запись без поля km пропущена: %s", trip)
            continue
        vehicle = trip["vehicle"]
        if vehicle in totals:
            totals[vehicle] += trip["km"]
        else:
            totals[vehicle] = trip["km"]
    return totals