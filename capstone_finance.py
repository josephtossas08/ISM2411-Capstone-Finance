"""
ISM2411 Capstone: Small-Business Loan Portfolio Analysis
Run from the project root: python3 capstone_finance.py
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
CHARTS = ROOT / "charts"
CHARTS.mkdir(exist_ok=True)

df = pd.read_csv(DATA / "capstone_finance.csv")
# Standardize column names and convert date/currency fields to usable types.
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
df["application_date"] = pd.to_datetime(df["application_date"], errors="coerce")
for col in ["loan_amount", "profit"]:
    df[col] = pd.to_numeric(df[col].astype(str).str.replace(r"[$,]", "", regex=True), errors="coerce")

# Clean inconsistent category labels and known misspellings.
df["industry"] = (df["industry"].astype("string").str.strip().str.lower()
                  .replace({"resturants": "restaurants", "constrction": "construction"}).str.title())
df["region"] = df["region"].astype("string").str.strip().replace("", pd.NA).fillna("Unknown")

# Treat the placeholder employee count as missing; validate credit-score range.
df["employees"] = pd.to_numeric(df["employees"], errors="coerce")
df.loc[df["employees"] == 9999, "employees"] = np.nan
df["credit_score"] = pd.to_numeric(df["credit_score"], errors="coerce")
df.loc[~df["credit_score"].between(300, 850), "credit_score"] = np.nan

# Remove exact duplicate records while retaining negative profit values as real outcomes.
df = df.drop_duplicates().copy()
df["credit_band"] = pd.cut(
    df["credit_score"], bins=[0, 599, 649, 699, 749, 1000],
    labels=["Below 600", "600–649", "650–699", "700–749", "750+"]
)
df.to_csv(DATA / "clean_data.csv", index=False)

# Finding 1: default rate by credit-score band.
default_rate = df.groupby("credit_band", observed=False)["loan_status"].apply(
    lambda s: (s.str.strip().str.lower() == "default").mean() * 100
)
ax = default_rate.plot(kind="bar", figsize=(8, 4.5), title="Default Rate by Credit Score")
ax.set_xlabel("Credit Score"); ax.set_ylabel("Loans in Default (%)")
plt.xticks(rotation=0); plt.tight_layout()
plt.savefig(CHARTS / "chart1_default_rate_by_credit_score.png", dpi=180); plt.close()

# Finding 2: total recorded profit/loss by industry.
industry_profit = df.groupby("industry")["profit"].sum().sort_values(ascending=False) / 1_000_000
ax = industry_profit.plot(kind="bar", figsize=(8, 4.5), title="Total Recorded Profit/Loss by Industry")
ax.set_xlabel("Industry"); ax.set_ylabel("Profit / Loss ($ millions)")
plt.xticks(rotation=35, ha="right"); plt.axhline(0, linewidth=.8); plt.tight_layout()
plt.savefig(CHARTS / "chart2_profit_by_industry.png", dpi=180); plt.close()

# Additional descriptive chart: average interest rate by credit-score band.
avg_rate = df.groupby("credit_band", observed=False)["interest_rate"].mean()
ax = avg_rate.plot(kind="bar", figsize=(8, 4.5), title="Average Interest Rate by Credit Score")
ax.set_xlabel("Credit Score"); ax.set_ylabel("Average Interest Rate (%)")
plt.xticks(rotation=0); plt.tight_layout()
plt.savefig(CHARTS / "chart3_interest_rate_by_credit_score.png", dpi=180); plt.close()

print(f"Original rows: {len(pd.read_csv(DATA / 'capstone_finance.csv')):,}")
print(f"Clean rows: {len(df):,}")
print(f"Overall default rate: {(df['loan_status'].str.lower() == 'default').mean():.1%}")
print("Analysis complete. Clean data and charts saved.")
