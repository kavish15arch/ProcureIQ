import pandas as pd
import pytest

from src.commodity_pipeline import validate_data
def sample_data():

    df = pd.DataFrame({
        "date": pd.to_datetime(["2025-01-01", "2025-02-01"]),
        "aluminum": [2500, 2600],
        "copper": [9000, 9200],
        "iron_ore_cfr_spot": [100, 105],
        "crude_oil_average": [75, 80],
        "coal_australian": [120, 125],
        "natural_gas_us": [3.1, 3.2]
    })

    return df


def test_negative_price():

    df = sample_data()

    df.loc[0, "aluminum"] = -500

    with pytest.raises(ValueError):
        validate_data(df)


def test_missing_value():

    df = sample_data()

    df.loc[0, "copper"] = pd.NA

    with pytest.raises(ValueError):
        validate_data(df)


def test_duplicate_dates():

    df = sample_data()

    df.loc[1, "date"] = df.loc[0, "date"]

    with pytest.raises(ValueError):
        validate_data(df)


def test_empty_dataset():

    df = pd.DataFrame()

    with pytest.raises(ValueError):
        validate_data(df)

def test_zero_price():

    df = sample_data()

    df.loc[0, "copper"] = 0

    with pytest.raises(ValueError):
        validate_data(df)


def test_missing_month():

    df = sample_data()

    df["date"] = pd.to_datetime([
        "2025-01-01",
        "2025-03-01"
    ])

    with pytest.raises(ValueError):
        validate_data(df)

def test_chronological_order():

    df = sample_data()

    df["date"] = pd.to_datetime([
        "2025-02-01",
        "2025-01-01"
    ])

    with pytest.raises(ValueError):
        validate_data(df)

def test_allowed_coal_missing():

    df = sample_data()

    df["date"] = pd.to_datetime([
        "1969-12-01",
        "1970-01-01"
    ])

    df.loc[0, "coal_australian"] = pd.NA

    validate_data(df, allow_coal_missing=True)

def test_unexpected_coal_missing():

    df = sample_data()

    df.loc[0, "coal_australian"] = pd.NA

    with pytest.raises(ValueError):
        validate_data(df, allow_coal_missing=True)

def test_valid_data():

    df = sample_data()

    validate_data(df)