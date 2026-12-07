import logging

from fastapi import FastAPI, HTTPException

from app.db import add_trip, get_totals, trips_longer_than
from app.schemas import TripIn, TripOut, VehicleTotal

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)

app = FastAPI(title="Fleet API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/totals", response_model=list[VehicleTotal])
def totals():
    return get_totals()


@app.get("/vehicles/{name}", response_model=VehicleTotal)
def vehicle_totals(name: str):
    for row in get_totals():
        if row["name"] == name:
            return row
    raise HTTPException(
        status_code=404,
        detail=f"Машина {name} не найдена или у неё нет рейсов",
    )


@app.get("/trips", response_model=list[TripOut])
def list_trips(min_km: float = 0):
    return trips_longer_than(min_km)


@app.post("/trips", status_code=201)
def create_trip(trip: TripIn):
    try:
        new_id = add_trip(trip.vehicle, trip.driver, trip.km, trip.trip_date)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return {"id": new_id}