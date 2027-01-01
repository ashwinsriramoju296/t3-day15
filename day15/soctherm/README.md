# SOCTHERM

System on Chip (SoC) (industry 43) thermal stress scorecard for Bahrain.

Promise: Bahrain chip teams see SoC thermal stress hours and humidity derating
from real Open-Meteo weather, so parts can be qualified with audit.

Source: Open-Meteo Forecast API, Bahrain 26.03N 50.51E, fetched 2027-01-02.
Peak temp 20.0 C; max humidity 84%; max wind 30.1 km/h on the 24-hour slice.

## Run

    python -m day15.soctherm.cli --data day15/soctherm/data/slice.json

## Tests

    python -m pytest day15/soctherm/tests -q