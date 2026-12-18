# ============================================================
# Name: Yash Raj Singh
# Roll Number: RU-25-11631
# Course: B.Tech Computer Science Engineering
# Unit: Unit 5
# Question: Q5.1
# Program: End-to-End Sales Data Cleaning & Aggregation
# ============================================================
"""End-to-end sales data cleaning, Series alignment, and aggregation with Pandas.

Loads `sales_data.csv` (16 genuine transactions + 2 exact duplicates with
intentional missing values), removes duplicates, imputes missing values using
column median/mode, demonstrates Series arithmetic, index alignment, loc/iloc
selection, groupby().agg() summaries, describe(), and exports
`cleaned_sales_data.csv` while preserving the original raw dataset.
"""

from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
RAW_CSV = BASE_DIR / "sales_data.csv"
CLEANED_CSV = BASE_DIR / "cleaned_sales_data.csv"


def load_raw_sales(raw_path: Path = RAW_CSV) -> pd.DataFrame:
    """Load the raw sales CSV into a Pandas DataFrame."""
    if not raw_path.exists():
        raise FileNotFoundError(f"Raw sales CSV not found: {raw_path}")
    return pd.read_csv(raw_path)


def clean_sales_dataframe(df_raw: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Remove duplicate rows and impute missing numeric/categorical values."""
    df = df_raw.copy()

    missing_before = df.isna().sum().to_dict()
    duplicate_count = int(df.duplicated().sum())

    # Remove exact duplicate transactions.
    df = df.drop_duplicates(keep="first").reset_index(drop=True)

    # Median imputation for numeric columns.
    numeric_cols = ["Units_Sold", "Unit_Price"]
    numeric_medians: dict[str, float] = {}
    for col in numeric_cols:
        median_val = float(df[col].median())
        numeric_medians[col] = median_val
        df[col] = df[col].fillna(median_val)

    # Mode imputation for categorical columns.
    categorical_cols = ["Region", "Category"]
    categorical_modes: dict[str, str] = {}
    for col in categorical_cols:
        mode_val = str(df[col].mode().iloc[0])
        categorical_modes[col] = mode_val
        df[col] = df[col].fillna(mode_val)

    missing_after = df.isna().sum().to_dict()

    # Series arithmetic: compute Total_Sales = Units_Sold * Unit_Price.
    units_series = df["Units_Sold"]
    price_series = df["Unit_Price"]
    df["Total_Sales"] = units_series * price_series

    # Explicit data alignment demonstration using Series indexed by Order_ID.
    promo_discount = pd.Series(
        {"ORD1001": 0.05, "ORD1004": 0.03, "ORD1011": 0.04, "ORD9999": 0.10},
        name="Promo_Rate",
    )
    sales_by_order = df.set_index("Order_ID")["Total_Sales"]
    aligned_discount = sales_by_order.mul(promo_discount, fill_value=0.0)
    df["Discount_Applied"] = df["Order_ID"].map(aligned_discount).round(2)
    df["Net_Sales"] = (df["Total_Sales"] - df["Discount_Applied"]).round(2)

    stats = {
        "raw_rows": len(df_raw),
        "cleaned_rows": len(df),
        "duplicate_count": duplicate_count,
        "missing_before": missing_before,
        "missing_after": missing_after,
        "numeric_medians": numeric_medians,
        "categorical_modes": categorical_modes,
    }
    return df, stats


def main() -> None:
    """Run the complete sales data cleaning and aggregation pipeline."""
    print("=" * 72)
    print("UNIT 5 - Q5.1: END-TO-END SALES DATA CLEANING & AGGREGATION")
    print("Student: Yash Raj Singh | Roll No: RU-25-11631")
    print("=" * 72)

    df_raw = load_raw_sales()
    print(f"\nLoaded raw dataset: {RAW_CSV.name} ({len(df_raw)} rows, {len(df_raw.columns)} columns)")
    print("\nMissing values BEFORE cleaning:")
    print(df_raw.isna().sum().to_string())
    print(f"\nExact duplicate rows detected: {int(df_raw.duplicated().sum())}")

    df_clean, stats = clean_sales_dataframe(df_raw)

    print("\nImputation Summary:")
    print(f"  Numeric Medians   : {stats['numeric_medians']}")
    print(f"  Categorical Modes : {stats['categorical_modes']}")
    print("\nMissing values AFTER cleaning:")
    print(df_clean.isna().sum().to_string())

    # Demonstrate loc and iloc selection.
    high_value_loc = df_clean.loc[
        df_clean["Total_Sales"] >= 50000, ["Order_ID", "Region", "Product", "Total_Sales"]
    ]
    print("\nHigh-Value Orders via .loc (Total_Sales >= 50,000):")
    print(high_value_loc.to_string(index=False))

    print("\nFirst 5 Rows (Columns 0-5) via .iloc:")
    print(df_clean.iloc[:5, :6].to_string(index=False))

    # Grouped summaries using groupby() + agg().
    region_summary = df_clean.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"])
    category_summary = df_clean.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"])

    print("\nRegion-Wise Sales Summary (sum, mean, count):")
    print(region_summary.round(2).to_string())

    print("\nCategory-Wise Sales Summary (sum, mean, count):")
    print(category_summary.round(2).to_string())

    print("\nDescriptive Statistics (describe()):")
    print(df_clean[["Units_Sold", "Unit_Price", "Total_Sales", "Net_Sales"]].describe().round(2).to_string())

    df_clean.to_csv(CLEANED_CSV, index=False)
    print(f"\nCleaned dataset exported successfully to: {CLEANED_CSV.name}")
    print(f"Original raw file preserved untouched   : {RAW_CSV.name}")


if __name__ == "__main__":
    main()
