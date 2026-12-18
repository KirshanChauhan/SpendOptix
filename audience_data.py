
import pandas as pd

df = pd.read_csv("data/enriched_inventory.csv")

def get_audience(row):
    category = row["content_category"].lower()

    if "sports" in category:
        return {
            "male": 65, "female": 30, "unknown": 5,
            "age_18_24": 25, "age_25_34": 35,
            "age_35_44": 22, "age_45_54": 12, "age_55_plus": 6,
            "premium": 15, "upper_middle": 25,
            "middle": 30, "lower_middle": 20, "value": 10,
            "affinities": "Sports, Entertainment"
        }

    elif "news" in category or "finance" in category:
        return {
            "male": 60, "female": 35, "unknown": 5,
            "age_18_24": 15, "age_25_34": 30,
            "age_35_44": 25, "age_45_54": 18, "age_55_plus": 12,
            "premium": 20, "upper_middle": 25,
            "middle": 30, "lower_middle": 15, "value": 10,
            "affinities": "News, Finance, Current Affairs"
        }

    elif "education" in category:
        return {
            "male": 52, "female": 43, "unknown": 5,
            "age_18_24": 45, "age_25_34": 30,
            "age_35_44": 15, "age_45_54": 7, "age_55_plus": 3,
            "premium": 10, "upper_middle": 20,
            "middle": 35, "lower_middle": 25, "value": 10,
            "affinities": "Education, Learning, Students"
        }

    else:
        return {
            "male": 50, "female": 45, "unknown": 5,
            "age_18_24": 25, "age_25_34": 35,
            "age_35_44": 20, "age_45_54": 13, "age_55_plus": 7,
            "premium": 15, "upper_middle": 25,
            "middle": 30, "lower_middle": 20, "value": 10,
            "affinities": "Entertainment, Lifestyle, Digital Content"
        }

audience = df.apply(get_audience, axis=1, result_type="expand")
df = pd.concat([df, audience], axis=1)

# All audience values are estimates
df["audience_status"] = "Estimated"
df["audience_method"] = "Category-based illustrative distribution"
df["audience_confidence"] = "Low"

# Validate percentage totals
gender_total = df[["male", "female", "unknown"]].sum(axis=1)
age_total = df[
    ["age_18_24", "age_25_34", "age_35_44", "age_45_54", "age_55_plus"]
].sum(axis=1)
income_total = df[
    ["premium", "upper_middle", "middle", "lower_middle", "value"]
].sum(axis=1)

print("Gender totals correct:", (gender_total == 100).all())
print("Age totals correct:", (age_total == 100).all())
print("Income totals correct:", (income_total == 100).all())

df.to_csv("data/audience_inventory.csv", index=False)

print("\nAudience data completed!")
print("Total records:", len(df))
print("Saved: data/audience_inventory.csv")
