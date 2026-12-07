from datetime import date

from pydantic import BaseModel, Field


class Trip(BaseModel):
    vehicle: str = Field(min_length=1)
    km: float = Field(ge=0)
    driver: str | None = None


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