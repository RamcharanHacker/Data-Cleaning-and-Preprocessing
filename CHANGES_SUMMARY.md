# Data Cleaning Changes Summary

## Dataset overview
- Dataset: Netflix Movies and TV Shows (`netflix_titles.csv`)
- Raw shape: 8,807 rows × 12 columns
- Cleaned shape: 8,807 rows × 12 columns
- Exact duplicate rows in raw data: 0
- Total missing cells in raw data: 4307

## Missing values found
- `director`: 2,634
- `cast`: 825
- `country`: 831
- `date_added`: 10
- `rating`: 4
- `duration`: 3

## Cleaning steps
1. Removed exact duplicate rows (if any).
2. Trimmed leading/trailing whitespace and normalized repeated spaces in text columns.
3. Standardized `type` values to title case and `rating` values to uppercase.
4. Converted `release_year` to numeric.
5. Parsed `date_added` and exported valid dates in `YYYY-MM-DD` format.
6. Filled missing `director`, `cast`, `country`, `rating`, and `duration` values with `Unknown` rather than guessing missing facts.
7. Represented missing `date_added` values as `Unknown`, because the actual date cannot be inferred safely.
8. Kept all other dataset content, including descriptions and titles, without semantic rewriting.
9. Detected `release_year` outliers using the IQR rule and saved them in `outliers_report.csv`. Outliers are flagged, not automatically deleted.
10. Exported a separate complete-case file (`cleaned_data_without_data.csv`) containing only rows that had no missing values in the original dataset.

## Validation
- Missing cells in the main cleaned dataset: 0
- Rows in complete-case dataset: 5,332
- Exact duplicate rows remaining in main cleaned dataset: 0

## Output files
- `cleaned_data.csv`: main cleaned dataset; unknown/missing categorical values are labelled `Unknown`.
- `cleaned_data_without_data.csv`: rows with no missing values in the original source.
- `outliers_report.csv`: release-year values flagged by IQR.
