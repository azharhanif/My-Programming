import pandas as pd
import matplotlib.pyplot as plt

# Project-specific context: Use the DataFrame after splitting FoodString into Food, Calories, Protein, Carbs, and Fat columns. Use the exact column names in your own parsed DataFrame.
# Input file in the project handout: data/Nutrition_sample.csv
# Assumption: the existing project has already loaded and cleaned the data into `df`.

# B1 — Find the row with the highest measurement
# Using your cleaned DataFrame, find the row with the highest value in the project measurement column. Display the identifying column and the measurement. Use `.idxmax()` and `.loc[]`.
max_idx = df['Calories'].idxmax()
max_row = df.loc[max_idx]
print(max_row[['PersonID', 'Calories']])

# B2 — Display above-average records
# Calculate the average of the project measurement column. Display only the rows whose measurement is greater than that average. Display the identifying column and the measurement.
average_value = df['Calories'].mean()
above_average = df[df['Calories'] > average_value]
print(above_average[['PersonID', 'Calories']])

# B3 — Make a simple bar chart by group
# Calculate the average project measurement for each group (station, person, region, or patient, as appropriate). Use the result to make a bar chart with a title and axis labels.
group_average = df.groupby('PersonID')['Calories'].mean()
plt.figure()
plt.bar(group_average.index, group_average.values)
plt.title('Average Calories by PersonID')
plt.xlabel('PersonID')
plt.ylabel('Average Calories (kcal)')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

# Reminder: these examples require a parsed DataFrame with a numeric Calories column.
# If your project uses a different column name, use that exact name instead.
