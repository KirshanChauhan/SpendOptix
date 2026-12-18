
import pandas as pd

df = pd.read_csv("data/audience_inventory.csv")

def get_geography(row):
    name = row["brand_name"].lower()

    if "eenadu" in name:
        return "Andhra Pradesh, Telangana"
    elif "sun nxt" in name:
        return "South India"
    elif "navbharat" in name or "aaj tak" in name:
        return "National"
    else:
        return "National"

def get_metro_share(row):
    category = row["content_category"].lower()

    if "news" in category or "finance" in category:
        return 35
    elif "education" in category:
        return 30
    else:
        return 40

df["geography"] = df.apply(get_geography, axis=1)
df["metro_share_pct"] = df.apply(get_metro_share, axis=1)

# Monthly users are the supplied source metric, not verified unique reach.
df["estimated_metro_reach"] = (
    df["monthly_users"] * df["metro_share_pct"] / 100
)

df["geography_status"] = "Estimated"
df["geography_method"] = "Illustrative geography and category-based metro share"
df["geography_confidence"] = "Low"

df["reach_status"] = "Estimated"
df["reach_method"] = "Monthly users multiplied by estimated metro share"
df["reach_confidence"] = "Low"

df.to_csv("data/final_inventory.csv", index=False)

print("Geography data completed!")
print("Total records:", len(df))
print("\nSample:")
print(
    df[["property_name", "geography", "metro_share_pct",
        "estimated_metro_reach"]].head(10).to_string(index=False)
)
print("\nSaved: data/final_inventory.csv")
