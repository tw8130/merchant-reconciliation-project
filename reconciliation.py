"""
Merchant Payment Reconciliation System
A simple system to reconcile bank transactions with merchant settlements
"""

import pandas as pd
import numpy as np
from datetime import datetime

class MerchantReconciliation:
    """
    Simple reconciliation system for matching bank transactions 
    with merchant settlements
    """
    
    def __init__(self, bank_file, settlement_file):
        """
        Initialize with file paths for bank and settlement data
        
        Args:
            bank_file: Path to bank transactions CSV
            settlement_file: Path to merchant settlements CSV
        """
        self.bank_df = pd.read_csv(bank_file)
        self.settlement_df = pd.read_csv(settlement_file)
        self.reconciliation_report = None
        
    def process_bank_transactions(self):
        """
        Calculate expected settlement amounts from bank transactions
        Only processed transactions should be settled (not failed ones)
        """
        # Filter only processed transactions
        processed = self.bank_df[self.bank_df['Status'] == 'Processed'].copy()
        
        # Calculate net amount (transaction amount minus fee)
        processed['Net_Amount'] = processed['Amount'] - processed['Fee']
        
        # Group by merchant and sum up amounts
        expected = processed.groupby('Merchant_Name').agg({
            'Net_Amount': 'sum',
            'Transaction_ID': 'count'
        }).reset_index()
        
        expected.columns = ['Merchant_Name', 'Expected_Amount', 'Expected_Count']
        
        return expected
    
    def reconcile(self):
        """
        Main reconciliation function
        Compares what merchants should receive vs what they actually received
        """
        # Get expected amounts from bank data
        expected = self.process_bank_transactions()
        
        # Merge with actual settlements
        reconciliation = expected.merge(
            self.settlement_df[['Merchant_Name', 'Total_Amount', 'Number_of_Transactions']],
            on='Merchant_Name',
            how='outer',
            suffixes=('_Expected', '_Actual')
        )
        
        # Fill missing values with 0
        reconciliation = reconciliation.fillna(0)
        
        # Calculate discrepancy
        reconciliation['Discrepancy'] = (
            reconciliation['Expected_Amount'] - reconciliation['Total_Amount']
        )
        
        # Determine status
        def get_status(row):
            if row['Discrepancy'] == 0:
                return 'Matched ✓'
            elif row['Total_Amount'] == 0:
                return 'Missing Settlement ⚠️'
            elif row['Expected_Amount'] == 0:
                return 'Unexpected Settlement ⚠️'
            elif row['Discrepancy'] > 0:
                return 'Underpaid ❌'
            else:
                return 'Overpaid ❌'
        
        reconciliation['Status'] = reconciliation.apply(get_status, axis=1)
        
        self.reconciliation_report = reconciliation
        return reconciliation
    
    def generate_exception_report(self):
        """
        Create a report of only the items that don't match
        """
        if self.reconciliation_report is None:
            self.reconcile()
        
        # Filter only items with discrepancies
        exceptions = self.reconciliation_report[
            self.reconciliation_report['Status'] != 'Matched ✓'
        ].copy()
        
        return exceptions
    
    def get_summary_stats(self):
        """
        Get summary statistics of the reconciliation
        """
        if self.reconciliation_report is None:
            self.reconcile()
        
        total_merchants = len(self.reconciliation_report)
        matched = len(self.reconciliation_report[
            self.reconciliation_report['Status'] == 'Matched ✓'
        ])
        exceptions = total_merchants - matched
        total_discrepancy = self.reconciliation_report['Discrepancy'].abs().sum()
        
        return {
            'Total Merchants': total_merchants,
            'Matched': matched,
            'Exceptions': exceptions,
            'Match Rate': f"{(matched/total_merchants)*100:.1f}%",
            'Total Discrepancy Amount': f"KES {total_discrepancy:,.2f}"
        }
    
    def save_reports(self, output_dir='output'):
        """
        Save reconciliation and exception reports to CSV
        """
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        if self.reconciliation_report is None:
            self.reconcile()
        
        # Save full reconciliation report
        self.reconciliation_report.to_csv(
            f'{output_dir}/reconciliation_report.csv', 
            index=False
        )
        
        # Save exceptions only
        exceptions = self.generate_exception_report()
        exceptions.to_csv(
            f'{output_dir}/exception_report.csv', 
            index=False
        )
        
        print(f"✓ Reports saved to {output_dir}/ folder")
        print(f"  - reconciliation_report.csv")
        print(f"  - exception_report.csv")


def main():
    """
    Main function to run the reconciliation
    """
    print("=" * 60)
    print("MERCHANT PAYMENT RECONCILIATION SYSTEM")
    print("=" * 60)
    print()
    
    # Initialize reconciliation system
    recon = MerchantReconciliation(
        bank_file='data/bank_transactions.csv',
        settlement_file='data/merchant_settlements.csv'
    )
    
    # Run reconciliation
    print("Running reconciliation...")
    report = recon.reconcile()
    
    # Display results
    print("\n" + "=" * 60)
    print("RECONCILIATION REPORT")
    print("=" * 60)
    print(report.to_string(index=False))
    
    # Show summary
    print("\n" + "=" * 60)
    print("SUMMARY STATISTICS")
    print("=" * 60)
    summary = recon.get_summary_stats()
    for key, value in summary.items():
        print(f"{key}: {value}")
    
    # Show exceptions
    print("\n" + "=" * 60)
    print("EXCEPTION REPORT (Items that don't match)")
    print("=" * 60)
    exceptions = recon.generate_exception_report()
    if len(exceptions) > 0:
        print(exceptions.to_string(index=False))
    else:
        print("No exceptions found - all settlements match!")
    
    # Save reports
    print("\n" + "=" * 60)
    recon.save_reports()
    print("=" * 60)
    

if __name__ == "__main__":
    main()
