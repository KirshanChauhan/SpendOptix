
import pandas as pd

df = pd.read_csv("data/cleaned_inventory.csv")

def get_platform(row):
    if row["environment"] == "OTT":
        return "Android / iOS"
    elif row["environment"] == "CTV":
        return "CTV / Smart TV"
    return "Web"

def get_media_type(row):
    if row["environment"] in ["OTT", "CTV"]:
        return "Video"
    return "Display"

def get_content_category(row):
    name = row["brand_name"].lower()

    if any(word in name for word in ["cricbuzz", "jiohotstar", "sun nxt"]):
        return "Sports / Entertainment"
    elif any(word in name for word in ["aaj tak", "hindustan", "jagran", "newsbytes", "eenadu", "moneycontrol"]):
        return "News / Finance"
    elif any(word in name for word in ["zee5", "drama", "viki", "movie", "plex", "soda"]):
        return "Entertainment"
    elif "learncbse" in name:
        return "Education"
    else:
        return "Entertainment / General"

def get_languages(row):
    name = row["brand_name"].lower()

    if "eenadu" in name:
        return "Telugu"
    elif "sun nxt" in name:
        return "Tamil, Telugu, Malayalam, Kannada"
    elif "aaj tak" in name or "navbharat" in name or "hindustan" in name:
        return "Hindi"
    elif row["environment"] == "Web":
        return "English / Hindi"
    else:
        return "Hindi / English"

df["platform"] = df.apply(get_platform, axis=1)
df["media_type"] = df.apply(get_media_type, axis=1)
df["content_category"] = df.apply(get_content_category, axis=1)
df["languages"] = df.apply(get_languages, axis=1)

# Mark these derived fields as estimates, not verified facts
df["classification_status"] = "Estimated"
df["classification_method"] = "Name and inventory-type based rule"
df["classification_confidence"] = "Low"

df.to_csv("data/enriched_inventory.csv", index=False)

print("Inventory enrichment completed!")
print("Total records:", len(df))
print("\nNew fields:")
print(["platform", "media_type", "content_category", "languages"])
print("\nSample:")
print(
    df[["property_name", "platform", "media_type",
        "content_category", "languages"]].head(10).to_string(index=False)
)
print("\nSaved: data/enriched_inventory.csv")
