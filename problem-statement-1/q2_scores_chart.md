# Q2: Data Processing and Visualization

## Prompt Question

> Data Processing and Visualization: Given a dataset containing information about students' test scores, fetch the data from an API, calculate the average score, and create a bar chart to visualize the data.

## Assumptions

- Since no external API is specified, assuming one as: `www.api.com` (`https://www.api.com/scores`)
- Assuming the JSON structure is a list of records with fields: `name` (string), `score` (int/float)
- Records missing a `name` or having a non-numeric `score` (including booleans or `None`) are skipped.

## Implementation Overview

- **Source Code:** [q2_scores_chart.py](./q2_scores_chart.py)
- **Validation Guard:** `fetch_scores()` validates that the parsed JSON payload is a `list` of dictionaries and explicitly rejects boolean values (`isinstance(score, bool)`) alongside non-numeric types since `bool` is a subclass of `int` in Python.
- **Mean Calculation:** `calculate_average()` computes the arithmetic mean across all valid student score records (`float` values).
- **Bar Chart Visualization:** `plot_scores()` renders a `matplotlib` bar chart of student scores (`steelblue` bars with `black` edges), adds a dashed red horizontal reference line (`plt.axhline`) indicating the average score, and annotates each bar with its exact score value.

## How to Run

**Dependencies:** `requests`, `matplotlib`

```bash
python q2_scores_chart.py
```
