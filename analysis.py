"""
analysis.py

This script reproduces the data cleaning and analysis performed for the Google Data
Analytics capstone project on U.S. homelessness trends.  It loads the
homelessness dataset (2007‑2024) and the 2023 state population estimates,
standardises state codes, converts numeric fields, merges the datasets and
computes national trends, state rankings and demographic breakdowns.  The
outputs mirror the statistics presented in the accompanying report and
presentation.

Run this script from the project root.  It requires pandas and matplotlib.
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Paths to input files (relative to project root)
HOMELESS_XLSX = Path('copy of 07_24_homelss.xlsx')
POP_CSV = Path('state_population_raw.csv')

# Define mapping from state names to postal abbreviations
STATE_ABBREV = {
    'Alabama': 'AL','Alaska':'AK','Arizona':'AZ','Arkansas':'AR','California':'CA',
    'Colorado':'CO','Connecticut':'CT','Delaware':'DE','District of Columbia':'DC',
    'Florida':'FL','Georgia':'GA','Hawaii':'HI','Idaho':'ID','Illinois':'IL',
    'Indiana':'IN','Iowa':'IA','Kansas':'KS','Kentucky':'KY','Louisiana':'LA',
    'Maine':'ME','Maryland':'MD','Massachusetts':'MA','Michigan':'MI',
    'Minnesota':'MN','Mississippi':'MS','Missouri':'MO','Montana':'MT','Nebraska':'NE',
    'Nevada':'NV','New Hampshire':'NH','New Jersey':'NJ','New Mexico':'NM','New York':'NY',
    'North Carolina':'NC','North Dakota':'ND','Ohio':'OH','Oklahoma':'OK','Oregon':'OR',
    'Pennsylvania':'PA','Rhode Island':'RI','South Carolina':'SC','South Dakota':'SD',
    'Tennessee':'TN','Texas':'TX','Utah':'UT','Vermont':'VT','Virginia':'VA',
    'Washington':'WA','West Virginia':'WV','Wisconsin':'WI','Wyoming':'WY',
    'Puerto Rico':'PR','Guam':'GU','American Samoa':'AS','Northern Mariana Islands':'MP',
    'Virgin Islands':'VI'
}


def load_population(pop_csv: Path) -> dict:
    """Load 2023 state population estimates and return a mapping of abbreviations to population."""
    pop_df = pd.read_csv(pop_csv)
    pop_latest = pop_df[pop_df['year'] == 2023]
    pop_map = {}
    for _, row in pop_latest.iterrows():
        name = row['NAME']
        abbr = STATE_ABBREV.get(name)
        if abbr:
            pop_map[abbr] = row['estimate']
    return pop_map


def process_homeless_data(homeless_xlsx: Path, pop_map: dict):
    """Process homelessness data across all years and return summary tables."""
    xl = pd.ExcelFile(homeless_xlsx)
    trend = []
    top_states = None
    gender_totals = None
    age_totals = None
    race_totals = None
    us_pop = sum(pop_map.values())
    for sheet in xl.sheet_names:
        # Only process year sheets
        if sheet.isdigit():
            year = int(sheet)
            df = xl.parse(sheet)
            # Strip whitespace from column names to handle trailing spaces in the raw data
            df.columns = df.columns.str.strip()
            # Convert numeric columns
            df['Total'] = pd.to_numeric(df['Overall Homeless'], errors='coerce')
            df['Unsheltered'] = pd.to_numeric(df['Unsheltered Homeless'], errors='coerce')
            # Compute national totals
            total = df['Total'].sum()
            uns = df['Unsheltered'].sum()
            rate = total / us_pop * 10000
            trend.append({'Year': year, 'Total': total, 'Unsheltered': uns, 'Rate per 10k': rate})
            if year == 2024:
                # Compute per‑capita rates for ranking
                df['Pop'] = df['State'].map(pop_map)
                df['Rate'] = df.apply(lambda r: (r['Total'] / r['Pop'] * 10000) if pd.notna(r['Pop']) else None, axis=1)
                top_states = df[['State', 'Rate']].dropna().sort_values('Rate', ascending=False).head(10)
                # Demographics
                # Aggregate gender totals. Use get to avoid KeyError if a column is missing.
                gender_totals = {
                    'Men': pd.to_numeric(df.get('Overall Homeless - Man'), errors='coerce').sum(),
                    'Women': pd.to_numeric(df.get('Overall Homeless - Woman'), errors='coerce').sum(),
                    'Non-Binary': pd.to_numeric(df.get('Overall Homeless - Non Binary'), errors='coerce').sum(),
                    'Transgender': pd.to_numeric(df.get('Overall Homeless - Transgender'), errors='coerce').sum(),
                }
                age_totals = {
                    'Under 18': pd.to_numeric(df.get('Overall Homeless - Under 18'), errors='coerce').sum(),
                    'Age 18-24': pd.to_numeric(df.get('Overall Homeless - Age 18 to 24'), errors='coerce').sum(),
                    'Over 24': pd.to_numeric(df.get('Overall Homeless - Over 24'), errors='coerce').sum(),
                }
                # Aggregate race totals. Some columns have trailing spaces or other formatting; strip names above ensures consistency.
                race_totals = {
                    'White': pd.to_numeric(df.get('Overall Homeless - White'), errors='coerce').sum(),
                    'Black or African American': pd.to_numeric(df.get('Overall Homeless - Black, African American, or African'), errors='coerce').sum(),
                    'Hispanic or Latino': pd.to_numeric(df.get('Overall Homeless - Hispanic/Latina/e/o'), errors='coerce').sum(),
                    'Asian': pd.to_numeric(df.get('Overall Homeless - Asian or Asian American'), errors='coerce').sum(),
                    'American Indian or Alaska Native': pd.to_numeric(df.get('Overall Homeless - American Indian, Alaska Native, or Indigenous'), errors='coerce').sum(),
                    'Native Hawaiian or Pacific Islander': pd.to_numeric(df.get('Overall Homeless - Native Hawaiian or Other Pacific Islander'), errors='coerce').sum(),
                }
    trend_df = pd.DataFrame(trend).sort_values('Year')
    return trend_df, top_states, gender_totals, age_totals, race_totals


def main():
    pop_map = load_population(POP_CSV)
    trend_df, top_states, gender_totals, age_totals, race_totals = process_homeless_data(HOMELESS_XLSX, pop_map)
    # Print summary statistics
    print("National trend (first 5 rows):")
    print(trend_df.head())
    print("\nTop 10 states by homelessness rate (2024):")
    print(top_states)
    print("\nGender totals:", gender_totals)
    print("\nAge totals:", age_totals)
    print("\nRace totals:", race_totals)
    # Optionally save the national trend to CSV
    trend_df.to_csv('national_trend.csv', index=False)
    top_states.to_csv('top_states_2024.csv', index=False)


if __name__ == '__main__':
    main()