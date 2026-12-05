# AeroGrid — Wind Turbine Anomaly Detection

A 24-hour engineering brief completed as part of the Bright Network Innovation Engineering & UK (IEUK) programme, where I had to identify which turbines in a wind farm were failing using raw telemetry data and explain why, under a hard deadline.

## Problem
AeroGrid needed to know which turbines in their fleet were showing anomalous behaviour before it became a costly failure. I was given raw sensor telemetry and had 24 hours to investigate, build a working solution, and document my reasoning like I would for a real engineering team.

## Approach
- Explored the telemetry data with pandas to understand normal vs. abnormal turbine behaviour - Identified **T-04** and **T-07** as the anomalous turbines based on [brief note on what signal e.g. deviation in output/vibration/temperature patterns]
- Built a very simple Python script to flag anomalies programmatically rather than by eye
- Containerised the solution with Docker so it could run consistently outside my own machine
- Produced an architecture diagram and a written engineering report explaining the reasoning, not just the result

## Results
Correctly identified turbines T-04 and T-07 as failing, submitted on time with full supporting documentation.

## Tech stack
Python, pandas, Docker

## What's in this repo
- `aerogrid_script.py` — main analysis script
- `Dockerfile.txt` — containerisation setup
- `architecture-diagram.png` — system overview
- `AeroGrid Engineering Report.pdf` — full write-up of approach and findings
- `telemetry_data.csv` - dataset

## How to run
```bash
git clone [repo-url]
cd aerogrid
docker build -t aerogrid .
docker run aerogrid
```

## Reflection
This was my first time working under real time pressure to deliver something end-to-end — data exploration, code, containerisation, and a report that had to make sense to someone who wasn't in my head the whole time. It taught me a lot about scoping fast and communicating findings clearly rather than just getting to a "correct" answer.
