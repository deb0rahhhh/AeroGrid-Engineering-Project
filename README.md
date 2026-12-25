# AeroGrid: Wind Turbine Anomaly Detection

An individual project from Bright Network's Internship Experience UK (IEUK) 2026, Technology and Engineering, completed on 17 and 18 June 2026. AeroGrid is the company in the brief. I used sensor data to find which wind turbines needed urgent maintenance, then proposed a more reliable way to collect and store that data.

## Problem
AeroGrid needed to know which turbines were failing. Its sensors also wrote straight to a single database, so a crash meant losing data permanently.

The brief supplied the dataset and two alert rules:
- **Temperature:** the turbine's average is above 85°C
- **Vibration:** a reading is above 15 mm/s

## Data
`telemetry_data.csv` has 5,000 readings from 10 turbines, one per minute, with five columns: timestamp, turbine ID, temperature, vibration and rotor speed (rpm).

## Approach
- Checked for missing values and confirmed the numeric columns were read as numbers
- Used pandas to average the temperature for each turbine and apply the temperature rule
- Filtered for readings above the vibration limit
- Combined both checks into one list of turbines
- Wrote a Dockerfile so the script can run in a container
- Drew an architecture diagram and wrote a short engineering report

## Results
The script flags two of the ten turbines:

| Turbine | Rule broken | Evidence |
|---|---|---|
| **T-04** | Temperature | Averaged 90.6°C. The other nine averaged between 64°C and 68°C. |
| **T-07** | Vibration | All 507 of its readings were above 15 mm/s. No other turbine went above 12 mm/s. |

## Proposed architecture
This part is a design only and was not built. It puts a message queue (such as Kafka or Kinesis) between the sensors and the processing step, so readings are held safely if something downstream fails. A stream processor then applies the rules and sends data to hot storage for live monitoring or cold storage for long-term analysis.

![Proposed architecture: sensors, message queue, stream processor, then hot and cold storage](architecture_diagram.png)

## Tech stack
Python, pandas, Docker

## What's in this repo
- `aerogrid_script.py`: the analysis script
- `Dockerfile`: container setup
- `telemetry_data.csv`: the dataset
- `architecture_diagram.png`: the proposed design
- `AeroGrid Engineering Report.pdf`: the report as submitted

## How to run
With Docker:
```bash
git clone https://github.com/deb0rahhhh/AeroGrid-Engineering-Project.git
cd AeroGrid-Engineering-Project
docker build -t aerogrid .
docker run --rm aerogrid
```

Without Docker:
```bash
pip install pandas
python aerogrid_script.py
```

The last line of the output lists T-04 and T-07. Their order can vary.

## Notes on the submitted report
I have left the report as I submitted it. Two details need correcting:
- It calls the data a 24-hour sample, as the brief did. The timestamps run from 15 to 19 April 2026, about 83 hours.
- It gives the other turbines' average temperatures as 64-67°C. T-07 averaged 67.8°C, so the range is 64-68°C.

## Reflection
This was my first time delivering something end-to-end to a tight deadline: data exploration, code, a Dockerfile and a report that had to make sense to someone who wasn't in my head the whole time. It taught me a lot about scoping fast and communicating findings clearly rather than just getting to a "correct" answer.
