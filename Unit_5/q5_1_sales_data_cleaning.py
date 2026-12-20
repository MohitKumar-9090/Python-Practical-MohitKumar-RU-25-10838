# Name: Mohit Kumar | Roll Number: RU-25-10838 | Unit: 5 | Question Number: 5.1
"""End-to-end Pandas sales-data cleaning and aggregation."""

from pathlib import Path

import pandas as pd


OUTPUT_DIR = Path(__file__).resolve().parent
SOURCE_PATH = OUTPUT_DIR / "sales_transactions.csv"
CLEANED_PATH = OUTPUT_DIR / "cleaned_sales_report.csv"


def create_sales_dataframe() -> pd.DataFrame:
    """Create 16 original rows with missing values, then add two duplicates."""
    rows = [
        {"Order_ID": "ORD001", "Date": "2026-11-01", "Region": "North", "Category": "Electronics", "Product": "Mouse", "Units_Sold": 4, "Unit_Price": 799},
        {"Order_ID": "ORD002", "Date": "2026-11-02", "Region": "South", "Category": "Home", "Product": "Bottle", "Units_Sold": 6, "Unit_Price": 549},
        {"Order_ID": "ORD003", "Date": "2026-11-03", "Region": "East", "Category": "Stationery", "Product": "Notebook", "Units_Sold": 15, "Unit_Price": 120},
        {"Order_ID": "ORD004", "Date": "2026-11-04", "Region": "West", "Category": "Electronics", "Product": "Keyboard", "Units_Sold": None, "Unit_Price": 1199},
        {"Order_ID": "ORD005", "Date": "2026-11-05", "Region": "North", "Category": "Books", "Product": "Python Book", "Units_Sold": 3, "Unit_Price": None},
        {"Order_ID": "ORD006", "Date": "2026-11-06", "Region": "South", "Category": None, "Product": "Desk Lamp", "Units_Sold": 5, "Unit_Price": 899},
        {"Order_ID": "ORD007", "Date": "2026-11-07", "Region": "East", "Category": "Home", "Product": "Mug", "Units_Sold": 9, "Unit_Price": 299},
        {"Order_ID": "ORD008", "Date": "2026-11-08", "Region": "West", "Category": "Books", "Product": "Data Book", "Units_Sold": 2, "Unit_Price": 999},
        {"Order_ID": "ORD009", "Date": "2026-11-09", "Region": "North", "Category": "Stationery", "Product": "Pen Set", "Units_Sold": 12, "Unit_Price": 180},
        {"Order_ID": "ORD010", "Date": "2026-11-10", "Region": "South", "Category": "Electronics", "Product": "Headset", "Units_Sold": 4, "Unit_Price": 1599},
        {"Order_ID": "ORD011", "Date": "2026-11-11", "Region": "East", "Category": "Home", "Product": "Storage Box", "Units_Sold": None, "Unit_Price": 450},
        {"Order_ID": "ORD012", "Date": "2026-11-12", "Region": "West", "Category": "Stationery", "Product": "Marker Pack", "Units_Sold": 8, "Unit_Price": None},
        {"Order_ID": "ORD013", "Date": "2026-11-13", "Region": "North", "Category": "Electronics", "Product": "Webcam", "Units_Sold": 3, "Unit_Price": 1899},
        {"Order_ID": "ORD014", "Date": "2026-11-14", "Region": "South", "Category": "Books", "Product": "AI Book", "Units_Sold": 5, "Unit_Price": 1099},
        {"Order_ID": "ORD015", "Date": "2026-11-15", "Region": "East", "Category": "Stationery", "Product": "Folder", "Units_Sold": 11, "Unit_Price": 150},
        {"Order_ID": "ORD016", "Date": "2026-11-16", "Region": "West", "Category": "Home", "Product": "Chair", "Units_Sold": 2, "Unit_Price": 3499},
    ]
    rows.extend([rows[2].copy(), rows[9].copy()])  # Two intentional duplicate rows.
    return pd.DataFrame(rows)


def clean_sales_data(source: pd.DataFrame) -> pd.DataFrame:
    """Drop duplicates, impute NaNs using median/mode, and calculate sales."""
    cleaned = source.drop_duplicates().copy()
    cleaned["Units_Sold"] = cleaned["Units_Sold"].fillna(cleaned["Units_Sold"].median())
    cleaned["Unit_Price"] = cleaned["Unit_Price"].fillna(cleaned["Unit_Price"].median())
    for column in ("Category", "Region"):
        cleaned[column] = cleaned[column].fillna(cleaned[column].mode().iloc[0])
    cleaned["Units_Sold"] = cleaned["Units_Sold"].astype(int)
    cleaned["Total_Sales"] = cleaned["Units_Sold"] * cleaned["Unit_Price"]
    return cleaned


def main() -> None:
    """Create source CSV, clean it, show analysis, and save the final report."""
    source = create_sales_dataframe()
    source.to_csv(SOURCE_PATH, index=False)
    cleaned = clean_sales_data(source)

    high_value_sales = cleaned.loc[cleaned["Total_Sales"] >= 4_000, ["Order_ID", "Region", "Product", "Total_Sales"]]
    positional_sample = cleaned.iloc[:5, [0, 1, 2, 4, 7]]
    grouped_summary = (
        cleaned.groupby(["Region", "Category"])[["Units_Sold", "Unit_Price", "Total_Sales"]]
        .agg(["sum", "mean", "count"])
    )

    print("=== Sales Data Cleaning Report ===")
    print(f"Source rows: {len(source)}; rows after duplicate removal: {len(cleaned)}")
    print("\nloc filter (high-value sales):")
    print(high_value_sales.to_string(index=False))
    print("\niloc sample (first five rows):")
    print(positional_sample.to_string(index=False))
    print("\ngroupby().agg(['sum', 'mean', 'count']) by Region and Category:")
    print(grouped_summary.to_string())
    print("\ndescribe():")
    print(cleaned.describe(include="all").to_string())

    cleaned.to_csv(CLEANED_PATH, index=False)
    print(f"\nSaved {SOURCE_PATH.name} and {CLEANED_PATH.name}.")


if __name__ == "__main__":
    main()
