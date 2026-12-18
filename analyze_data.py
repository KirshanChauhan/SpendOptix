
import pandas as pd

df = pd.read_csv("data/inventory.csv")

df["property_name"] = df["property_name"].astype(str).str.strip()
df["type"] = df["type"].astype(str).str.strip()

df["cpm_inr"] = pd.to_numeric(df["cpm_inr"], errors="coerce")

df["monthly_users"] = pd.to_numeric(
    df["monthly_users"].astype(str).str.replace(",", "", regex=False),
    errors="coerce"
)

print("\n--- INVENTORY TYPE COUNT ---")
print(df["type"].value_counts())

print("\n--- DUPLICATE PROPERTY NAMES ---")
print(
    df[df.duplicated("property_name", keep=False)][
        ["property_name", "type", "cpm_inr", "monthly_users"]
    ].sort_values("property_name").to_string(index=False)
)

print("\n--- CPM SORTED FROM HIGH TO LOW ---")
print(
    df[["property_name", "type", "cpm_inr"]]
    .sort_values("cpm_inr", ascending=False)
    .to_string(index=False)
)

print("\n--- DATA QUALITY CHECK ---")
print("Missing values:")
print(df.isnull().sum())

print("\nTotal records:", len(df))
