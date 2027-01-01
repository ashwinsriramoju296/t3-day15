# PRD: AIRCOM

## Product
Aviation communication readiness scorecard for Monaco aviation teams.

## Industry (locked)
- Primary: 28 Aviation Communication

## Country
Monaco.

## Promise
Monaco aviation teams see low-visibility hours and communication readiness
from real Open-Meteo weather, so flights can be planned with audit.

## Problem source
Open-Meteo Forecast API, Monaco 43.74N 7.42E, fetched 2027-01-02.
URL: https://open-meteo.com/en/docs
Number: min visibility 3920 m; peak wind 38.0 km/h; max temp 12.4 C on the
24-hour slice.

## Prototype
Python package `day15/aircom/` with CLI and tests.

## Pricing
EUR 110 per site per month (annual EUR 1,100), buyer: Monaco aviation and
helicopter operators, channel: direct outbound plus Riviera aviation events,
includes readiness scorecard, low-visibility log and CSV export.

## Skills applied
Saved account skill: ponytail.
Thinking skills: First-principles, Systems, Data-driven, Constraint analysis,
Trade-off prioritisation.

## Test result
PASS (10/10 tests on the committed 24-hour slice).

## Proof link
https://github.com/ashwinsriramoju296/t3-day15/tree/main/day15/aircom