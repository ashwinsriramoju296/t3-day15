# PRD: STOREGRID

## Product
Energy storage dispatch stress scorecard for Kuwait grid operators.

## Industry (locked)
- Primary: 9 Energy Storage / Transmission

## Country
Kuwait.

## Promise
Kuwait grid operators see storage stress hours and peak discharge from real
Open-Meteo weather, so storage can be dispatched with audit.

## Problem source
Open-Meteo Forecast API, Kuwait City 29.3759N 47.9774E, fetched 2027-01-02.
URL: https://open-meteo.com/en/docs
Number: peak shortwave radiation 636 W/m2; max wind 17.2 km/h; max temp 17.5 C
on the 24-hour slice.

## Prototype
Python package `day15/storegrid/` with CLI and tests.

## Pricing
KWD 120 per node per month (annual KWD 1,200), buyer: Kuwait grid and
storage operators, channel: direct outbound plus Kuwait energy events, includes
hourly stress scorecard, dispatch log and CSV export.

## Skills applied
Saved account skill: ponytail.
Thinking skills: First-principles, Systems, Data-driven, Constraint analysis,
Trade-off prioritisation.

## Test result
PASS (9/9 tests on the committed 24-hour slice).

## Proof link
https://github.com/ashwinsriramoju296/t3-day15/tree/main/day15/storegrid