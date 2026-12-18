
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="SpendOptix | Inventory Explorer",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("data/final_inventory.csv")

df = load_data()

# ------------------ PAGE HEADER ------------------

st.title("📊 SpendOptix Inventory Explorer")
st.caption("Indian OTT, CTV and Web Advertising Inventory")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Properties", len(df))
col2.metric("Average CPM", f"₹{df['cpm_inr'].mean():.2f}")
col3.metric("Total Monthly Users", f"{df['monthly_users'].sum():,.0f}")
col4.metric("Inventory Types", df["type"].nunique())

st.divider()
# ------------------ BUDGET & REACH CALCULATOR ------------------

st.header("💰 Budget & Reach Calculator")

budget = st.number_input(
    "Enter Campaign Budget (₹)",
    min_value=0,
    value=100000,
    step=10000
)

if df["cpm_inr"].mean() > 0:
    estimated_impressions = (budget / df["cpm_inr"].mean()) * 1000
    st.metric(
        "Estimated Impressions",
        f"{estimated_impressions:,.0f}"
    )

st.caption("Estimate based on overall average CPM. Impressions are not unique users.")

st.divider()

# ------------------ FILTER RESET ------------------

filter_keys = [
    "platform_filter", "media_filter", "environment_filter",
    "geography_filter", "category_filter", "language_filter",
    "gender_filter", "age_filter", "income_filter",
    "affinity_filter", "cpm_filter", "share_threshold",
"metro_coverage_filter", "campaign_brief"
]

def clear_filters():
    for key in filter_keys:
        if key in st.session_state:
            del st.session_state[key]

# ------------------ FILTERS ------------------

st.header("🔎 Inventory Filters")
st.subheader("📝 Campaign Brief")

campaign_brief = st.text_area(
    "Paste your campaign brief here",
    placeholder="Example: Reach women 25–34 in metros, Hindi and English, on premium video, under ₹250 CPM.",
    key="campaign_brief"
)
if st.button("Analyze Brief"):
    brief = campaign_brief.lower()

    if "video" in brief:
        st.session_state["media_filter"] = ["Video"]

    if "women" in brief or "female" in brief:
        st.session_state["gender_filter"] = ["Female"]

    if "25–34" in brief or "25-34" in brief:
        st.session_state["age_filter"] = ["25–34"]

    if "hindi" in brief and "english" in brief:
        st.session_state["language_filter"] = ["Hindi", "English"]

    if "premium" in brief:
        st.session_state["income_filter"] = ["Premium"]

    if "metro" in brief:
        st.session_state["metro_coverage_filter"] = "Estimated metro share 40% or more"

    if "under ₹250" in brief or "under 250" in brief:
        st.session_state["cpm_filter"] = (0, 250)

    st.success("Brief analyzed! Matching filters have been selected.")
    st.rerun()


with st.form("inventory_filter_form"):

    st.subheader("Inventory")

    c1, c2, c3 = st.columns(3)

    with c1:
        platform = st.multiselect(
            "Platform",
            sorted(df["platform"].dropna().unique()),
            key="platform_filter"
        )

        media = st.multiselect(
            "Media Type",
            sorted(df["media_type"].dropna().unique()),
            key="media_filter"
        )

    with c2:
        environment = st.multiselect(
            "Environment",
            sorted(df["environment"].dropna().unique()),
            key="environment_filter"
        )

        geography = st.multiselect(
            "Geography",
            sorted(df["geography"].dropna().unique()),
            key="geography_filter"
        )
        metro_coverage = st.selectbox(
            "Estimated Metro Coverage (40%+ share)",
            ["All", "Estimated metro share 40% or more"],
            key="metro_coverage_filter"
        )

    with c3:
        categories = st.multiselect(
            "Content Category",
            sorted(df["content_category"].dropna().unique()),
            key="category_filter"
        )

        all_languages = sorted({
            language.strip()
            for value in df["languages"].dropna()
            for language in str(value).replace("/", ",").split(",")
        })

        languages = st.multiselect(
            "Language",
            all_languages,
            key="language_filter"
        )

    st.subheader("Audience")

    a1, a2 = st.columns(2)

    with a1:
        gender = st.multiselect(
            "Gender",
            ["Male", "Female", "Unknown"],
            key="gender_filter"
        )

        age = st.multiselect(
            "Age Group",
            ["18–24", "25–34", "35–44", "45–54", "55+"],
            key="age_filter"
        )

        income = st.multiselect(
            "Household Income",
            [
                "Premium",
                "Upper-Middle",
                "Middle",
                "Lower-Middle",
                "Value"
            ],
            key="income_filter"
        )

    with a2:
        all_affinities = sorted({
            item.strip()
            for value in df["affinities"].dropna()
            for item in str(value).split(",")
        })

        affinities = st.multiselect(
            "Affinity",
            all_affinities,
            key="affinity_filter"
        )

        threshold = st.slider(
            "Minimum audience share (%)",
            0, 100, 0,
            key="share_threshold"
        )

    st.subheader("Pricing")

    cpm_range = st.slider(
        "Floor CPM Range (₹)",
        0,
        int(df["floor_cpm_inr"].max()),
        (
            0,
            int(df["floor_cpm_inr"].max())
        ),
        key="cpm_filter"
    )

    apply = st.form_submit_button(
        "Apply Filters",
        type="primary",
        use_container_width=True
    )

clear = st.button("Clear All Filters", on_click=clear_filters)

# ------------------ FILTER LOGIC ------------------

filtered = df.copy()

if platform:
    filtered = filtered[filtered["platform"].isin(platform)]

if media:
    filtered = filtered[filtered["media_type"].isin(media)]

if environment:
    filtered = filtered[filtered["environment"].isin(environment)]

if geography:
    filtered = filtered[filtered["geography"].isin(geography)]
if metro_coverage == "Estimated metro share 40% or more":
    filtered = filtered[filtered["metro_share_pct"] >= 40]

if categories:
    filtered = filtered[filtered["content_category"].isin(categories)]

if languages:
    filtered = filtered[
        filtered["languages"].apply(
            lambda x: any(
                lang.lower() in str(x).lower()
                for lang in languages
            )
        )
    ]

if gender:
    gender_columns = {
        "Male": "male",
        "Female": "female",
        "Unknown": "unknown"
    }

    filtered = filtered[
        filtered.apply(
            lambda row: any(
                row[gender_columns[g]] > threshold
                for g in gender
            ),
            axis=1
        )
    ]

if age:
    age_columns = {
        "18–24": "age_18_24",
        "25–34": "age_25_34",
        "35–44": "age_35_44",
        "45–54": "age_45_54",
        "55+": "age_55_plus"
    }

    filtered = filtered[
        filtered.apply(
            lambda row: any(
                row[age_columns[a]] > threshold
                for a in age
            ),
            axis=1
        )
    ]

if income:
    income_columns = {
        "Premium": "premium",
        "Upper-Middle": "upper_middle",
        "Middle": "middle",
        "Lower-Middle": "lower_middle",
        "Value": "value"
    }

    filtered = filtered[
        filtered.apply(
            lambda row: any(
                row[income_columns[i]] > threshold
                for i in income
            ),
            axis=1
        )
    ]

if affinities:
    filtered = filtered[
        filtered["affinities"].apply(
            lambda x: any(
                affinity.lower() in str(x).lower()
                for affinity in affinities
            )
        )
    ]

filtered = filtered[
    (filtered["floor_cpm_inr"] >= cpm_range[0]) &
    (filtered["floor_cpm_inr"] <= cpm_range[1])
]

# ------------------ RESULTS ------------------

st.divider()
st.header("📋 Matching Inventory")

r1, r2, r3 = st.columns(3)

r1.metric("Matching Properties", len(filtered))

if len(filtered) > 0:
    r2.metric("Average CPM", f"₹{filtered['cpm_inr'].mean():.2f}")
else:
    r2.metric("Average CPM", "—")

r3.metric(
    "Estimated Monthly Users",
    f"{filtered['monthly_users'].sum():,.0f}"
)

if filtered.empty:
    st.warning(
        "No matching inventory found. Try changing or clearing your filters."
    )

else:
    sort_column = st.selectbox(
        "Sort Results",
        [
            "cpm_inr",
            "floor_cpm_inr",
            "monthly_users",
            "estimated_metro_reach",
            "metro_share_pct",
            "male",
            "female",
            "age_25_34"
        ],
        format_func=lambda x: {
            "cpm_inr": "CPM",
            "floor_cpm_inr": "Floor CPM",
            "monthly_users": "Monthly Users",
            "estimated_metro_reach": "Estimated Metro Reach",
            "metro_share_pct": "Metro Share",
            "male": "Male Audience %",
            "female": "Female Audience %",
            "age_25_34": "Age 25–34 %"
        }[x]
    )

    sort_order = st.radio(
        "Sort Order",
        ["Ascending", "Descending"],
        horizontal=True
    )

    filtered = filtered.sort_values(
        sort_column,
        ascending=(sort_order == "Ascending")
    )

    display_columns = [
        "property_name", "type", "platform", "media_type",
        "content_category", "languages", "cpm_inr",
        "floor_cpm_inr", "monthly_users"
    ]

    st.dataframe(
        filtered[display_columns],
        width="stretch",
        hide_index=True
    )

    csv_data = filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Export Matching Inventory CSV",
        csv_data,
        "spendoptix_inventory.csv",
        "text/csv"
    )
    st.subheader("⭐ Shortlist Inventory")

    if "shortlist" not in st.session_state:
        st.session_state.shortlist = []

    for property_name in filtered["property_name"].unique():
        if st.checkbox(
            f"Save {property_name}",
            key=f"shortlist_{property_name}"
        ):
            if property_name not in st.session_state.shortlist:
                st.session_state.shortlist.append(property_name)

    st.write("Shortlisted Properties:", st.session_state.shortlist)

    st.subheader("Property Details")

    for _, row in filtered.iterrows():
        with st.expander(str(row["property_name"])):

            d1, d2, d3 = st.columns(3)

            d1.write("**Brand:** " + str(row["brand_name"]))
            d1.write("**Platform:** " + str(row["platform"]))
            d1.write("**Environment:** " + str(row["environment"]))

            d2.write("**CPM:** ₹" + str(row["cpm_inr"]))
            d2.write("**Floor CPM:** ₹" + str(row["floor_cpm_inr"]))
            d2.write("**Geography:** " + str(row["geography"]))

            d3.write("**Media:** " + str(row["media_type"]))
            d3.write("**Category:** " + str(row["content_category"]))
            d3.write("**Languages:** " + str(row["languages"]))

            st.write("**Audience Distribution**")
            st.write(
                f"Gender: Male {row['male']}% | "
                f"Female {row['female']}% | Unknown {row['unknown']}%"
            )

            st.write(
                f"Age: 18–24 {row['age_18_24']}% | "
                f"25–34 {row['age_25_34']}% | "
                f"35–44 {row['age_35_44']}% | "
                f"45–54 {row['age_45_54']}% | "
                f"55+ {row['age_55_plus']}%"
            )

            st.write(
                f"Income: Premium {row['premium']}% | "
                f"Upper-Middle {row['upper_middle']}% | "
                f"Middle {row['middle']}% | "
                f"Lower-Middle {row['lower_middle']}% | "
                f"Value {row['value']}%"
            )

            st.write("**Affinities:** " + str(row["affinities"]))
            st.write("**Metro Share:** " + str(row["metro_share_pct"]) + "%")
            st.write(
                "**Estimated Metro Reach:** "
                + f"{row['estimated_metro_reach']:,.0f}"
            )

            st.write("**Classification:** Estimated")
            st.write("**Method:** " + str(row["classification_method"]))
            st.write("**Confidence:** " + str(row["classification_confidence"]))

            st.write("**Audience Method:** " + str(row["audience_method"]))
            st.write("**Audience Confidence:** " + str(row["audience_confidence"]))

            st.write("**Geography Method:** " + str(row["geography_method"]))
            st.write("**Geography Confidence:** " + str(row["geography_confidence"]))

            st.write("**CPM Quality:** " + str(row["quality_note"]))
            st.write("### Data Quality & Limitations")
            st.write("**Known Data:** Property name, inventory type, CPM and monthly users are taken from the supplied dataset.")
            st.write("**Estimated Data:** Platform, media type, category, language, audience distribution and geography are rule-based estimates.")
            st.write("**Limitation:** Demographic percentages and metro reach are not verified publisher measurements.")
            st.write("**Recommendation:** Validate estimated audience and geography data with publishers before campaign execution.")

st.caption(
    "Transparency: Audience, geography and metro reach values are illustrative estimates, "
    "not verified publisher-level audience measurements."
)

