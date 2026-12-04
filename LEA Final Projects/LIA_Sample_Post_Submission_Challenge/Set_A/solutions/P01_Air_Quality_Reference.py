
import pandas as pd
import matplotlib.pyplot as plt

# Project-specific context: Use the cleaned DataFrame from your air-quality project. The PM2_5 column is the project measurement used in these examples.
# Input file in the project handout: data/AirQuality_Monitor_sample.csv
# Assumption: the existing project has already loaded and cleaned the data into `df`.

# B1 — Find the row with the highest measurement
# Using your cleaned DataFrame, find the row with the highest value in the project measurement column. Display the identifying column and the measurement. Use `.idxmax()` and `.loc[]`.
max_idx = df['PM2_5'].idxmax()
max_row = df.loc[max_idx]
print(max_row[['SampleID', 'PM2_5']])

# B2 — Display above-average records
# Calculate the average of the project measurement column. Display only the rows whose measurement is greater than that average. Display the identifying column and the measurement.
average_value = df['PM2_5'].mean()
above_average = df[df['PM2_5'] > average_value]
print(above_average[['SampleID', 'PM2_5']])

# B3 — Make a simple bar chart by group
# Calculate the average project measurement for each group (station, person, region, or patient, as appropriate). Use the result to make a bar chart with a title and axis labels.
group_average = df.groupby('StationID')['PM2_5'].mean()
plt.figure()
plt.bar(group_average.index, group_average.values)
plt.title('Average PM2.5 reading by StationID')
plt.xlabel('StationID')
plt.ylabel('Average PM2.5 reading (µg/m³)')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
