# Sample data for the six Pandas final projects

These practice datasets match the input filenames, column headers, and basic formats in the supplied student-project archive. Each contains at least 40 records.

## Files

| Project | Exact input filename | Records | Columns |
|---|---|---:|---|
| P01_Air_Quality | `AirQuality_Monitor_sample.csv` | 60 | `SampleID`, `StationID`, `Date`, `PM2_5`, `PM10`, `NO2`, `Temperature_C`, `Humidity` |
| P02_Nutrition | `Nutrition_sample.csv` | 60 | `PersonID`, `Date`, `FoodString` |
| P03_Epidemiology | `Region,Date,Cases.txt` | 64 | `Region`, `Date`, `Cases` |
| P05_ECG | `ECG_sample.csv` | 200 | `PatientID`, `Time`, `ECG` |
| P08_Climate | `Climate_sample.csv` | 60 | `Date`, `Station`, `Temperature` |
| P09_Lung_Function | `spirometry_data.csv` | 100 | `PatientID`, `Time`, `Volume`, `Flow` |

## How to use

1. Open the folder for your assigned project.
2. Copy the file from its `data` folder into the matching project `data` folder.
3. Keep the filename exactly as shown.
4. Run the normal project cleaning/loading steps first. Sets A, B, and C reuse the resulting DataFrame.

## Format notes

- **P02 Nutrition:** `FoodString` remains pipe-delimited (`Food|Calories|Protein|Carbs|Fat`) to match the original input. Split/parse it before using numeric nutrition columns.
- **P03 Epidemiology:** The original filename is `Region,Date,Cases.txt`; its contents are comma-separated with headers `Region,Date,Cases`. Keep the `.txt` filename.
- **P05 ECG:** Contains time samples for four patients (`PatientID`, `Time`, `ECG`).
- **P09 Lung Function:** Contains time samples for ten patients (`PatientID`, `Time`, `Volume`, `Flow`).

All records are synthetic and intended only for programming practice. They are not real medical, environmental, or epidemiological observations.
