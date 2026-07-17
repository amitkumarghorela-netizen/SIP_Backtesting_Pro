"""
=========================================================
Professional Backtesting Framework
Configuration File

Author  : Amit Kumar
Version : 1.1
=========================================================
"""

# =========================================================
# FOLDERS
# =========================================================

DATA_FOLDER = "Data"

REPORT_FOLDER = "Reports"

LOG_FOLDER = "Logs"

# =========================================================
# DOWNLOAD SETTINGS
# =========================================================

START_DATE = "2004-01-01"

END_DATE = None          # None = Today

INTERVAL = "1d"

RETRY_COUNT = 3

AUTO_ADJUST = False

# =========================================================
# STOCK LIST
# =========================================================
#
# Legacy flat list (kept for backwards compatibility).
# If ACTIVE_ASSET_CATEGORIES is set (non-empty), this list is
# automatically overridden in main.py via assets.get_tickers().

STOCKS = [

    "GOOG",
    "AAPL",
    "MSFT",
    "NVDA",
    "AMZN",
    "META",
    "TSLA",

]

# =========================================================
# ASSET CATEGORY SELECTION
# =========================================================
#
# Which predefined asset universes to include in the run.
#
# Single categories:
#   "IN_ETFS"   – 35  Indian ETFs (NSE .NS)
#   "IN_STOCKS" – 80  Indian large/mid-cap stocks (NSE .NS)
#   "IN_MFS"    – 63  Indian Mutual Funds  (see assets.py note)
#   "US_ETFS"   – 55  US ETFs
#   "US_STOCKS" – 90  US stocks
#   "US_MFS"    – 20  US mutual funds
#
# Aggregate shortcuts:
#   "ALL_IN", "ALL_US", "ALL_ETFS", "ALL_STOCKS", "ALL_MFS", "ALL"
#
# Leave empty [] to use the legacy STOCKS list above as-is.

ACTIVE_ASSET_CATEGORIES = []
#  ^ set to e.g. ["IN_STOCKS","US_STOCKS"] to pick predefined universe
#    leave as [] to use the legacy STOCKS list below


# =========================================================
# ACTIVE STRATEGY
# =========================================================

ACTIVE_STRATEGY = "adaptive_sip_v1"

# Available Strategies
#
# traditional_sip  – Fixed amount each period (same as DCA)
# dca              – Alias for traditional_sip (Dollar Cost Averaging)
# lump_sum         – Invest everything on day 1
# adaptive_sip_v1  – Value Averaging with linear target path
# adaptive_sip_v2  – Value Averaging with growth-adjusted target path (~10% p.a.)
# mean_reversion_sip – Adjusts SIP by price deviation from moving average
#
# ---------- Legacy aliases (keep for backwards compatibility) ----------
# normal_sip         -> same as traditional_sip
# dynamic_drawdown   – SIP increases on drawdown slabs (original strategy)
# adaptive_sip       – Drawdown-based bull/sideways/bear adaptive SIP
#                      (now aliased as drawdown_adaptive_sip)

# =========================================================
# PRICE SETTINGS
# =========================================================

PRICE_COLUMN = "Adj Close"

# =========================================================
# BASE SIP
# =========================================================

BASE_SIP = 10000

MINIMUM_SIP = 2500

# =========================================================
# BULL MARKET SETTINGS
# =========================================================

ENABLE_BULL_MODE = True

REDUCTION_FACTOR = 0.50

# =========================================================
# SIDEWAYS MARKET
# =========================================================

ENABLE_SIDEWAYS_MODE = True

# =========================================================
# BEAR MARKET SETTINGS
# =========================================================

ENABLE_BEAR_MODE = True

DRAWDOWN_STEP = 5

STEP_INCREASE = 5000

# =========================================================
# HIGH WATER MARK
# =========================================================

USE_HIGH_WATER_MARK = True

# =========================================================
# MAX SIP
# =========================================================

USE_MAX_SIP = True

MAX_SIP = 50000

# =========================================================
# VALUE AVERAGING (Adaptive SIP v1 & v2)
# =========================================================

# Expected monthly target growth per period (v1 linear path)
# Each month the portfolio target grows by BASE_SIP (fully linear).
# So after N months, target = N * BASE_SIP  (this is v1).

# v2 growth-adjusted target:
# Expected annual return for the growth path (used to compute
# future-value-of-annuity target).
VA_EXPECTED_ANNUAL_RETURN = 0.10      # 10% p.a.

# =========================================================
# MEAN REVERSION SIP
# =========================================================

# Moving average window (in months, applied on first-trading-day series)
MR_MA_WINDOW = 12

# Sensitivity: how much to scale SIP per 1% deviation from MA.
# investment = BASE_SIP * (1 + MR_SENSITIVITY * (ma - price)/ma)
MR_SENSITIVITY = 1.0

# =========================================================
# LUMP SUM
# =========================================================

# Lump sum amount. If None, an amount equal to (BASE_SIP * number_of_periods)
# is used at the start so total invested is comparable to SIP.
LUMP_SUM_AMOUNT = None   # None = auto (n_periods * BASE_SIP)

# =========================================================
# REPORT SETTINGS
# =========================================================

SAVE_TRANSACTION_REPORT = True

SAVE_SUMMARY_REPORT = True

EXPORT_EXCEL = True

EXPORT_CSV = True

# =========================================================
# VALIDATION
# =========================================================

ENABLE_VALIDATOR = True

# =========================================================
# FUTURE SETTINGS (Reserved)
# =========================================================

ENABLE_BENCHMARK = False

BENCHMARK = "SPY"

ENABLE_TRANSACTION_COST = False

BROKERAGE = 0

STT = 0

SLIPPAGE = 0

# =========================================================
# LOGGING
# =========================================================

ENABLE_LOGGING = True

LOG_LEVEL = "INFO"

# =========================================================
# VERSION
# =========================================================

VERSION = "1.1"