import pandas as pd
import matplotlib.pyplot as plt

# Project-specific context: Use the cleaned climate DataFrame, with Date converted to datetime and Temperature converted to numeric.
# Input file in the project handout: data/Climate_sample.csv
# Assumption: the existing project has already loaded and cleaned the data into `df`.

# B1 — Find the row with the highest measurement
# Using your cleaned DataFrame, find the row with the highest value in the project measurement column. Display the identifying column and the measurement. Use `.idxmax()` and `.loc[]`.
max_idx = df['Temperature'].idxmax()
max_row = df.loc[max_idx]
print(max_row[['Station', 'Temperature']])

# B2 — Display above-average records
# Calculate the average of the project measurement column. Display only the rows whose measurement is greater than that average. Display the identifying column and the measurement.
average_value = df['Temperature'].mean()
above_average = df[df['Temperature'] > average_value]
print(above_average[['Station', 'Temperature']])

# B3 — Make a simple bar chart by group
# Calculate the average project measurement for each group (station, person, region, or patient, as appropriate). Use the result to make a bar chart with a title and axis labels.
group_average = df.groupby('Station')['Temperature'].mean()
plt.figure()
plt.bar(group_average.index, group_average.values)
plt.title('Average Temperature by Station')
plt.xlabel('Station')
plt.ylabel('Average Temperature (°C)')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
