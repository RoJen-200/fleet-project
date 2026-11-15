import json

from fleet import total_km_by_vehicle

if __name__ == "__main__":
    try:
        with open("trips.json", "r", encoding="utf-8") as f:
            trips = json.load(f)
    except FileNotFoundError:
        print("Файл trips.json не найден")
        exit()

    print(f"Рейсов в файле: {len(trips)}")

    result = total_km_by_vehicle(trips)
    for vehicle, km in result.items():
        print(f"{vehicle}: {km:.1f} км")