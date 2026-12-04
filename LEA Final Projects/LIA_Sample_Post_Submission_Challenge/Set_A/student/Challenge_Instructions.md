# Set A — Easy Post-Submission Challenge

**Difficulty:** introductory / similar to the short extensions in the Water Quality sample solution.
**Focus:** Simple maximum, average filter, and a basic bar chart.

## Instructions
- Work with your own submitted project and its existing cleaned/analysed DataFrame.
- Do not rewrite the original project or repeat its full analysis.
- Use Pandas operations already practised in class.
- For Part B, answer **any TWO** of the three coding questions.
- Your code should print the requested result. For a chart, show the chart with `plt.show()`.
- The instructor will identify the correct DataFrame and column names for your project if your variable names differ from the examples.

## Marks
| Part | Requirement | Marks |
|---|---|---:|
| A | Answer any ONE of the three short questions | 8 |
| B | Complete any TWO of the three coding questions (8 marks each) | 16 |
| **Total** | | **24** |

## Part A — Short questions (answer any ONE, 8 marks)

### A1. What does `df.head()` display?

Write your answer in your own words.

### A2. What does `.idxmax()` return?

Write your answer in your own words.

### A3. Why do we use `.copy()` after filtering a DataFrame?

Write your answer in your own words.

## Part B — Coding (answer any TWO, 8 marks each)

### B1 — Find the row with the highest measurement

Using your cleaned DataFrame, find the row with the highest value in the project measurement column. Display the identifying column and the measurement. Use `.idxmax()` and `.loc[]`.

### B2 — Display above-average records

Calculate the average of the project measurement column. Display only the rows whose measurement is greater than that average. Display the identifying column and the measurement.

### B3 — Make a simple bar chart by group

Calculate the average project measurement for each group (station, person, region, or patient, as appropriate). Use the result to make a bar chart with a title and axis labels.

## Project-specific column guide

Use the project row matching your group's project. These are the expected source columns after the normal project cleaning/parsing stage.

| Project | Identifier | Group column | Measurement | Date/time |
|---|---|---|---|---|
| P01_Air_Quality | `SampleID` | `StationID` | `PM2_5` | `Date` |
| P02_Nutrition | `PersonID` | `PersonID` | `Calories` | `Date` |
| P03_Epidemiology | `Region` | `Region` | `Cases` | `Date` |
| P05_ECG | `PatientID` | `PatientID` | `ECG` | `Time` |
| P08_Climate | `Station` | `Station` | `Temperature` | `Date` |
| P09_Lung_Function | `PatientID` | `PatientID` | `Volume` | `Time` |

**Note for ECG:** If your selected task is to find the largest signal magnitude, first create an absolute-value column such as `df['ECG_abs'] = df['ECG'].abs()` and use that column for `.idxmax()`. This avoids treating a large negative signal as a small value.

**Note for Nutrition:** `Calories` is available only after the `FoodString` field has been split into its component columns, as required by the project. Use the parsed DataFrame from your project.

## Imports
For coding questions involving charts, ensure your project already has:
```python
import matplotlib.pyplot as plt
```
