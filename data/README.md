# Course data

Every file is small, so lessons load quickly on a phone. Synthetic files are made by [`tools/make_data.py`](../tools/make_data.py) with fixed random seeds. They do not describe real people, customers, clinics, schools or markets.

| File | Description | Used on | Source and licence |
|---|---|---|---|
| `household-survey.csv` | 40 households: district, interview date, household size, monthly income (3 missing), water access, main crop | Days 5–6, 9–13 | **Synthetic**, copied from 21 Days of R. CC0 1.0 |
| `district-info.csv` | 4 districts with region and distance to market. Kasese has no households in the survey and Hoima is missing from this file, so joins show unmatched rows | Days 11–13 | Regions are real, **distances are synthetic**. CC0 1.0 |
| `survey-messy.csv` | The household survey with deliberate problems: district spelling and spacing, three date formats, income as text, a word for a number ("three"), a negative size, mixed yes/no spellings and 3 duplicate rows. Dates are day first | Project 2 (Day 13) | **Synthetic.** CC0 1.0 |
| `penguins.csv` | 344 penguins from three species on three islands (the Palmer Station penguins) | Days 8, 14–19, 24 | [palmerpenguins](https://allisonhorst.github.io/palmerpenguins/), data by Gorman, Williams and Fraser. CC0 1.0 |
| `gapminder.csv` | Life expectancy, population and GDP per person for 142 countries, 1952–2007 | Days 10, 14–15 | [gapminder](https://github.com/jennybc/gapminder). CC BY 3.0 (Gapminder Foundation) |
| `sales-daily.csv` | Daily units sold in 12 shops over two years, with price and promotion flag. About 40 shop-days are missing and 60 prices are blank | Days 16, 23, Project 4 | **Synthetic.** CC0 1.0 |
| `customer-churn.csv` | 1,800 customers of a telecom-style service. The `cancellation_reason` column is only filled in after a customer leaves, so it leaks the answer. Some usage and payment values are missing and 12 rows are duplicated | Days 17–21, Project 3 | **Synthetic.** CC0 1.0 |
| `support-tickets.csv` | 480 short support messages with a category | Day 25 | **Synthetic.** CC0 1.0 |
| `clinic-visits.csv` | 1,400 visits to clinics in five districts, with a referral outcome. Missing distances, `-1` as "not recorded" for waits, blank sex values | Capstone | **Synthetic.** CC0 1.0 |
| `school-attendance.csv` | 1,500 pupil records in five districts, with attendance rate and exam pass. Missing income band and attendance | Capstone | **Synthetic.** CC0 1.0 |
| `market-prices.csv` | Monthly staple food prices in 8 markets over 5 years, with rainfall and fuel price | Capstone | **Synthetic.** CC0 1.0 |

Some lessons also use datasets that ship with the libraries, such as scikit-learn's `load_diabetes` and `load_breast_cancer` (BSD-licensed code, with the original dataset terms in the scikit-learn documentation).
