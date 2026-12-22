# ProcureIQ

## Intelligent Manufacturing Procurement & Commodity Risk Platform

### Project Overview

ProcureIQ is an end-to-end decision-support platform designed
to help manufacturing companies optimise raw material procurement,
reduce purchasing costs and manage commodity price and supplier risks.

### Business Problem

Manufacturing companies must determine:

- When to purchase raw materials.
- How much material to purchase.
- Which suppliers to select.
- How to minimise procurement and inventory costs.

### Current Implementation

- Procurement timing calculator.
- Reusable Python functions.
- Input validation and exception handling.
- Structured dictionary-based outputs.
- Five automated unit tests using pytest.

### Planned Features

- Automated commodity price data ingestion.
- SQL-based procurement data warehouse.
- Machine learning for commodity price forecasting.
- Supplier risk prediction.
- Procurement and inventory optimisation.
- Excel financial modelling.
- Interactive Tableau dashboards.

### Technologies

Currently implemented:
- Python
- Pytest
- Git
- GitHub

Planned:
- MySQL
- Pandas
- Apache Airflow
- Scikit-learn
- Tableau
- Microsoft Excel
- Docker

### Installation

Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Running the Calculator

```bash
python src/procurement_calculator.py
```

### Running Automated Tests

```bash
python -m pytest -v
```

### Project Status

Under active development.

### Author

Kavish Kohli
Mechanical Engineering, Punjab Engineering College.