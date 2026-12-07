import logging

import pytest

from app.fleet import average, total_km_by_vehicle, trip_class


def test_trip_class_short():
    assert trip_class(18.0) == "Короткий рейс"


def test_trip_class_boundary_30():
    assert trip_class(30) == "Средний рейс"


def test_trip_class_boundary_100():
    assert trip_class(100) == "Средний рейс"


def test_trip_class_boundary_100_1():
    assert trip_class(100.1) == "Длинный рейс"


def test_average():
    assert average([10, 20]) == 15.0


def test_average_float():
    assert average([42.5, 18.0, 30.2]) == pytest.approx(90.7 / 3)


def test_average_empty():
    with pytest.raises(ZeroDivisionError):
        average([])


def test_total_km_skips_trip_without_km():
    trips = [
        {"vehicle": "KAMAZ-01", "km": 40.0},
        {"vehicle": "KAMAZ-01"},
        {"vehicle": "MAN-07", "km": 20.0},
    ]
    result = total_km_by_vehicle(trips)
    assert result == {"KAMAZ-01": 40.0, "MAN-07": 20.0}


def test_total_km_logs_warning_for_trip_without_km(caplog):
    trips = [
        {"vehicle": "KAMAZ-01", "km": 40.0},
        {"vehicle": "KAMAZ-01"},
    ]
    with caplog.at_level(logging.WARNING):
        total_km_by_vehicle(trips)
    assert "без поля km" in caplog.text