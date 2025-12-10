# Sales Per Hour — Pharmacy Schedule Optimizer

A Python tool that processes hourly sales data and computes optimal store operating schedules: peak hours, opening times, closing times, and early-close indicators.

## Overview

This project takes an Excel file with hourly sales data and enriches it with business-driven signals:
- **Peak Value & Hour**: Maximum sales hour
- **Open Hour**: First morning hour (06:00, 07:00, 08:00) with sales ≥ 40% of peak; defaults to 08:00
- **Close Hour**: Last hour with sales ≥ 50% of peak
- **Early-Close Signal**: Detects first weak hour (< 20% of peak) between 02:00–23:00 for early closure decision

## Quick Start

### Requirements
- Python 3.7+
- pandas
- openpyxl (for Excel support)

### Installation

```bash
pip install -r requirements.txt
```

### Usage

**From command line:**
```bash
python process_sales.py "sales_per_hour (1).xlsx"
```
Output: `pharmacy_final_output.xlsx`

**From Python/Notebook:**
```python
import pandas as pd
from process_sales import process_sales

df = pd.read_excel("sales_per_hour (1).xlsx")
time_cols = list(df.columns[1:])  # All columns except first
result = process_sales(df, time_cols)
result.to_excel("output.xlsx", index=False)
```

## File Structure

- `process_sales.py` — Core processing module
- `finalversion.ipynb` — Interactive notebook example
- `sales_per_hour (1).xlsx` — Sample input data

## Business Rules

| Signal | Rule |
|--------|------|
| Peak Value | Maximum sales value across all hours |
| Peak Hour | Hour column where peak occurs |
| Open Hour | First hour in [06:00, 07:00, 08:00] ≥ 40% peak; default 08:00 |
| Close Hour | Last hour ≥ 50% peak |
| Early Close | Triggered if any hour (02:00–23:00) < 20% peak |

## Author Notes

This tool helps pharmacy managers optimize staffing and store hours based on actual sales patterns. Thresholds (40%, 50%, 20%) can be customized via function parameters if business rules change.
