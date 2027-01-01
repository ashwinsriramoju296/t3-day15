# STOREGRID

Energy Storage / Transmission (industry 9) scorecard for Kuwait grid ops.

Promise: Kuwait grid operators see storage stress hours and peak discharge
from real Open-Meteo weather, so storage can be dispatched with audit.

Source: Open-Meteo Forecast API, Kuwait City 29.3759N 47.9774E, fetched
2027-01-02. Peak shortwave radiation 636 W/m2; max wind 17.2 km/h;
max temp 17.5 C on the 24-hour slice.

## Run

    python -m day15.storegrid.cli --data day15/storegrid/data/slice.json

## Tests

    python -m pytest day15/storegrid/tests -q