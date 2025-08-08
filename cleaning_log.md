## Data cleaning log

The homelessness workbook (`copy of 07_24_homelss.xlsx`) contains annual
point‑in‑time counts for every U.S. state or territory from 2007 through
2024.  Each sheet is labelled by year and includes hundreds of columns
describing demographic subcategories.  The state population file
(`state_population_raw.csv`) provides Census ACS population estimates for
2019–2023.  To prepare these datasets for analysis and visualisation, the
following cleaning steps were performed:

1. **Select relevant sheets** – Only the sheets whose names are numeric years
   (e.g., `"2024"`, `"2019"`) were processed.  Other sheets in the workbook
   contain metadata or templates and were excluded.

2. **Strip whitespace in column names** – Many columns in the workbook have
   trailing spaces (e.g., `"Overall Homeless - White "`).  Before
   referencing any columns, all column names were trimmed using
   `df.columns = df.columns.str.strip()` to remove leading and trailing
   whitespace.  This ensures consistent access to fields across years.

3. **Convert numeric columns** – The counts in the workbook are stored as
   strings.  The columns `"Overall Homeless"` (total homeless persons)
   and `"Unsheltered Homeless"` were converted to numeric using
   `pandas.to_numeric` with `errors='coerce'`.  Any missing or non‑numeric
   entries were coerced to `NaN` and subsequently ignored when summing.

4. **Standardise state identifiers** – The population file lists states by
   their full names whereas the homelessness workbook uses full names for
   states and territories.  A custom dictionary mapping state names to
   two‑letter postal abbreviations (`STATE_ABBREV`) was created.  The
   population dictionary (`pop_map`) stores 2023 population estimates keyed
   by abbreviation.  For each state row in the 2024 sheet, the
   abbreviation was looked up and the per‑capita homelessness rate was
   computed as `(homeless_total / population) * 10,000`.

5. **Compute national totals** – For each year, the script sums the
   `Total` and `Unsheltered` columns across all states to obtain the
   national homeless count and the unsheltered count.  These totals are
   divided by the sum of all state populations to produce a national
   homelessness rate per 10,000 residents.

6. **Calculate demographic totals (2024)** – Within the 2024 sheet, the
   following demographic categories were aggregated using the cleaned
   column names:

   * **Gender identity:** `Overall Homeless - Man`, `... - Woman`, `... - Non
     Binary`, `... - Transgender`.  Missing columns are handled with
     `df.get()` to avoid `KeyError`s.
   * **Age groups:** `Overall Homeless - Under 18`, `Overall Homeless - Age 18
     to 24`, `Overall Homeless - Over 24`.
   * **Race/ethnicity:** `Overall Homeless - White`, `Overall Homeless -
     Black, African American, or African`, `Overall Homeless -
     Hispanic/Latina/e/o`, `Overall Homeless - Asian or Asian American`,
     `Overall Homeless - American Indian, Alaska Native, or Indigenous`,
     `Overall Homeless - Native Hawaiian or Other Pacific Islander`.

7. **Export results** – The national trends across all years were written to
   `national_trend.csv`.  The top ten states by per‑capita homelessness in
   2024 were written to `top_states_2024.csv`.  These outputs are used to
   generate charts in the report and slide deck.

All cleaning operations were performed using open‑source Python libraries
(`pandas`, `matplotlib`).  The original raw data files are preserved in
their entirety and are not overwritten during the analysis.