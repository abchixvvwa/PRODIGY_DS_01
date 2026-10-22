# World Population: Demographic Analysis

Task 01 of my Data Science internship at **Prodigy InfoTech** (May – Jun 2026).

A demographic analysis of 30 of the world's largest countries, based on World Bank 2022 data: population, median age and gender balance, broken down by region.

![Population analysis](task01_visualization.png)

## Data

30 countries with:
- `Population_2022`
- `Region` (Asia, Africa, Americas, Europe)
- `Median_Age`
- `Gender_M_pct`, with the female share derived as `100 − male %`

## What the script does

Builds a 2×2 visual report:
1. **Top 15 countries by population** (in millions)
2. **Distribution of median age** across countries, with mean and median marked
3. **Total population by region**
4. **Male / female split** for the 10 most populous countries, against a 50% reference line

It also prints a summary table of population, median age and gender split per country.

## Run it

```bash
pip install pandas numpy matplotlib
python PRODIGY_DS_01.py
```

The figure is saved as `task01_visualization.png`.

**Stack:** Python, pandas, NumPy, Matplotlib
