# Virtual sensor interface specification (Task 01)

## Interface
`read_samples(path)` in `sensor.py` reads a UTF-8 CSV file and yields one record per data row, in file order.
Command line: `python sensor.py INPUT.csv OUTPUT.csv`

## Input fields (all required, in this order)
| Field | Type | Rule |
|---|---|---|
| sample_id | text | `SAMPLE-` and 4 digits, unique within a file |
| timestamp | text | ISO 8601 UTC, `YYYY-MM-DDTHH:MM:SSZ` |
| sensor | enum | `voltage`, `current`, `temperature` |
| value | number | finite, within the sensor's range |
| threshold | number | same unit and range as value |
| status | enum | `open`, `pending`, `closed` |

## Units and ranges (assumed, not given by the data dictionary)
| sensor | unit | range (inclusive) |
|---|---|---|
| voltage | V | 0 to 100 |
| current | A | 0 to 100 |
| temperature | degC | -40 to 125 |

## Added output fields
| Field | Meaning |
|---|---|
| unit | unit for the sensor; empty if the sensor is missing or unknown |
| over_threshold | `true` if value > threshold, `false` otherwise (equal is false); empty for invalid rows |
| valid | `true` if every rule passes |
| errors | reasons, separated by `; ` |

## Errors
- Invalid rows are kept and flagged. Missing values are never filled in.
- If any field is missing, only the missing fields are reported for that row.
- A wrong header (including an empty file), no data rows, or an unreadable file stops the run with `ERROR:` and a non-zero exit code.
