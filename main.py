"""
clean_sales_data.py

Reads raw_sales_data.csv, cleans it one column at a time, and writes two files:
  - cleaned_sales_data.csv : rows that passed every check
  - review_rows.csv        : rows that need a human to look at them, with the reason

All data in this project is made up for practice.
"""

# pandas does the table work (reading, cleaning, saving CSV files).
import pandas as pd
# numpy gives us np.nan, the standard "missing value" marker.
import numpy as np
# Path builds file locations that work on any computer.
from pathlib import Path

# ---------------------------------------------------------------
# Step 0: Set up file locations and load the data
# ---------------------------------------------------------------
# The folder is still used later, to decide where the two output files are saved.
folder = Path(__file__).parent

# The web address of the raw CSV file on GitHub.
raw_url = "https://raw.githubusercontent.com/krthomp/Python-Analytics/main/raw_sales_data.csv"

# read_csv accepts a web address the same way it accepts a file name.
df = pd.read_csv(raw_url, dtype=str)

print(f"Rows loaded: {len(df)}")

# This column collects the reasons a row needs review. It starts empty for every row.
df["review_reason"] = ""

# ---------------------------------------------------------------
# Step 1: order_id
# ---------------------------------------------------------------
# strip() removes spaces at the start and end of the text.
df["order_id"] = df["order_id"].str.strip()

# duplicated() marks a row True if the same order_id already appeared above it.
# keep="first" means the first copy is fine and later copies are flagged.
is_duplicate = df.duplicated(subset="order_id", keep="first")
df.loc[is_duplicate, "review_reason"] += "duplicate order_id; "

# ---------------------------------------------------------------
# Step 2: order_date
# ---------------------------------------------------------------
# The dates arrive in different styles (2026-01-05, 01/07/2026, Jan 9, 2026).
# format="mixed" lets pandas read each one on its own.
# errors="coerce" turns anything unreadable into NaT (a missing date) instead of crashing.
df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", errors="coerce")

# isna() is True where the value is missing.
bad_date = df["order_date"].isna()
df.loc[bad_date, "review_reason"] += "missing or invalid order_date; "

# ---------------------------------------------------------------
# Step 3: store_name
# ---------------------------------------------------------------
# strip() removes extra spaces, title() makes "uptown store" and "UPTOWN STORE"
# both become "Uptown Store" so they count as the same store.
df["store_name"] = df["store_name"].str.strip().str.title()

# ---------------------------------------------------------------
# Step 4: region
# ---------------------------------------------------------------
df["region"] = df["region"].str.strip().str.title()

# A blank region is a missing value. If it is missing, the row needs review.
missing_region = df["region"].isna()
df.loc[missing_region, "review_reason"] += "missing region; "

# ---------------------------------------------------------------
# Step 5: product
# ---------------------------------------------------------------
df["product"] = df["product"].str.strip().str.title()

# ---------------------------------------------------------------
# Step 6: quantity
# ---------------------------------------------------------------
# to_numeric turns text like "2" into the number 2.
# A word like "six" cannot be converted, so errors="coerce" makes it missing.
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

missing_quantity = df["quantity"].isna()
df.loc[missing_quantity, "review_reason"] += "missing or non-numeric quantity; "

# Quantity should be at least 1. Zero or negative is flagged.
# (A missing quantity is not flagged twice, because NaN <= 0 is False.)
bad_quantity = df["quantity"] <= 0
df.loc[bad_quantity, "review_reason"] += "quantity is zero or negative; "

# ---------------------------------------------------------------
# Step 7: unit_price
# ---------------------------------------------------------------
# Remove the dollar sign and any commas so "$12.50" becomes "12.50".
# regex=False means "treat these as plain characters".
df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

missing_price = df["unit_price"].isna()
df.loc[missing_price, "review_reason"] += "missing unit_price; "

# ---------------------------------------------------------------
# Step 8: customer_email
# ---------------------------------------------------------------
# Lowercase and trim so the same email always looks the same.
df["customer_email"] = df["customer_email"].str.strip().str.lower()

# A simple check: some text, then @, then some text, then a dot, then some text.
# na=False means a blank email counts as "not valid" instead of causing an error.
valid_email = df["customer_email"].str.contains(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", na=False)
df.loc[~valid_email, "review_reason"] += "missing or invalid customer_email; "

# ---------------------------------------------------------------
# Step 9: add a total column
# ---------------------------------------------------------------
# Total for each row = quantity times unit_price.
# If either one is missing, the total stays missing.
df["total"] = df["quantity"] * df["unit_price"]

# ---------------------------------------------------------------
# Step 10: split into clean rows and review rows
# ---------------------------------------------------------------
# A row with an empty review_reason passed every check.
needs_review = df["review_reason"] != ""

review = df[needs_review].copy()
clean = df[~needs_review].drop(columns="review_reason").copy()

# Show dates as YYYY-MM-DD in the saved files.
clean["order_date"] = clean["order_date"].dt.strftime("%Y-%m-%d")
review["order_date"] = review["order_date"].dt.strftime("%Y-%m-%d")

# ---------------------------------------------------------------
# Step 11: save the two files and print a short summary
# ---------------------------------------------------------------
clean.to_csv(folder / "cleaned_sales_data.csv", index=False)
review.to_csv(folder / "review_rows.csv", index=False)

print(f"Clean rows:  {len(clean)}")
print(f"Review rows: {len(review)}")
print("Saved cleaned_sales_data.csv and review_rows.csv")