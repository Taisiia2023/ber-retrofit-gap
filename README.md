# BER Retrofit Gap: which Irish homes most need energy upgrades?



## 1. The question

Every home sold or rented in Ireland needs a Building Energy Rating (BER), from A1 (most efficient) to G (least efficient). Ireland plans to retrofit 500,000 homes to a B2 rating by 2030, so it matters which homes are furthest from that goal.

This project asks: **which homes are most likely to have a poor rating (F or G), and where are they?** I compare dwelling type, year of construction, main heating fuel and county to find the groups with the biggest "retrofit gap".

The answer can help SEAI and county councils target grants, and help retrofit companies find the homes that need them most.



## 2. Data

- **Source:** the public BER dataset published by SEAI (Sustainable Energy Authority of Ireland), downloaded from the BER Research Tool on the SEAI website.

- **Size:** 1,450,418 rows (one row per BER assessment) and 252 columns.

- **Not in this repository:** the raw file is too large for GitHub. To reproduce the project, download `BERPublicsearch.txt` from SEAI and run `scripts/01_load_raw.py` (see "How to run").



## 3. How to run

```
pip install -r requirements.txt
python scripts/01_load_raw.py path/to/BERPublicsearch.txt
python scripts/02_first_look.py
python scripts/03_clean.py
python scripts/04_export_dashboard.py
```

01_load_raw.py loads the raw file into a local DuckDB database (data/ber.duckdb), 02_first_look.py prints a quick data profile, and 03_clean.py builds the clean table ber_clean used for the analysis. 04_export_dashboard.py exports a summary table (dashboard/ber_summary.csv) for the Power BI dashboard.

## 4. Key findings
![Share of F/G homes by build period](images/fg_by_period.png)

 - **Older homes:** The older the home, the higher the share rated F or G. Among homes built before 1919, 43.1% are rated F or G — five times the national average (8.6%), while homes built after 2011 have almost none (0.0%).
- **Dwelling type:** The main retrofit gap is in detached houses: 11.5% of 444,936 homes are rated F or G, which is 51,055 homes. Mid-floor apartments have the lowest share (3.1%) because they have few exposed walls, so their heat loss is small.
- **Counties:** The top 5 counties with the highest share of homes rated F or G are rural counties in the Midlands and West. Their share is, on average, 1.7 times the national rate (14.5% vs 8.6%). Dublin is not on the list.
- **Dublin hotspots:** Dublin 6 has the highest share of F/G homes among Dublin districts (18.7%), mainly because 32% of its homes (3,794 of 11,778) were built before 1919, compared with 6.7% nationally. Its old homes are not worse than elsewhere — there are simply more of 
them.

## 5. Dashboard
![Which Irish homes are rated F or G](images/dashboard.png)
An interactive Power BI dashboard that shows the share and number of homes rated F or G by build period, dwelling type and county. Use the county and dwelling type filters to see how the numbers change. The file is dashboard/ber_dashboard.pbix.


## 6. Next steps

- **Heat pump readiness:** How many homes heated by oil or solid fuel are ready for a heat pump (based on HeatLossIndicator), and how many need insulation first? Break down by dwelling type and county.
- **Weakest part of the home:** Which part most often pulls F/G homes down: walls, roof or windows (based on U-values)?
- **Energy poverty:** Are F/G homes concentrated in more deprived areas? (Link SA_Code to a deprivation index by small area.)


