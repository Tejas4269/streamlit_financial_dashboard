# Streamlit Financial Transaction Dashboard

A beginner-friendly interactive dashboard built with Python, Streamlit, and Pandas. It helps explore transaction data by date, customer, and asset class.

## Features

- Load the bundled sample CSV or upload your own CSV/Excel file.
- Validate required columns and clean invalid date/amount rows.
- Filter transactions by date range, asset class, and customer.
- View key metrics: total transaction value, transaction count, average transaction value, and unique customers.
- Visualize transaction value by asset class and daily transaction trends.
- View filtered transaction records.
- Export filtered records to CSV or Excel.

## Project structure

```text
streamlit_financial_dashboard/
├── app.py
├── requirements.txt
├── README.md
└── data/
    └── sample_transactions.csv
```

## Requirements

- Python 3.10 or later
- pip

## Run locally (Windows PowerShell)

Open a terminal in the project directory.

```powershell
python -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

The execution-policy command applies only to the current PowerShell session. Alternatively, skip activation and run:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m streamlit run app.py
```

Streamlit will print a local URL, typically http://localhost:8501.

## Expected input columns

Uploaded CSV/Excel files must contain these columns:

| Column | Description |
|---|---|
| `transaction_id` | Unique transaction identifier |
| `customer_id` | Customer identifier |
| `transaction_date` | Transaction date |
| `amount` | Transaction amount |
| `asset_class` | Asset category, e.g. Equity or Forex |

## Notes

- The included sample data is synthetic and for learning/demo purposes only.
- This project is an educational dashboard, not a production banking or investment system.
