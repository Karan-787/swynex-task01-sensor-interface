# Task 01: Define interfaces

## Setup
Python 3.8 or later, standard library only. From this folder run `python run_tests.py`.

## Workflow (original to output)
1. `practice-data.csv` (original, unchanged)
2. `sensor.py` applies the rules in `interface-spec.md`
3. `practice-data-checked.csv` (original fields plus unit, over_threshold, valid, errors)
4. Test logs `T01.log` to `T04.log` and `validation-results.csv`

All files sit in one folder. Inputs: the files listed under Inputs. Outputs: `*-checked.csv`, `*.log`, `validation-results.csv`.

## Inputs
- Supplied: practice-data.csv (24 rows), data-dictionary.csv, validation-template.csv, mock-input.json (same records as the CSV; not used by the script).
- Synthetic, created for testing: `synthetic-missing.csv`, `synthetic-violation.csv`, `synthetic-empty.csv`.

## Assumptions (set before processing)
- Units (V, A, degC), ranges, ID format and the allowed sensor and status lists are chosen for this exercise.
- `status` is treated as an independent workflow label. It is not derived from value and threshold: the data has rows above threshold marked open, pending and closed.

## Limitations
- CSV input only; no real hardware, streaming or timing behaviour.
- Ranges are not hardware datasheet limits.
- Timestamp order and sampling interval are not checked.

## Tools
Python standard library (csv, datetime, re, math, subprocess). `sensor.py` validates; `run_tests.py` runs the four cases and saves the logs.

## Data labelling
All sample data is synthetic: the supplied practice files (fictional case) and the `synthetic-*.csv` test inputs.
