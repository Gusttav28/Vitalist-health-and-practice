import pandas as pd
import numpy as np


rng = np.random.default_rng(42)

'''New columns to add:
| [x] lot_id.  | string   | unique manufacturing identifier |
| [x] production_date  |  date  | production date of the devices |
| [x] line_id | string | unique manufacturing identifier from the production line|
| [x] shift | time | time of manufacturing production |
| [x] product_family | string | product family line |
| [] supplier_id | string | unique supplier indentifier |
| [] resin_batch_id | string | unique resin batch indentifier |
| [x] units_produce | interger | amount of units produce by the deparment |
| [x] units_scrapped | interger | amount of units scrapped |
| [] units_shipped | interger | amount of units shipped |
'''
def manufacturing_lots(lot_id: list[str], production_date:list[str], line_id:list[str], shift:list[str], product_family:list[str], units_produced:list[int], units_scrapped:list[int]):
    df = pd.DataFrame({
        "lot_id": lot_id,
        "production_date":production_date,
        "line_id": line_id,
        "shift": shift,
        "product_family":product_family,
        "units_produced": units_produced,
        "units_scrapped": units_scrapped
    })

    df["lot_scrap_rate"] = (
        df["units_scrapped"] / 
        df["units_produced"] * 100
    ).round(2)
    print(df)

    # print(df[df["shift"].isin(['Night', 'Day'])])

    # function too filter the date frame throught the time day:
    def df_time_day_filtering(time_day:str):
        df_time_day_shift = df.query(f"shift == '{time_day}' ")
        print(f"\n {time_day} shift: \n")
        return df_time_day_shift

    print(df_time_day_filtering("Day"))
    print(df_time_day_filtering("Evening"))
    print(df_time_day_filtering("Night"))

    # function to calculate scrap rate lots throught the time day:
    def calculate_shift_time_scrap_rate():
         # creating a new data frame to group different columns with differnt values.
        shift_summary = df.groupby(["shift", "line_id"], as_index=False)[
            ['units_produced', 'units_scrapped']
        ].sum()

        # adding a new column name scraped_rate to add the result of the scraped formula to get each scrap rate per shift time
        shift_summary["scrapped_units_rate"] = (
            shift_summary["units_scrapped"] / shift_summary["units_produced"] * 100
        ).round(2)

        return shift_summary

    print(calculate_shift_time_scrap_rate())

    def calculating_month_lots_produced_scrap():
        # production_date_in_range = df[
        #     df["production_date"].dt.to_period("M").between("2025-01", "2026-06")
        # ]
        # lots_produced_per_month = (
        #     production_date_in_range.groupby(production_date_in_range["production_date"].dt.to_period("M"))[["units_produced", "units_scrapped"]]
        #     .sum()
        # )

        # lots_produced_per_month["scrap_monthly_rate"] = (
        #     lots_produced_per_month["units_scrapped"] / lots_produced_per_month["units_produced"] * 100
        # ).round(2)
        
        # return lots_produced_per_month

        monthly_summary = df.groupby(
            pd.Grouper(key="production_date", freq="MS")
        ).agg(
            lots_produced = ("lot_id", "count"),
            units_produced = ("units_produced", "sum"),
            units_scrapped = ("units_scrapped", "sum"),
        ).reset_index()


        monthly_summary['scrap_rate'] = (
            monthly_summary["units_scrapped"] / monthly_summary["units_produced"] * 100
        ).round(2)

        return monthly_summary
    
    print(calculating_month_lots_produced_scrap())
    # xlsx_sheet_name = str 

    
    def generate_excel(xlsx_file_name: str):
        with pd.ExcelWriter(f'{xlsx_file_name}.xlsx', engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Production', startrow=0, index=False)

            # next_row1 = len(df) + 3

            # df_time_day_filtering("Day").to_excel(writer, sheet_name='Sheet 1', startrow=next_row1, index=False)

            # next_row2 = len(df) + 9

            # df_time_day_filtering("Evening").to_excel(writer, sheet_name='Sheet 1', startrow=next_row2, index=False)

            # next_row3 = len(df) + 14

            # df_time_day_filtering("Night").to_excel(writer, sheet_name='Sheet 1', startrow=next_row3, index=False)

            # next_row4 = len(df) + 19

            calculate_shift_time_scrap_rate().to_excel(writer, sheet_name='Shift Summary', startrow=0)

            calculating_month_lots_produced_scrap().to_excel(writer, sheet_name='Monthy Production', startrow = 0, index=False)


    
    
    generate_excel("Vitalist_Manufacturing_Analize_2026")



def generate_random_manufactoring_information():

    production_date_generation = pd.date_range(
        start="2025-01-01",
        end="2026-06-30",
        freq="D"
    )

    production_date = np.sort(
        rng.choice(production_date_generation, size = 4000, replace = True)
    )
    
    lot_id = [f"L{i:04d}"  for i in np.arange(1, 4001)]

    line_id = rng.choice(
        ['Line 1', 'Line 2'],
        size = 4000
    )

    # line_probabilities = np.where(line_id_choice == "line 2", 0.035, 0.03)


    shift_time = rng.choice(
        ['Day', 'Evening', 'Night'],
        size = 4000
    )

    product_family = rng.choice(
        ["Specialty", "Standard"],
        size = 4000
    )

    manufacturing_units_produced = rng.integers(
        low=800,
        high=1501,
        size=4000
    )
    
    # line_id = rng.binomial(n=manufacturing_units_produced, p=line_probabilities)

    scrap_units_probabilities = np.where(shift_time == "Night", 0.035, 0.03)

    condition = production_date > np.datetime64("2025-12-31")

    scrap_unints_probabilities_withSelect = np.select([condition], [scrap_units_probabilities], default = 0.03)

    manufacturing_units_scrap = rng.binomial(
        n = manufacturing_units_produced,
        p = scrap_unints_probabilities_withSelect,
    )


    print("Data Frame Vitalist \n")

    manufacturing_lots(
        lot_id,
        production_date,
        line_id,
        shift_time,
        product_family,
        manufacturing_units_produced,
        manufacturing_units_scrap
    )


generate_random_manufactoring_information()