import pandas as pd
import matplotlib.pyplot as plt

# Project-specific context: Use the cleaned spirometry DataFrame. Volume and Flow are numeric columns, grouped by PatientID.
# Input file in the project handout: data/spirometry_data.csv
# Assumption: the existing project has already loaded and cleaned the data into `df`.

# B1 — Find the row with the highest measurement
# Using your cleaned DataFrame, find the row with the highest value in the project measurement column. Display the identifying column and the measurement. Use `.idxmax()` and `.loc[]`.
max_idx = df['Volume'].idxmax()
max_row = df.loc[max_idx]
print(max_row[['PatientID', 'Volume']])

# B2 — Display above-average records
# Calculate the average of the project measurement column. Display only the rows whose measurement is greater than that average. Display the identifying column and the measurement.
average_value = df['Volume'].mean()
above_average = df[df['Volume'] > average_value]
print(above_average[['PatientID', 'Volume']])

# B3 — Make a simple bar chart by group
# Calculate the average project measurement for each group (station, person, region, or patient, as appropriate). Use the result to make a bar chart with a title and axis labels.
group_average = df.groupby('PatientID')['Volume'].mean()
plt.figure()
plt.bar(group_average.index, group_average.values)
plt.title('Average Volume by PatientID')
plt.xlabel('PatientID')
plt.ylabel('Average Volume (L)')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
