# SWYNEX Internship – Task 03: Test Sensor Logic

## Objective
Test the supplied fictional sensor-monitor data for missing samples/required fields and values above the documented threshold.

## Files
- `practice-data.csv` – unchanged supplied practice input (24 records, 6 fields).
- `sensor_test_results.csv` – working output with `missing_fields`, `threshold_exceeded`, and `validation_result`.
- `validation-results.csv` – expected result, observed result, pass/fail, and evidence for four test cases.
- `test-summary.txt` – concise result summary.
- `test_sensor_logic.py` – reproducible Python validation script.

## Tools
Python 3 and pandas.

## Setup and run
1. Install Python 3.
2. Install pandas: `python -m pip install pandas`
3. Keep `practice-data.csv` and `test_sensor_logic.py` in the same folder.
4. Run: `python test_sensor_logic.py`
5. The script creates/overwrites `sensor_test_results.csv` and prints a summary.

## Validation rules and assumptions
Required fields are `sample_id`, `timestamp`, `sensor`, `value`, `threshold`, and `status`.
- Missing required field: mark `MISSING_REQUIRED_DATA`; preserve blanks (do not replace with zero).
- `value > threshold`: mark `OUT_OF_RANGE`.
- Otherwise: mark `NORMAL`.
- Empty input: report `MISSING_INPUT` and zero records.

**Assumption:** The data dictionary calls `value` and `threshold` fictional practice values but does not define sensor-specific physical ranges or units. For this exercise only, `threshold` is treated as an upper limit. A domain expert would need to confirm actual units and lower/upper limits before using this logic on real hardware.

## Validation evidence
See `validation-results.csv`. It includes:
- T01 normal record (`SAMPLE-0001`, 42 <= 60).
- T02 empty input (synthetic empty-input test).
- T03 threshold violation (`SAMPLE-0004`, 87 > 48).
- T04 missing required value (synthetic missing-value test).

Synthetic cases are explicitly labeled and are not presented as supplied measurements.

## Limitations
- This is a simulated data-validation exercise, not a hardware test.
- No sensor calibration, physical units, device connectivity, or production data are involved.
- The supplied practice data contains no blank required fields, so missing-field behavior is demonstrated using a clearly labeled synthetic test case.
