import pandas as pd

# Load original inventory data
df = pd.read_csv("data/inventory.csv")

# Clean text and numeric columns
df["property_name"] = df["property_name"].astype(str).str.strip()
df["type"] = df["type"].astype(str).str.strip()

df["cpm_inr"] = pd.to_numeric(df["cpm_inr"], errors="coerce")

df["monthly_users"] = pd.to_numeric(
    df["monthly_users"].astype(str).str.replace(",", "", regex=False),
    errors="coerce"
)

# Keep the original property name for reference
df["source_property_name"] = df["property_name"]

# Normalize brand names without merging different inventory placements
def get_brand_name(name):
    name_lower = name.lower()

    if "jiotv" in name_lower or "jio tv" in name_lower:
        return "JioTV+"

    if "jiohotstar" in name_lower:
        return "JioHotstar"

    if "zee5" in name_lower:
        return "ZEE5"

    if "aaj tak" in name_lower or "aajtak" in name_lower:
        return "Aaj Tak"

    return name

df["brand_name"] = df["property_name"].apply(get_brand_name)

# Identify inventory environment
environment_map = {
    "OTT": "OTT",
    "CTV": "CTV",
    "Web": "Web"
}

df["environment"] = df["type"].map(environment_map)

# Floor CPM must not exceed the supplied CPM
df["floor_cpm_inr"] = df["cpm_inr"]

# Flag higher CPM values for review; do not change them
df["cpm_review_flag"] = df["cpm_inr"].apply(
    lambda value: "Review required" if value > 250 else "Normal"
)

# Add a transparent data quality note
df["quality_note"] = df["cpm_review_flag"].apply(
    lambda flag: (
        "Higher CPM value; verify with inventory source."
        if flag == "Review required"
        else "No automatic CPM adjustment."
    )
)

# Save cleaned data
df.to_csv("data/cleaned_inventory.csv", index=False)

print("Data cleaning completed successfully!")
print("Original records:", len(df))
print("Cleaned records:", len(df))
print("\nBrand name summary:")
print(df[["source_property_name", "brand_name", "environment"]].to_string(index=False))
print("\nCPM values flagged for review:")
print(
    df[df["cpm_review_flag"] == "Review required"][
        ["property_name", "cpm_inr", "quality_note"]
    ].to_string(index=False)
)