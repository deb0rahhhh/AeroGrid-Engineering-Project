#AeroGrid Script
import pandas as pd

#Loading the telemetry data from the CSV file
df = pd.read_csv('telemetry_data.csv')

#Check for missing values in every column
print(df.isna().sum())

#Confirm the numeric columns are read as numbers and not text
print(df.dtypes)

#This is to calculate the avg temp for each turbine across the 24hr sample timeframe
temp_avg= df.groupby('turbine_id')['temperature_c'].mean()
print(temp_avg)

#Flag the turbines whose avg temp exceeds 85 degrees
failed_temp = temp_avg[temp_avg > 85]
print(failed_temp)

#Flag any turbine with at least one vibration reading above 15.0 mm/s
failed_vibration = df[df['vibration_mm_s'] > 15]
print(failed_vibration)

#Combine both checks into one list of turbines needing urgent maintenance, with no duplicates
failing_turbines = set(failed_temp.index) | set(failed_vibration['turbine_id'])
print("Turbines requiring urgent maintenance:", failing_turbines)
