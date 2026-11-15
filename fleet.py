def trip_class(km):
    if km > 100:
        return "Длинный рейс"
    elif km >= 30:
        return "Средний рейс"
    else:
        return "Короткий рейс"


def average(values):
    total = 0
    count = 0
    for v in values:
        total = total + v
        count += 1
    return total / count


def total_km_by_vehicle(trips):
    totals = {}
    for trip in trips:
        if "km" not in trip:
            print(f"Записей по километражу не найдено: {trip}")
            continue
        vehicle = trip["vehicle"]
        if vehicle in totals:
            totals[vehicle] += trip["km"]
        else:
            totals[vehicle] = trip["km"]
    return totals