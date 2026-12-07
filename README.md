# ISM2411 Capstone: Small-Business Loan Portfolio Analysis

**Video presentation:** Add your public YouTube video link here after recording.

## Project overview
This project analyzes 5,000 small-business loan records to explore credit risk and loan profitability. The cleaned dataset contains 4,960 records after removing 40 exact duplicate rows.

## How to run
1. Install Python 3 and open Terminal in this project folder.
2. Install the required packages: `python3 -m pip install -r requirements.txt`
3. Run the analysis: `python3 capstone_finance.py`

The script reads `data/capstone_finance.csv`, writes `data/clean_data.csv`, and creates the charts in `charts/`.

## Business findings
1. Default rates are higher among lower credit-score bands: 27.3% for borrowers below 600 compared with 3.3% for borrowers at 750 or above.
2. Technology had the highest total recorded profit ($1,965,365.72); Restaurants had the largest total recorded loss (-$4,605,903.11).
3. The analysis also compares average interest rates across credit-score bands.

## Data cleaning
- Removed 40 exact duplicate records (5,000 original rows; 4,960 cleaned rows).
- Standardized column names and converted application dates and currency-formatted fields to usable types.
- Standardized industry labels and corrected the misspellings `Resturants` and `Constrction`.
- Replaced missing/blank regions with `Unknown`.
- Treated employee count `9999` as a missing-value placeholder.
- Marked credit scores outside the 300–850 range as missing.
- Preserved negative profit values because they represent recorded losses.

## Project files
- `capstone_finance.py`: reproducible Python analysis.
- `data/capstone_finance.csv`: original dataset.
- `data/clean_data.csv`: cleaned dataset.
- `charts/`: charts created by the analysis.
- `capstone_report.pdf`: written findings and recommendations.
- `requirements.txt`: Python dependencies.
