# AIRCOM

Aviation Communication (industry 28) readiness scorecard for Monaco.

Promise: Monaco aviation teams see low-visibility hours and communication
readiness from real Open-Meteo weather, so flights can be planned with audit.

Source: Open-Meteo Forecast API, Monaco 43.74N 7.42E, fetched 2027-01-02.
Min visibility 3920 m; peak wind 38.0 km/h; max temp 12.4 C on the 24-hour slice.

## Run

    python -m day15.aircom.cli --data day15/aircom/data/slice.json

## Tests

    python -m pytest day15/aircom/tests -q