# SpendOptix – Inventory Explorer

## Project Overview
SpendOptix Inventory Explorer is a Streamlit-based dashboard designed to explore Indian OTT, CTV and Web advertising inventory.

It helps users filter inventory, understand estimated audience segments, compare CPM values and explore campaign opportunities.

## Key Features
- Inventory filters: Platform, Media Type, Environment, Geography, Content Category and Language.
- Audience filters: Gender, Age Group, Household Income and Affinity.
- CPM range filtering.
- Apply Filters and Clear All options.
- Campaign Brief analysis to select matching filters.
- Average CPM and matching inventory count.
- Budget and Estimated Impressions Calculator.
- Property-level details with methodology and confidence labels.
- Inventory Shortlist.
- CSV export of matching inventory.
- Empty-state message when no inventory matches.

## Dataset
The project uses the supplied inventory CSV dataset containing:
- Property Name
- Inventory Type
- CPM (INR)
- Monthly Users

The dataset contains 30 inventory records.

## Data Methodology and Transparency
Original fields are taken from the supplied dataset.

Platform, media type, content category, language, audience distribution and geography are derived using rule-based assumptions.

Audience distribution, metro share and estimated metro reach are illustrative estimates, not verified publisher-level measurements.

Derived data is marked as Estimated with confidence levels and methodology. These estimates should be validated with publishers before campaign execution.

Estimated metro reach is a proxy and should not be treated as verified unique reach.

## Technology Stack
- Python
- Streamlit
- Pandas
- CSV

## How to Run Locally

1. Install Python.
2. Open the project folder in Command Prompt.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Run the application:

   `python -m streamlit run app.py`

5. Open the local URL shown in the terminal.

## Project Structure

```text
SpendOptix/
│
├── app.py
├── analyze_data.py
├── clean_data.py
├── enrich_data.py
├── audience_data.py
├── geography_data.py
│
└── data/
    ├── inventory.csv
    ├── cleaned_inventory.csv
    ├── enriched_inventory.csv
    ├── audience_inventory.csv
    └── final_inventory.csv
```

 Disclaimer - 
 This project is an assignment prototype. Audience and geographic estimates are illustrative and should not be used as verified campaign delivery data.
