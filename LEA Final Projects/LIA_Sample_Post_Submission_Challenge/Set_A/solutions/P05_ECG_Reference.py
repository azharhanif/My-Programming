import pandas as pd
import matplotlib.pyplot as plt

# Project-specific context: Use the cleaned ECG DataFrame. For maximum signal magnitude, create an absolute-value column first, because ECG values may be negative.
# Input file in the project handout: data/ECG_sample.csv
# Assumption: the existing project has already loaded and cleaned the data into `df`.

# B1 — Find the row with the highest measurement
# Using your cleaned DataFrame, find the row with the highest value in the project measurement column. Display the identifying column and the measurement. Use `.idxmax()` and `.loc[]`.
max_idx = df['ECG'].idxmax()
max_row = df.loc[max_idx]
print(max_row[['PatientID', 'ECG']])

# B2 — Display above-average records
# Calculate the average of the project measurement column. Display only the rows whose measurement is greater than that average. Display the identifying column and the measurement.
average_value = df['ECG'].mean()
above_average = df[df['ECG'] > average_value]
print(above_average[['PatientID', 'ECG']])

# B3 — Make a simple bar chart by group
# Calculate the average project measurement for each group (station, person, region, or patient, as appropriate). Use the result to make a bar chart with a title and axis labels.
group_average = df.groupby('PatientID')['ECG'].mean()
plt.figure()
plt.bar(group_average.index, group_average.values)
plt.title('Average ECG value by PatientID')
plt.xlabel('PatientID')
plt.ylabel('Average ECG value (signal units)')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

# Optional correction for an absolute-magnitude maximum (if requested):
df['ECG_abs'] = df['ECG'].abs()
largest_abs_idx = df['ECG_abs'].idxmax()
print(df.loc[largest_abs_idx, ['PatientID', 'Time', 'ECG', 'ECG_abs']])
