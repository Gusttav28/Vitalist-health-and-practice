import numpy as np
from collections import deque
import pandas as pd

rng = np.random.default_rng(42)

production_date = pd.date_range(
        start="2025-01-01",
        end="2026-06-03",
        freq="D"
    )

testing_production_date = np.sort(
    rng.choice(production_date, size=100, replace=True)
)


units_produced = rng.integers(
    low=800,
    high=1501,
    size=100
)

shift_time = rng.choice(
    ['day', 'evening', 'night'],
    size = 100
)

lot_id = [f"L{i:04d}"  for i in np.arange(1, 100)]


scrap_probabilities = np.where(shift_time == "night", 0.035, 0.03)  

condition = testing_production_date > np.datetime64("2025-12-31")


scrap_probabilities_selecting = np.select([condition], [scrap_probabilities], default = 0.03)


'''# ------------------------------------------------------------------------------------------

How we were getting the units scrap to make then more higher during the night?
- under the scrap probabilities variable we add a higher % to the shift of the night by using the where (where shift_time == night 0.035)

How we were getting the units scrap to make then more higher no just during the night also having in counts the last 6 monts?
Note: this will mean that the units scrap needs to increase the last 6 months.

- So we're selecting as well shift times under the night but we also need to select the last 6 months of the DataSet.

For the np.select we need(condition, choices, default)
Condition = the data needs to be in the last 6 months
Choice = it have to select night through the list of shift_time
Default = 0

Execution:

Condition -> testing_production_date = here produce the dates for the data set, from here we have to get the months from the last 6 months
Choice -> shift_time = shift_time is already addning more porcentage to the night 
Default -> 0

'''



# the result from the where is gonna give us the number that we have to put in the probability under the binominal

# fail_result_where = len([i for i in testing_where.tolist() if i == 'Fail'])

units_scraped_bio = rng.binomial(n=units_produced, p=scrap_probabilities_selecting)

df = pd.DataFrame(testing_production_date, columns=["Production_Date"])

testing_grouping_months = (
    df[df["Production_Date"].dt.to_period('M').between("2025-01", "2025-05")]
    )

print(units_produced)

print(shift_time)
# print(lot_id)
print(scrap_probabilities)
print(scrap_probabilities_selecting)
print(units_scraped_bio)
# print(len(production_date))

# print(df)

# print("Testing filter by month: \n", testing_grouping_months)

print(condition)