# PRD: SOCTHERM

## Product
System on Chip thermal stress scorecard for Bahrain chip teams.

## Industry (locked)
- Primary: 43 System on Chip (SoC)

## Country
Bahrain.

## Promise
Bahrain chip teams see SoC thermal stress hours and humidity derating from
real Open-Meteo weather, so parts can be qualified with audit.

## Problem source
Open-Meteo Forecast API, Bahrain 26.03N 50.51E, fetched 2027-01-02.
URL: https://open-meteo.com/en/docs
Number: peak temp 20.0 C; max humidity 84%; max wind 30.1 km/h on the
24-hour slice.

## Prototype
Python package `day15/soctherm/` with CLI and tests.

## Pricing
BHD 90 per design per month (annual BHD 972), buyer: Bahrain chip and
embedded teams, channel: direct outbound plus Gulf semiconductor events,
includes thermal stress scorecard, derating log and CSV export.

## Skills applied
Saved account skill: ponytail.
Thinking skills: First-principles, Systems, Data-driven, Constraint analysis,
Trade-off prioritisation.

## Test result
PASS (9/9 tests on the committed 24-hour slice).

## Proof link
https://github.com/ashwinsriramoju296/t3-day15/tree/main/day15/soctherm