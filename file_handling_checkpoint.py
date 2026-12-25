"""
File Handling Checkpoint
------------------------
Objective: Practice file handling in Python using numpy to read a CSV file
and perform basic statistical analysis (mean, median, std) on loan amounts.
"""

import numpy as np

# 1. Define the CSV file path
csv_file_path = "Loan_data.csv"

# 2. Open the CSV file using open() and read it with numpy's genfromtxt()
#    - delimiter=',' specifies that values are comma-separated
#    - skip_header=1 skips the header row
#    - usecols=5 selects only the Loan_Amount column (0-indexed: 6th column)
#    - The `with` statement guarantees the file is closed after reading
with open(csv_file_path, "r") as file:
    loan_amounts = np.genfromtxt(
        file,
        delimiter=",",
        skip_header=1,
        usecols=5
    )

# Confirm the file is closed
print(f"File closed? {file.closed}")

# 3. Remove any NaN values (in case of missing data)
loan_amounts = loan_amounts[~np.isnan(loan_amounts)]

# 4. Perform basic statistical analysis using numpy
mean_loan = np.mean(loan_amounts)
median_loan = np.median(loan_amounts)
std_loan = np.std(loan_amounts)

# 5. Display results
print("=" * 45)
print("   LOAN AMOUNT STATISTICAL ANALYSIS")
print("=" * 45)
print(f"Total records analyzed : {len(loan_amounts)}")
print(f"Mean Loan Amount       : {mean_loan:,.2f}")
print(f"Median Loan Amount     : {median_loan:,.2f}")
print(f"Standard Deviation     : {std_loan:,.2f}")
print("=" * 45)
