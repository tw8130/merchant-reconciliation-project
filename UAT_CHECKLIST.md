# User Acceptance Testing (UAT) Checklist
## Merchant Reconciliation System

**Project:** Merchant Payment Reconciliation System  
**Tester:** Tabitha Wanjiku Mwangi   
**Version:** 1.0

---

## Purpose of UAT

User Acceptance Testing verifies that the reconciliation system works correctly before being used for real merchant settlements. This checklist ensures:
- All transactions are processed correctly
- Reconciliation logic is accurate
- Reports are generated properly
- System handles exceptions appropriately

---

## Pre-Test Setup

- [ ] All required files are present (`bank_transactions.xlsx`, `merchant_settlements.xlsx`, `reconciliation_workbook.xlsx`)
- [ ] Python environment is set up with required packages
- [ ] Excel formulas in reconciliation_workbook.xlsx are not corrupted
- [ ] Output folder exists for storing test results

---

## Test Cases

### TC001: Verify Only Processed Transactions Are Included in Reconciliation

**Objective:** Ensure failed transactions are excluded from expected settlement calculations

**Test Steps:**
1. Open `bank_transactions.xlsx`
2. Count total transactions: Should be 18
3. Count "Processed" status transactions: Should be 16
4. Count "Failed" status transactions: Should be 2
5. Open `reconciliation_workbook.xlsx`, go to Reconciliation sheet
6. Verify Expected_Amount formulas only sum "Processed" transactions

**Expected Result:**
- Total transactions: 18
- Processed: 16
- Failed: 2
- Only 16 transactions should contribute to expected amounts

**Actual Result:**
- [ ] Pass ✓
- [ ] Fail ❌

**Notes:**
```
________________________________________________________________
________________________________________________________________
```

---

### TC002: Verify Failed Transactions Are Excluded

**Objective:** Confirm that merchants with only failed transactions don't appear in reconciliation

**Test Steps:**
1. Open `bank_transactions.xlsx`
2. Find "Nakumatt" - it has 1 transaction with "Failed" status
3. Find "Carrefour" - it has 1 "Failed" transaction (TXN015) but also has processed ones
4. Open `reconciliation_workbook.xlsx`, Reconciliation sheet
5. Verify Nakumatt does NOT appear in the merchant list
6. Verify Carrefour DOES appear (because it has some processed transactions)

**Expected Result:**
- Nakumatt: NOT in reconciliation (only failed transaction)
- Carrefour: IN reconciliation (has processed transactions despite 1 failure)

**Actual Result:**
- [ ] Pass ✓
- [ ] Fail ❌

**Notes:**
```
________________________________________________________________
________________________________________________________________
```

---

### TC003: Verify Net Amount Calculation (Amount - Fee)

**Objective:** Ensure net amounts are calculated correctly for processed transactions

**Test Steps:**
1. Open `reconciliation_workbook.xlsx`, Bank_Transactions sheet
2. Check formula in column H (Net_Amount) for row 2: Should be `=IF(F2="Processed", D2-G2, 0)`
3. Manually verify calculation for TXN001:
   - Amount: 1500
   - Fee: 45
   - Net Amount should be: 1455
4. Verify for TXN005 (Failed transaction):
   - Net Amount should be: 0 (because status is Failed)

**Expected Result:**
- TXN001 Net Amount: 1455
- TXN005 Net Amount: 0
- Formula applies correctly to all rows

**Actual Result:**
- [ ] Pass ✓
- [ ] Fail ❌

**Notes:**
```
________________________________________________________________
________________________________________________________________
```

---

### TC004: Verify Expected Amount Calculation (SUMIF Formula)

**Objective:** Test that expected amounts correctly sum net amounts by merchant

**Test Steps:**
1. Open `reconciliation_workbook.xlsx`, Reconciliation sheet
2. Check formula in B2 (Expected_Amount for first merchant): Should use SUMIF
3. Manually calculate for "Java House":
   - Find all "Java House" processed transactions in Bank_Transactions sheet
   - Sum their Net_Amounts
   - Should match Expected_Amount in Reconciliation sheet
4. Repeat spot-check for one other merchant

**Expected Result:**
- Formula: `=SUMIF(Bank_Transactions!B:B, A2, Bank_Transactions!H:H)`
- Manual calculation matches formula result

**Actual Result:**
- [ ] Pass ✓
- [ ] Fail ❌

**Manual Calculation for Java House:**
```
Transaction IDs: _______________________________________________
Net Amounts: ___________________________________________________
Total: _________________________________________________________
```

---

### TC005: Verify Actual Settlement Lookup (VLOOKUP Formula)

**Objective:** Ensure actual settlement amounts are correctly pulled from Merchant_Settlements sheet

**Test Steps:**
1. Open `reconciliation_workbook.xlsx`, Reconciliation sheet
2. Check formula in C2 (Actual_Settlement): Should use VLOOKUP or similar
3. For "Java House":
   - Check value in Merchant_Settlements sheet
   - Verify it matches in Reconciliation sheet
4. Test that non-existent merchant returns 0 (error handling)

**Expected Result:**
- Formula: `=IFERROR(VLOOKUP(A2, Merchant_Settlements!B:E, 3, FALSE), 0)`
- Java House actual settlement: 7084
- Missing merchants show 0, not #N/A error

**Actual Result:**
- [ ] Pass ✓
- [ ] Fail ❌

**Notes:**
```
________________________________________________________________
________________________________________________________________
```

---

### TC006: Verify Discrepancy Calculation

**Objective:** Confirm discrepancy = Expected - Actual

**Test Steps:**
1. Open `reconciliation_workbook.xlsx`, Reconciliation sheet
2. For each merchant, verify:
   - Discrepancy (D column) = Expected_Amount (B column) - Actual_Settlement (C column)
3. Manually calculate for "Java House":
   - Expected: (from B column)
   - Actual: (from C column)
   - Discrepancy should = Expected - Actual

**Expected Result:**
- All discrepancies calculated correctly
- Positive number = Underpaid
- Negative number = Overpaid
- Zero = Matched

**Actual Result:**
- [ ] Pass ✓
- [ ] Fail ❌

**Manual Verification:**
```
Merchant: Java House
Expected: _______  Actual: _______  Discrepancy: _______
Calculation correct? _______
```

---

### TC007: Verify Status Classification Logic

**Objective:** Test that status labels are assigned correctly based on discrepancy

**Test Steps:**
1. Open `reconciliation_workbook.xlsx`, Reconciliation sheet
2. Check formula in E2 (Status column)
3. Verify logic:
   - If Discrepancy = 0 → "Matched ✓"
   - If Actual_Settlement = 0 → "Missing Settlement ⚠️"
   - If Discrepancy > 0 → "Underpaid ❌"
   - If Discrepancy < 0 → "Overpaid ❌"
4. Test each condition if possible

**Expected Result:**
- Formula correctly implements nested IF logic
- All merchants have appropriate status

**Actual Result:**
- [ ] Pass ✓
- [ ] Fail ❌

**Status Breakdown:**
```
Matched: _______
Missing Settlement: _______
Underpaid: _______
Overpaid: _______
```

---

### TC008: Verify Summary Statistics

**Objective:** Test that summary calculations are accurate

**Test Steps:**
1. Open `reconciliation_workbook.xlsx`, Reconciliation sheet
2. Scroll to SUMMARY section (below reconciliation table)
3. Verify:
   - Total Merchants = COUNT of merchants
   - Matched = COUNTIF where Status = "Matched ✓"
   - Exceptions = Total - Matched
   - Total Discrepancy = SUM of all discrepancies

**Expected Result:**
- Total Merchants: 4
- Matched: (varies based on data)
- Exceptions: (varies)
- Total Discrepancy: Sum of absolute values

**Actual Result:**
- [ ] Pass ✓
- [ ] Fail ❌

**Summary Values:**
```
Total Merchants: _______
Matched: _______
Exceptions: _______
Total Discrepancy: KES _______
```

---

### TC009: Test Python Script Execution

**Objective:** Verify reconciliation.py runs without errors

**Test Steps:**
1. Open terminal/command prompt
2. Navigate to project folder
3. Run: `python reconciliation.py`
4. Check for any error messages
5. Verify output files are created in `output/` folder

**Expected Result:**
- Script runs without errors
- Console displays reconciliation report
- Files created:
  - `output/reconciliation_report.csv`
  - `output/exception_report.csv`

**Actual Result:**
- [ ] Pass ✓
- [ ] Fail ❌

**Error Messages (if any):**
```
________________________________________________________________
________________________________________________________________
```

---

### TC010: Test UAT Test Cases Script

**Objective:** Verify test_cases.py runs all automated tests

**Test Steps:**
1. Run: `python test_cases.py`
2. Observe test results for all 5 test cases
3. Verify test summary shows pass/fail counts
4. Check that `output/uat_test_results.csv` is created

**Expected Result:**
- All 5 test cases execute
- Test summary displayed
- CSV file created with results
- Most tests should PASS

**Actual Result:**
- [ ] Pass ✓
- [ ] Fail ❌

**Test Results:**
```
TC001: _______
TC002: _______
TC003: _______
TC004: _______
TC005: _______
Success Rate: _______
```

---

### TC011: Test Jupyter Notebook Visualization

**Objective:** Verify analysis_visualization.ipynb runs and creates charts

**Test Steps:**
1. Open Jupyter Notebook: `jupyter notebook`
2. Open `analysis_visualization.ipynb`
3. Run all cells (Cell → Run All)
4. Verify all charts display correctly
5. Check that `output/analysis_summary.xlsx` is created

**Expected Result:**
- All cells execute without errors
- Charts display properly:
  - Transaction status pie chart
  - Expected vs Actual bar chart
  - Discrepancy analysis
  - Dashboard visualizations
- Summary Excel file created

**Actual Result:**
- [ ] Pass ✓
- [ ] Fail ❌

**Charts Generated:**
```
1. Status Pie Chart: _______
2. Comparison Bar Chart: _______
3. Discrepancy Chart: _______
4. Dashboard: _______
5. Volume Analysis: _______
```

---

### TC012: Data Integrity Check

**Objective:** Ensure no data is lost or corrupted during processing

**Test Steps:**
1. Count rows in `bank_transactions.xlsx`: Should be 18 + 1 header = 19
2. Count rows in `merchant_settlements.xlsx`: Should be 4 + 1 header = 5
3. Verify no duplicate Transaction_IDs in bank transactions
4. Verify all merchant names are spelled consistently
5. Check for any null/empty values where they shouldn't be

**Expected Result:**
- All row counts correct
- No duplicate IDs
- No spelling variations
- No unexpected null values

**Actual Result:**
- [ ] Pass ✓
- [ ] Fail ❌

**Data Quality Issues Found:**
```
________________________________________________________________
________________________________________________________________
```

---

## Test Execution Summary

**Date Tested:** _______________  
**Tester Name:** Tabitha Wanjiku Mwangi  
**Environment:** Windows / Mac / Linux (circle one)

**Overall Results:**

| Total Test Cases | Passed | Failed | Not Tested |
|-----------------|--------|--------|------------|
| 12              |        |        |            |

**Pass Rate:** ________%

**Critical Issues Found:**
```
1. ________________________________________________________________
2. ________________________________________________________________
3. ________________________________________________________________
```

**Recommendations:**
```
________________________________________________________________
________________________________________________________________
________________________________________________________________
```

---

## Sign-Off

**Tester Signature:** _________________________  
**Date:** _________________________

**Status:**
- [ ] APPROVED - Ready for use
- [ ] APPROVED WITH MINOR ISSUES - Document noted
- [ ] REJECTED - Critical issues must be fixed

---

## Notes for Self

**"What is UAT?"**
> "UAT is User Acceptance Testing - it's the final testing phase where we verify the system works correctly before using it with real data. In this project, I created 12 test cases to check things like: formulas calculate correctly, failed transactions are excluded, and reports generate properly."

**"How the UAT was performed"**
> "Created a detailed checklist with test cases covering data integrity, formula accuracy, and exception handling. Each test case has clear steps, expected results, and space to document actual results. For example, I manually verified that net amounts equal transaction amount minus fee, and that only processed transactions are included in reconciliation."

**"What was tested?"**
> "Tested three main areas: 1) Data accuracy - making sure calculations are correct, 2) Business logic - verifying failed transactions are excluded and statuses are assigned properly, and 3) System functionality - confirming Python scripts and Excel formulas work as expected."
