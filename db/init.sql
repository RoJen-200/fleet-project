CREATE TABLE vehicles (
    id        INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name      TEXT NOT NULL UNIQUE,
    fuel_norm NUMERIC(5,1) NOT NULL CHECK (fuel_norm > 0)
);

CREATE TABLE drivers (
    id   INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE trips (
    id         INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    vehicle_id INTEGER NOT NULL REFERENCES vehicles(id),
    driver_id  INTEGER REFERENCES drivers(id),
    km         NUMERIC(8,1) NOT NULL CHECK (km >= 0),
    trip_date  DATE NOT NULL
);

CREATE INDEX idx_trips_vehicle_id ON trips (vehicle_id);

INSERT INTO vehicles (name, fuel_norm) VALUES
    ('KAMAZ-01', 32.0),
    ('KAMAZ-02', 32.0),
    ('MAN-07',   28.0),
    ('TATRA-09', 30.0);

INSERT INTO drivers (name) VALUES
    ('Ivanov'),
    ('Petrov'),
    ('Sidorov');

INSERT INTO trips (vehicle_id, driver_id, km, trip_date) VALUES
    (1, 1,    42.5, '2026-11-02'),
    (2, 2,    18.0, '2026-11-02'),
    (1, 1,    30.2, '2026-11-03'),
    (3, 2,    55.1, '2026-11-03'),
    (3, NULL, 12.9, '2026-11-04'),
    (2, 1,    24.4, '2026-11-04');