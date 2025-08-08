# Capstone Case Study: U.S. Homelessness Analysis (2007‑2024)

## Ask – Business Task

Homelessness remains one of the most visible indicators of social inequity in the United States.  
As part of this capstone project, our goal is to analyse long‑term homelessness data to support evidence‑based policies.  
The key business questions are:

* **How have national homelessness totals changed over time?**  
  We examine annual counts of people experiencing homelessness (both sheltered and unsheltered) from 2007 through 2024.
* **Which states face the highest per‑capita homelessness burden?**  
  Using 2023 state population estimates we calculate per‑10 000 rates to highlight geographic disparities.
* **How is homelessness distributed across age, gender and racial groups in 2024?**  
  Understanding who is affected can inform targeted interventions.

Stakeholders include federal and state housing agencies, local governments, non‑profits, service providers and community advocates.  
They need timely information to allocate resources, measure program effectiveness and design equitable policies.

## Prepare – Data Sources and Tools

The analysis draws on several data sets:

* **Homelessness data (2007–2024)** – annual state‑level counts of people experiencing homelessness compiled from the U.S. Department of Housing and Urban Development’s Annual Homelessness Assessment Report (AHAR).  
  Each yearly sheet reports total and unsheltered counts along with demographic breakdowns (age, gender identity, race, household type, etc.).
* **State population (2023)** – U.S. Census Bureau estimates for 2023 giving the population for each state and territory, used to compute per‑capita homelessness rates.
* **National demographic baselines** – reference tables of age, race and gender totals for the U.S. population.  These were consulted for context but not directly integrated because the homelessness data already contain demographic counts.

Python (pandas and matplotlib) was used for cleaning, aggregation and chart generation.  PptxGenJS was later used to create the slides.  Because only a single year of population data is available, per‑capita rates are based on 2023 estimates for all years.  Race categories in the homelessness dataset overlap (e.g., a person could be counted under multiple identities), so race totals are not mutually exclusive.

## Process – Data Cleaning and Transformation

1. **Import and standardise data** – All yearly sheets from the homelessness workbook were loaded into pandas.  State names were converted to two‑letter postal abbreviations to allow joining with the population file.
2. **Convert numeric fields** – Many columns contained blank strings; these were converted to numeric types with `errors="coerce"` to ensure accurate sums.
3. **Merge with population data** – 2023 population estimates were mapped to each state, enabling per‑capita calculations.  Any states or territories without a population estimate were excluded from rate computations.
4. **Aggregate across demographics** – Age categories were grouped into “Under 18”, “Age 18–24” and “Over 24”.  Gender columns were summed into Men, Women, Non‑Binary and Transgender categories.  Race categories were combined into broader groups: White, Black or African American, Hispanic or Latino, Asian, American Indian or Alaska Native, and Native Hawaiian or Pacific Islander.
5. **Compute derived metrics** – National totals, unsheltered totals and per‑capita rates were calculated for each year.  For 2024 the ten states with the highest homelessness rate were identified.

## Analyze – Findings

### National trends (2007–2024)

The homeless population fell from **1.29 million** people in 2007 to just above **1.1 million** by 2016.  The decline stalled after 2017, and the 2024 Point‑in‑Time count found **about 1.54 million people** experiencing homelessness—a **45 % increase** from 2016 and an **18 % jump compared with 2023**【292699597396828†L25-L31】.  Unsheltered homelessness followed a similar trajectory, decreasing through 2013 and then rising steadily (with a one‑year drop in 2021 when pandemic relief temporarily housed people).  Figure 1 shows the national trend.

![National homeless trend]({{file:file-Q5UCkhVwt6Gb6yPmSGimgK}})

The national homelessness rate increased from **38.3 people per 10 000** in 2007 to **45.6 per 10 000** in 2024, reflecting both population growth and the increase in homeless counts.

### State comparisons (2024)

Per‑capita rates reveal significant geographic disparities.  Table 1 lists the ten states with the highest homelessness rate in 2024.  The District of Columbia, Hawaii and New York lead by a wide margin, each with roughly **80 homeless individuals per 10 000 residents**—almost four times the national average.  Oregon, Vermont and California follow, highlighting high housing costs and limited affordable units in those states.

| Rank | State/Territory | Homeless per 10 000 people |
|----:|---------------:|:----------------------------|
|1|District of Columbia|82.7|
|2|Hawaii|81.1|
|3|New York|80.7|
|4|Oregon|54.0|
|5|Vermont|53.4|
|6|California|48.0|
|7|Massachusetts|41.9|
|8|Washington|40.4|
|9|Alaska|36.6|
|10|Colorado|31.8|

![Top states bar chart]({{file:file-2qfquankPK93uku9yknejJ}})

### Demographic breakdown (2024)

**Age:** Adults over 24 made up **73.3 %** of people experiencing homelessness in 2024, while **19.2 %** were children under 18 and **7.5 %** were young adults aged 18–24 (Figure 2).  This underscores the need for both family shelters and adult housing solutions.

![Age distribution]({{file:file-URBtrHpiFM1ggxtxkMdL5u}})

**Gender:** Men accounted for **59.9 %** of people experiencing homelessness, with women representing **39.5 %**.  Non‑binary and transgender individuals together constituted less than 1 % but face elevated risk for violence and discrimination (Figure 3).

![Gender distribution]({{file:file-7XhjnacURzELRAMwkKtRoD}})

**Race and ethnicity:** Aggregating the race categories shows that **White (≈463 000)** and **Black or African American (≈446 000)** individuals each comprised roughly one‑third of those experiencing homelessness.  Hispanic/Latino people represented about **310 000**.  Although smaller in absolute numbers, Indigenous and Native Hawaiian/Pacific Islander populations were over‑represented relative to their share of the U.S. population.  External sources confirm that people of color were disproportionately affected: the 2024 AHAR notes that Black people represented **12 % of the U.S. population but 32 % of people experiencing homelessness**, and that the increase between 2023 and 2024 was driven by families and children【213846473986515†L182-L243】.

![Race distribution]({{file:file-TA9GoF7yMRiwfnmN9irYEn}})

### External context

The U.S. Department of Housing and Urban Development (HUD) reported that the **2024 Point‑in‑Time count identified more than 770 000 people experiencing homelessness**, an **18 % increase** over 2023【292699597396828†L25-L31】.  Unsheltered veteran homelessness declined by **11 %**, indicating success of targeted programs【292699597396828†L34-L43】.  The National Low Income Housing Coalition emphasised that **64 % of people counted were in shelters**, while **36 % were unsheltered**【213846473986515†L182-L206】, and highlighted a **39 % increase** in homelessness among families with children【213846473986515†L182-L243】.

## Share – Visualising Insights

The figures above illustrate how national totals declined until the mid‑2010s and then climbed to a new high in 2024.  The bar chart underscores the outsized burden faced by specific states and territories.  Pie charts reveal that the crisis disproportionately affects adults and men but that nearly one in five homeless individuals is a child.  The race chart, together with external statistics, underscores persistent racial disparities in housing access.

## Act – Recommendations

1. **Increase affordable housing and rental assistance:** High‑rate states such as the District of Columbia, Hawaii and New York need rapid expansion of affordable units.  Long‑term rental subsidies and eviction prevention programs can reduce both sheltered and unsheltered homelessness.
2. **Expand family and youth services:** The sharp rise in families and children experiencing homelessness【213846473986515†L182-L243】 calls for more family shelters, child‑care support and school stability programs.
3. **Target racial disparities:** People of color are over‑represented among the homeless population【213846473986515†L182-L243】.  Funding should prioritise culturally specific outreach and Indigenous housing initiatives to address systemic inequities.
4. **Continue veteran programs:** Veteran homelessness declined by nearly 8 % and unsheltered veteran homelessness fell 11 %【292699597396828†L34-L43】.  Effective rapid‑re‑housing and supportive services for veterans should be maintained and adapted for other groups.
5. **Improve data collection and monitoring:** Differences in data quality (e.g., the 2021 drop) highlight the need for consistent methodology and real‑time monitoring.  Integrating demographic baselines and economic indicators (rents, wages) would enable more sophisticated forecasting.
6. **Foster cross‑sector collaboration:** Addressing homelessness requires coordination between federal and state agencies, local governments, non‑profits, healthcare providers and community organisations.  Shared data systems and joint funding streams can increase efficiency.

## Conclusion

This analysis demonstrates that despite earlier progress, homelessness in the United States has surged in recent years.  The 2024 Point‑in‑Time count found the highest number of people experiencing homelessness since nationwide tracking began【292699597396828†L25-L31】, with particularly steep increases among families and children【213846473986515†L182-L243】.  Men and adults remain the majority, but nearly one‑fifth of homeless individuals are children.  Geographically, the crisis is concentrated in a handful of states and territories.  Our findings underscore the urgency of scaling up affordable housing, targeted support for vulnerable groups and continued policy innovation to ensure that everyone has a safe place to call home.