from datetime import date

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from db import add_trip, get_totals, trips_longer_than

app = FastAPI(title="Fleet API")


class TripIn(BaseModel):
    vehicle: str = Field(min_length=1)
    driver: str | None = None
    km: float = Field(ge=0)
    trip_date: date


class TripOut(BaseModel):
    id: int
    vehicle: str
    km: float


class VehicleTotal(BaseModel):
    name: str
    trips_count: int
    total_km: float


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