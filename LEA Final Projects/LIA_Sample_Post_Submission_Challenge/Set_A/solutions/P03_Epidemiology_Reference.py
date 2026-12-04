import pandas as pd
import matplotlib.pyplot as plt

# Project-specific context: Use the cleaned, sorted cases DataFrame. Cases is the supplied cumulative case-count column.
# Input file in the project handout: data/Region,Date,Cases.txt
# Assumption: the existing project has already loaded and cleaned the data into `df`.

# B1 — Find the row with the highest measurement
# Using your cleaned DataFrame, find the row with the highest value in the project measurement column. Display the identifying column and the measurement. Use `.idxmax()` and `.loc[]`.
max_idx = df['Cases'].idxmax()
max_row = df.loc[max_idx]
print(max_row[['Region', 'Cases']])

# B2 — Display above-average records
# Calculate the average of the project measurement column. Display only the rows whose measurement is greater than that average. Display the identifying column and the measurement.
average_value = df['Cases'].mean()
above_average = df[df['Cases'] > average_value]
print(above_average[['Region', 'Cases']])

# B3 — Make a simple bar chart by group
# Calculate the average project measurement for each group (station, person, region, or patient, as appropriate). Use the result to make a bar chart with a title and axis labels.
group_average = df.groupby('Region')['Cases'].mean()
plt.figure()
plt.bar(group_average.index, group_average.values)
plt.title('Average Case count by Region')
plt.xlabel('Region')
plt.ylabel('Average Case count (cases)')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
