import sys
import pandas as pd


def main():
    lines = sys.stdin.read().strip().split("\n")
    n = int(lines[0])

    # Read category-value records
    records = []
    for line in lines[1:n + 1]:
        category, value = line.split()
        records.append((category, value))
    df = pd.DataFrame(records, columns=["category", "value"])

    # 1. Convert value column to numeric ("NA" becomes NaN)
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    # 2. Fill each missing value with its category's mean of available values
    missing_count = int(df["value"].isna().sum())
    category_mean = df.groupby("category")["value"].transform("mean")
    df["value"] = df["value"].fillna(category_mean)

    # 3. Number of missing values filled
    print(f"Missing values filled: {missing_count}")

    # 4. Final average per category, alphabetical, two decimals
    averages = df.groupby("category")["value"].mean().sort_index()
    for category, avg in averages.items():
        print(f"{category} {avg:.2f}")

    # 5. Save cleaned records
    df.to_csv("cleaned_data.csv", index=False)


if __name__ == "__main__":
    main()