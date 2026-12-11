# Netflix Movies and TV Shows — Data Cleaning & Preprocessing

This project follows the file organization and cleaning workflow of the referenced GitHub Data Cleaning & Preprocessing repository, adapted to the supplied `netflix_titles.csv` dataset.

## Dataset
The dataset contains Netflix movie and TV-show metadata, including title, type, director, cast, country, date added, release year, rating, duration, genres, and description.

## Files
- `netflix_titles.csv` — original uploaded dataset.
- `raw_data_with_mistakes.csv` — raw CSV copy, preserving naturally occurring missing values.
- `cleaning_script.py` — reproducible Python cleaning program.
- `cleaned_data.csv` — main cleaned dataset.
- `cleaned_data_without_data.csv` — complete-case dataset with rows containing original missing values excluded.
- `data_profile.csv` — column types, missing-value counts, and unique-value counts.
- `outliers_report.csv` — release-year values flagged by the IQR method.
- `CHANGES_SUMMARY.md` — cleaning steps and results.
- `missing_values.png`, `outliers_boxplot.png`, `content_type_distribution.png`, `release_year_trend.png` — analysis charts.
- `raw_data_preview.png`, `cleaned_data_preview.png` — dataset preview images.

## Requirements
Python 3.9 or newer:
```bash
pip install pandas numpy matplotlib
```

## Run
Keep `netflix_titles.csv` in the same folder as `cleaning_script.py`, then run:
```bash
python cleaning_script.py
```

## Cleaning workflow
1. Load and inspect the source data.
2. Check missing values and duplicate rows.
3. Remove exact duplicate rows.
4. Normalize text whitespace and standardize selected category values.
5. Convert `release_year` to numeric and parse `date_added`.
6. Use `Unknown` for missing categorical details that cannot be reliably inferred.
7. Detect release-year outliers using IQR; retain them unless separately validated as errors.
8. Export the main cleaned dataset, complete-case dataset, reports, and charts.

## Important note
The raw file already contains missing values. This project does not add fake errors to the user's data. The `raw_data_with_mistakes.csv` filename is retained to match the reference repository's structure, but it preserves the uploaded source as-is.
