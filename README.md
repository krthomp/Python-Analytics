# Sales Data Cleaning with Python

A beginner-friendly Python project that cleans a messy sales CSV file one column at a time. It saves the rows that pass every check to one file and the rows that need a human look, with the reason, to another.

All data in this project is made up for practice.

## What it does

1. Reads `raw_sales_data.csv` from this repository (through its raw GitHub URL).
2. Cleans each column in turn, with a comment on every step explaining why it is there.
3. Flags any row with a problem and records the reason.
4. Saves two files:
   - `cleaned_sales_data.csv`: rows that passed every check, plus a calculated `total` column
   - `review_rows.csv`: rows that need review, with a `review_reason` column

## Files

| File | Purpose |
|---|---|
| `clean_sales_data.py` | The cleaning script |
| `raw_sales_data.csv` | Made-up messy input data (25 rows) |
| `cleaned_sales_data.csv` | Output: clean rows |
| `review_rows.csv` | Output: rows flagged for review |

## Cleaning steps

| Column | What the script does | Flagged for review when |
|---|---|---|
| `order_id` | Trims extra spaces | The same order ID appears more than once |
| `order_date` | Reads mixed date styles (`2026-01-05`, `01/07/2026`, `Jan 9, 2026`) and saves them as `YYYY-MM-DD` | The date is missing or cannot be read |
| `store_name` | Trims spaces and standardizes capitalization | Not flagged |
| `region` | Trims spaces and standardizes capitalization | The region is blank |
| `product` | Trims spaces and standardizes capitalization | Not flagged |
| `quantity` | Converts text to numbers | It is missing, not a number (for example, "six"), zero, or negative |
| `unit_price` | Removes `$` and commas, then converts to numbers | The price is missing |
| `customer_email` | Trims spaces and converts to lowercase | The email is blank or not in a valid format |
| `total` | Calculates `quantity * unit_price` | Not applicable |

## Results on the sample data

- Rows loaded: 25
- Clean rows: 15
- Rows flagged for review: 10

## How to run it

1. Make sure Python 3 is installed.
2. Install the libraries:

   ```
   pip install pandas numpy
   ```

3. Run the script:

   ```
   python clean_sales_data.py
   ```

4. Open `cleaned_sales_data.csv` and `review_rows.csv` in the same folder.

The script loads the data from GitHub, so it needs an internet connection and the repository must be public.

## Skills practiced

- Python and pandas
- Cleaning data column by column
- Data validation and flagging problem rows
- Reading data from a CSV file over the web
- Writing readable, commented code

## Possible next steps

- Add a summary count of how many rows were flagged for each reason
- Add a chart of sales by store or product
- Practice the same steps on a public dataset

