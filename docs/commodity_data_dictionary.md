# ProcureIQ - Commodity Data Dictionary

## 1. Dataset Information

- Dataset: World Bank Commodity Price Data (Pink Sheet)
- Source: World Bank
- Source file: CMO-Historical-Data-Monthly.xlsx
- Sheet name: Monthly Prices
- Frequency: Monthly
- Currency: Nominal US Dollars (USD)
- Date range: January 1960 to November 2026
- Number of observations: 803
- Selected commodities: 6

## 2. Column Dictionary

| Column Name | Description | Data Type | Unit |
|---|---|---|---|
| date | Monthly observation date | Datetime | YYYY-MM-DD |
| aluminum | Aluminum benchmark price | Numeric | USD/mt |
| copper | Copper benchmark price | Numeric | USD/mt |
| iron_ore_cfr_spot | Iron ore spot benchmark price | Numeric | USD/dmtu |
| crude_oil_average | Average crude oil benchmark price | Numeric | USD/bbl |
| coal_australian | Australian coal benchmark price | Numeric | USD/mt |
| natural_gas_us | US natural gas benchmark price | Numeric | USD/MMBtu |

## 3. Measurement Units

- mt: Metric tonne (1000 kg)
- bbl: Barrel
- dmtu: Dry metric tonne unit
- MMBtu: Million British thermal units

## 4. Data Quality Checks

- Date data type conversion
- Numerical data type conversion
- Missing value detection
- Duplicate date detection
- Statistical validity checks
- Monthly time-series continuity check
- Column name standardization using snake_case

## 5. Missing Value Handling

The Australian coal column contains 120 missing observations
between January 1960 and December 1969.

Missing prices were not replaced with estimated values.

Two datasets are maintained:

### Historical Dataset (commodity_df)

- Records: 803
- Period: January 1960 to November 2026
- Missing coal prices: 120
- Purpose: Preserve available historical information.

### Complete Dataset (complete_df)

- Records: 683
- Period: January 1970 to November 2026
- Missing values: 0
- Duplicate dates: 0
- Missing months: 0
- Purpose: Multi-commodity analysis and machine learning.

## 6. Currency and Unit Standardization

Original currency and measurement units are preserved.

Future transformations will integrate exchange rate data
and perform appropriate unit conversions.

International benchmark prices are not necessarily
equivalent to actual supplier purchase prices.