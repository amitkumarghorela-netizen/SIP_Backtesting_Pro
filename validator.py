"""
=========================================================
Strategy Validator
---------------------------------------------------------
Sanity-checks a per-ticker transaction report. Auto-detects
columns across all strategies (traditional / VA / mean-
reversion / drawdown / adaptive).

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

import os
import glob
import sys

import pandas as pd


class StrategyValidator:

    # Preferred column groups (fall back gracefully if missing)
    PREFERRED_FIRST = [
        "Date", "Price",
        "Signal", "Regime",
        "High Water Mark", "HWM",
        "MA",
        "Drawdown %", "Drawdown",
        "Deviation %",
        "Slabs",
        "Target Value",
        "Portfolio Value",
        "Investment",
        "Units Bought", "Units",
        "Total Units",
        "Total Investment",
    ]

    def __init__(self, report_file):
        self.file = report_file
        if not os.path.exists(report_file):
            raise FileNotFoundError(report_file)
        self.df = pd.read_csv(report_file)

    def _select_columns(self):
        cols = list(self.df.columns)
        selected = []
        for c in self.PREFERRED_FIRST:
            if c in cols and c not in selected:
                selected.append(c)
        # Append any other columns we didn't list
        for c in cols:
            if c not in selected:
                selected.append(c)
        return selected

    def validate(self):

        cols = self._select_columns()

        print("\n")
        print("=" * 100)
        print(f"REPORT : {self.file}")
        print("=" * 100)
        print(f"Total Rows : {len(self.df)}")
        print(f"Columns    : {list(self.df.columns)}")

        print("\n" + "-" * 100)
        print("FIRST 15 SIP TRANSACTIONS")
        print("-" * 100)
        print(self.df[cols].head(15).to_string(index=False))

        print("\n" + "-" * 100)
        print("LAST 15 SIP TRANSACTIONS")
        print("-" * 100)
        print(self.df[cols].tail(15).to_string(index=False))

        print("\n" + "-" * 100)
        print("SUMMARY STATS")
        print("-" * 100)

        if "Investment" in self.df.columns:
            inv = self.df["Investment"].fillna(0)
            print(f"Total Invested     : {inv.sum():,.2f}")
            print(f"Maximum SIP        : {inv.max():,.2f}")
            print(f"Minimum SIP        : {inv.min():,.2f}")
            n_zero = (inv == 0).sum()
            print(f"Skip / 0-invest    : {n_zero} periods")
        if "Units Bought" in self.df.columns or "Units" in self.df.columns:
            uc = "Units Bought" if "Units Bought" in self.df.columns else "Units"
            print(f"Total Units Bought : {self.df[uc].sum():,.6f}")
        if "Drawdown %" in self.df.columns:
            print(f"Highest Drawdown   : {self.df['Drawdown %'].max():.2f} %")
        if "Deviation %" in self.df.columns:
            print(f"Max MA Deviation   : {self.df['Deviation %'].max():.2f} %")
        if "Portfolio Value" in self.df.columns:
            print(f"Final Portfolio    : {self.df['Portfolio Value'].iloc[-1]:,.2f}")
        if "Signal" in self.df.columns:
            print("Signal breakdown   :")
            print(self.df["Signal"].value_counts().to_string())
        elif "Regime" in self.df.columns:
            print("Regime breakdown   :")
            print(self.df["Regime"].value_counts().to_string())


def main():

    from config import REPORT_FOLDER

    target = sys.argv[1] if len(sys.argv) > 1 else None

    if target is None:
        files = sorted(glob.glob(os.path.join(REPORT_FOLDER, "*_Report.csv")))
    else:
        if os.path.isdir(target):
            files = sorted(glob.glob(os.path.join(target, "*_Report.csv")))
        else:
            files = [target]

    if not files:
        print("No report files found. Run main.py first.")
        sys.exit(1)

    for f in files:
        StrategyValidator(f).validate()


if __name__ == "__main__":
    main()
