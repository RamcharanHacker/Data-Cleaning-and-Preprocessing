"""
Netflix Movies and TV Shows — Data Cleaning & Preprocessing
Run: python cleaning_script.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
INPUT = HERE / "netflix_titles.csv"

def iqr_bounds(series):
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr

def main():
    df = pd.read_csv(INPUT)
    print("Original shape:", df.shape)
    print("Missing values before cleaning:\\n", df.isna().sum())
    print("Exact duplicate rows:", int(df.duplicated().sum()))

    missing = df.isna().sum()
    profile = pd.DataFrame({
        "column": df.columns,
        "data_type": [str(df[c].dtype) for c in df.columns],
        "missing_values": [int(df[c].isna().sum()) for c in df.columns],
        "unique_values": [int(df[c].nunique(dropna=True)) for c in df.columns],
    })
    profile.to_csv(HERE / "data_profile.csv", index=False)
    missing[missing > 0].sort_values(ascending=False).plot(
        kind="bar", title="Missing Values by Column — Raw Netflix Dataset"
    )
    plt.xlabel("Column")
    plt.ylabel("Missing values")
    plt.tight_layout()
    plt.savefig(HERE / "missing_values.png", dpi=180)
    plt.close()

    df = df.drop_duplicates()
    text_cols = ["type", "title", "director", "cast", "country",
                 "rating", "duration", "listed_in", "description"]
    for col in text_cols:
        df[col] = df[col].astype("string").str.strip().str.replace(r"\s+", " ", regex=True)
        df[col] = df[col].replace("", pd.NA)

    df["type"] = df["type"].str.title()
    df["rating"] = df["rating"].str.upper()
    df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")
    df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

    for col in ["director", "cast", "country", "rating", "duration"]:
        df[col] = df[col].fillna("Unknown")
    df["date_added"] = df["date_added"].dt.strftime("%Y-%m-%d").fillna("Unknown")

    df.columns = [c.strip().lower().replace(" ", "_").replace("-", "_").replace("(", "").replace(")", "")
                  for c in df.columns]
    df.to_csv(HERE / "cleaned_data.csv", index=False)

    complete = pd.read_csv(INPUT).drop_duplicates().dropna().copy()
    for col in text_cols:
        complete[col] = complete[col].astype("string").str.strip().str.replace(r"\s+", " ", regex=True)
    complete["type"] = complete["type"].str.title()
    complete["rating"] = complete["rating"].str.upper()
    complete["release_year"] = pd.to_numeric(complete["release_year"], errors="coerce")
    complete["date_added"] = pd.to_datetime(complete["date_added"], errors="coerce").dt.strftime("%Y-%m-%d")
    complete.columns = [c.strip().lower().replace(" ", "_").replace("-", "_").replace("(", "").replace(")", "")
                        for c in complete.columns]
    complete.to_csv(HERE / "cleaned_data_without_data.csv", index=False)

    low, high = iqr_bounds(df["release_year"])
    outliers = df.loc[(df["release_year"] < low) | (df["release_year"] > high),
                      ["show_id", "title", "release_year"]].copy()
    outliers["outlier_column"] = "release_year"
    outliers.to_csv(HERE / "outliers_report.csv", index=False)

    df["release_year"].dropna().plot(kind="box", vert=False, title="Release Year Outlier Analysis (IQR)")
    plt.xlabel("Release year")
    plt.tight_layout()
    plt.savefig(HERE / "outliers_boxplot.png", dpi=180)
    plt.close()

    df["type"].value_counts().plot(kind="bar", title="Netflix Content Type Distribution")
    plt.xlabel("Content type")
    plt.ylabel("Number of titles")
    plt.tight_layout()
    plt.savefig(HERE / "content_type_distribution.png", dpi=180)
    plt.close()

    df["release_year"].value_counts().sort_index().tail(30).plot(
        kind="line", title="Titles by Release Year (Most Recent 30 Years in Dataset)"
    )
    plt.xlabel("Release year")
    plt.ylabel("Number of titles")
    plt.tight_layout()
    plt.savefig(HERE / "release_year_trend.png", dpi=180)
    plt.close()

    print("Cleaned shape:", df.shape)
    print("Missing values after cleaning:", int(df.isna().sum().sum()))
    print("Complete-case rows:", len(complete))
    print("Release-year outliers flagged:", len(outliers))
    print("Saved cleaned CSV files, report, and charts.")

if __name__ == "__main__":
    main()
