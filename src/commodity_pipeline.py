from pathlib import Path
import pandas as pd

project_root = Path(__file__).resolve().parent.parent

raw_folder = project_root / "data" / "raw"

processed_folder = project_root / "data" / "processed"

file_path = raw_folder / "CMO-Historical-Data-Monthly.xlsx"

def extract_data(file_path):

    file = pd.ExcelFile(file_path)

    df = pd.read_excel(
        file,
        sheet_name="Monthly Prices",
        header=4,
        skiprows=[5]
    )

    return df


## Data Transformation
def transform_data(df):
    df=df.rename(columns={'Unnamed: 0':'Date'})

    required_columns = [
    "Date",
    "Aluminum",
    "Copper",
    "Iron ore, cfr spot",
    "Crude oil, average",
    "Coal, Australian",
    "Natural gas, US"
]
   
    commodity_df=df[required_columns].copy()


    commodity_df["Date"] = pd.to_datetime(
    commodity_df["Date"],
    format="%YM%m"
)
    commodity_df['Coal, Australian']=commodity_df['Coal, Australian'].replace(["...", "…"],pd.NA)

    commodity_df['Coal, Australian']=pd.to_numeric(commodity_df['Coal, Australian'])

    complete_df=commodity_df.dropna(
    subset=['Coal, Australian'],
).copy()


    complete_df = complete_df.reset_index(drop=True)


    column_mapping = {
    "Date": "date",
    "Aluminum": "aluminum",
    "Copper": "copper",
    "Iron ore, cfr spot": "iron_ore_cfr_spot",
    "Crude oil, average": "crude_oil_average",
    "Coal, Australian": "coal_australian",
    "Natural gas, US": "natural_gas_us"
}
    commodity_df = commodity_df.rename(columns=column_mapping)

    complete_df = complete_df.rename(columns=column_mapping)


    return commodity_df, complete_df



### Data Validation

def validate_data(df, allow_coal_missing=False):

    ## Empty Dataset check
    if len(df)==0:
        raise ValueError('Dataset is Empty')

    ## If there are missing values

    if allow_coal_missing == True:
        
        if df.drop(columns=['coal_australian']).isna().sum().sum()>0:
            raise ValueError('Unexpected missing Values')
        
        missing_coal_dates=df[
            df['coal_australian'].isna()
        ]['date']

        if (missing_coal_dates>='1970-01-01').sum()>0:
            raise ValueError ('Unexpected coal missing values found')
    else:
        if df.isna().sum().sum()>0:
            raise ValueError('Dataset Contains missing values')

    ## if there are duplicate dates

    if df.duplicated(subset=['date']).sum()>0:
        raise ValueError('There are duplicates')


    ### Price Validity Check

    price_columns = [
    "aluminum",
    "copper",
    "iron_ore_cfr_spot",
    "crude_oil_average",
    "coal_australian",
    "natural_gas_us"
]
    for column in price_columns:
        if df[column].min()<=0:
            raise ValueError ('Price cant be negative or zero')

    ### Monotonic Increasing of dates 

    if not df['date'].is_monotonic_increasing:
        raise ValueError ('Dates are not in chronological order')

    ## Time series continuity Check
    expected_dates = pd.date_range(
    start=df["date"].min(),
    end=df["date"].max(),
    freq="MS"
)
    missing_dates = expected_dates[
    ~expected_dates.isin(df["date"])
]
    if len(missing_dates) > 0:
        raise ValueError("Dataset contains missing months")

    if len(expected_dates) != len(df):
        raise ValueError("Unexpected number of monthly records")

    print('Data Validation is sucessfull')


def load_data(commodity_df, complete_df, processed_folder):

    commodity_df.to_csv(
        processed_folder / "commodity_prices_historical.csv",
        index=False
    )

    complete_df.to_csv(
        processed_folder / "commodity_prices_complete.csv",
        index=False
    )

    print("Files saved successfully!")


def main():

    df = extract_data(file_path)

    commodity_df, complete_df = transform_data(df)

    validate_data(commodity_df, allow_coal_missing=True)

    validate_data(complete_df)

    load_data(commodity_df, complete_df, processed_folder)

    print("ETL pipeline completed successfully")


if __name__ == "__main__":
    main()




