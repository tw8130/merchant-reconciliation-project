# Merchant Payment Reconciliation System

A simple Python-based system to learn how banks reconcile merchant payments by matching transaction data with settlement records.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Status](https://img.shields.io/badge/Status-Learning%20Project-green.svg)

## 📋 What This Project Does

This project simulates how banks verify that merchants received the correct payment amounts. It compares:
- **Bank transaction records** (what the bank processed)
- **Merchant settlement records** (what merchants actually received)

And identifies:
- ✅ Matched settlements (correct amounts)
- ❌ Underpayments or overpayments
- ⚠️ Missing settlements
- 🚫 Failed transactions that shouldn't be settled

## 🎯 What I Learned

- How merchant payment reconciliation works in banking
- Using Python and pandas to analyze financial data
- Identifying discrepancies between two data sources
- Basic User Acceptance Testing (UAT) principles
- Creating reports for exceptions and audit trails
- Working with CSV files and data validation

## 📁 Project Structure

```
merchant-reconciliation-project/
├── data/
│   ├── bank_transactions.csv        # Bank processing records
│   └── merchant_settlements.csv     # What merchants received
├── output/
│   ├── reconciliation_report.csv    # Full reconciliation results
│   ├── exception_report.csv         # Items requiring attention
│   └── uat_test_results.csv         # Test case results
├── reconciliation.py                # Main reconciliation logic
├── test_cases.py                    # UAT test cases
├── reconciliation_notebook.ipynb    # Interactive Jupyter notebook
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## 🚀 How to Run

### Option 1: Command Line (Simple)

1. **Install Python** (if you don't have it)
   - Download from https://www.python.org/downloads/
   - Make sure to check "Add Python to PATH" during installation

2. **Install required packages**
   ```bash
   pip install pandas numpy matplotlib jupyter
   ```
   
   Or use the requirements file:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the reconciliation**
   ```bash
   python reconciliation.py
   ```

4. **Run the test cases**
   ```bash
   python test_cases.py
   ```

### Option 2: Jupyter Notebook (Interactive)

1. **Install Jupyter** (if not already installed)
   ```bash
   pip install jupyter
   ```

2. **Start Jupyter**
   ```bash
   jupyter notebook
   ```

3. **Open the notebook**
   - Navigate to `reconciliation_notebook.ipynb`
   - Run each cell step-by-step to see the process

## 📊 Sample Output

When you run `reconciliation.py`, you'll see:

```
============================================================
MERCHANT PAYMENT RECONCILIATION SYSTEM
============================================================

Running reconciliation...

============================================================
RECONCILIATION REPORT
============================================================
Merchant_Name  Expected_Amount  Total_Amount  Discrepancy  Status
Java House            7084.0        7084.0          0.0  Matched ✓
Carrefour            10004.0       10004.0          0.0  Matched ✓
Naivas                4314.6        4314.6          0.0  Matched ✓
KFC                   3263.5        3263.5          0.0  Matched ✓

============================================================
SUMMARY STATISTICS
============================================================
Total Merchants: 4
Matched: 4
Exceptions: 0
Match Rate: 100.0%
Total Discrepancy Amount: KES 0.00
```

## 🧪 Test Cases (UAT)

The project includes 5 test cases:

| Test ID | Test Case                           | Purpose                                          |
|---------|-------------------------------------|--------------------------------------------------|
| TC001   | Verify processed transactions       | Ensure only successful transactions are included |
| TC002   | Verify failed transactions excluded | Failed transactions shouldn't be settled         |
| TC003   | Verify settlement amounts match     | Check if amounts are correct                     |
| TC004   | Identify missing settlements        | Find merchants who didn't receive payment        |
| TC005   | Calculate total discrepancies       | Sum up all mismatches                            |

Run them with:
```bash
python test_cases.py
```

## 📈 Data Explanation

### Bank Transactions (`bank_transactions.csv`)

```csv
Transaction_ID,Merchant_Name,Transaction_Date,Amount,Card_Network,Status,Fee
TXN001,Java House,2026-02-01,1500,Visa,Processed,45
```

- **Transaction_ID**: Unique identifier for each transaction
- **Merchant_Name**: Which merchant processed the transaction
- **Amount**: Original transaction amount
- **Fee**: Processing fee (deducted from settlement)
- **Status**: Processed (settle it) or Failed (don't settle)

### Merchant Settlements (`merchant_settlements.csv`)

```csv
Settlement_ID,Merchant_Name,Settlement_Date,Total_Amount,Number_of_Transactions
SETT001,Java House,2026-02-10,7084,4
```

- **Total_Amount**: What the merchant actually received
- **Number_of_Transactions**: Count of transactions settled

## 💡 Key Concepts

### 1. Net Amount Calculation
```
Net Amount = Transaction Amount - Processing Fee
```

Example:
- Transaction: KES 1,500
- Fee: KES 45
- **Net Amount: KES 1,455** (what merchant receives)

### 2. Reconciliation Logic
```
Discrepancy = Expected Amount - Actual Settlement
```

- If discrepancy = 0 → **Matched ✓**
- If discrepancy > 0 → **Underpaid ❌** (merchant got less)
- If discrepancy < 0 → **Overpaid ❌** (merchant got more)

### 3. Exception Handling
- **Missing Settlement**: Processed transaction but no settlement
- **Unexpected Settlement**: Settlement but no processed transaction
- **Failed Transactions**: Ignored (shouldn't be settled)

## 🛠️ Technologies Used

- **Python 3.8+**: Programming language
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical operations
- **matplotlib**: Data visualization
- **Jupyter**: Interactive notebooks


## 🔄 How to Clone to GitHub

1. **Create a new repository on GitHub**
   - Go to GitHub.com
   - Click "New Repository"
   - Name it: `merchant-reconciliation-project`
   - Don't initialize with README (we already have one)

2. **Upload this project**
   ```bash
   cd merchant-reconciliation-project
   git init
   git add .
   git commit -m "Initial commit: Merchant reconciliation learning project"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/merchant-reconciliation-project.git
   git push -u origin main
   ```

3. **Done!** Your project is now on GitHub.


## 📚 Next Steps to Learn More

1. Study real card network rules (Visa, Mastercard)
2. Learn about chargeback processes
3. Understand multi-currency reconciliation
4. Explore automated reconciliation tools (IntelliMatch, etc.)
5. Practice with larger datasets

