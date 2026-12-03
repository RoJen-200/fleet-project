import os
from datetime import date

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row
from pydantic import BaseModel, Field

load_dotenv()


class Trip(BaseModel):
    vehicle: str = Field(min_length=1)
    km: float = Field(ge=0)
    driver: str | None = None


def get_connection() -> psycopg.Connection:
    return psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row)


def get_trips() -> list[Trip]:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT v.name AS vehicle, t.km, d.name AS driver
                FROM trips t
                JOIN vehicles v ON v.id = t.vehicle_id
                LEFT JOIN drivers d ON d.id = t.driver_id
                ORDER BY t.id
                """
            )
            rows = cur.fetchall()
    return [Trip.model_validate(row) for row in rows]


def trips_longer_than(min_km: float) -> list[dict]:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT t.id, v.name AS vehicle, t.km
                FROM trips t
                JOIN vehicles v ON v.id = t.vehicle_id
                WHERE t.km > %s
                ORDER BY t.km DESC
                """,
                (min_km,),
            )
            return cur.fetchall()


def get_totals() -> list[dict]:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT v.name, COUNT(t.id) AS trips_count, SUM(t.km) AS total_km
                FROM vehicles v
                JOIN trips t ON t.vehicle_id = v.id
                GROUP BY v.name
                ORDER BY total_km DESC
                """
            )
            return cur.fetchall()


def add_trip(
    vehicle_name: str,
    driver_name: str | None,
    km: float,
    trip_date: date,
) -> int:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id FROM vehicles WHERE name = %s", (vehicle_name,))
            vehicle = cur.fetchone()
            if vehicle is None:
                raise ValueError(f"Машина {vehicle_name} не найдена")

            driver_id = None
            if driver_name is not None:
                cur.execute("SELECT id FROM drivers WHERE name = %s", (driver_name,))
                driver = cur.fetchone()
                if driver is None:
                    raise ValueError(f"Водитель {driver_name} не найден")
                driver_id = driver["id"]

            cur.execute(
                """
                INSERT INTO trips (vehicle_id, driver_id, km, trip_date)
                VALUES (%s, %s, %s, %s)
                RETURNING id
                """,
                (vehicle["id"], driver_id, km, trip_date),
            )
            return cur.fetchone()["id"]