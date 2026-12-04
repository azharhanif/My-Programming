# Sample data validation

| Project | Filename | Records | Columns | Status |
|---|---|---:|---|---|
| P01_Air_Quality | `AirQuality_Monitor_sample.csv` | 60 | SampleID, StationID, Date, PM2_5, PM10, NO2, Temperature_C, Humidity | PASS |
| P02_Nutrition | `Nutrition_sample.csv` | 60 | PersonID, Date, FoodString | PASS |
| P03_Epidemiology | `Region,Date,Cases.txt` | 64 | Region, Date, Cases | PASS |
| P05_ECG | `ECG_sample.csv` | 200 | PatientID, Time, ECG | PASS |
| P08_Climate | `Climate_sample.csv` | 60 | Date, Station, Temperature | PASS |
| P09_Lung_Function | `spirometry_data.csv` | 100 | PatientID, Time, Volume, Flow | PASS |

All files were loaded and checked with pandas `read_csv` (including the Epidemiology text-named CSV file).