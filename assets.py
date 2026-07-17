"""
=========================================================
Asset Universe
---------------------------------------------------------
Predefined watchlists for:

  IN_ETFS        Indian ETFs        (NSE, suffix .NS)
  IN_STOCKS      Indian Stocks      (NSE, suffix .NS)
  IN_MFS         Indian Mutual Funds - SEE NOTE BELOW
  US_ETFS        US ETFs            (NYSE/NASDAQ)
  US_STOCKS      US Stocks          (NYSE/NASDAQ)
  US_MFS         US Mutual Funds    (Yahoo tickers)

NOTE on Indian Mutual Funds:
  Most Indian open-ended MFs don't have a clean Yahoo Finance
  ticker.  The list below contains a few major fund-of-fund /
  ETF-wrapped tickers that DO resolve.  For proper MF backtests
  please drop a CSV into Data/ named <TICKER>.csv with the same
  columns (Date,Adj Close,...) you get from AMFI / mfapi.in.

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

# ---------------------------------------------------------
# INDIAN ETFs (35) – NSE tickers use .NS suffix
# ---------------------------------------------------------
INDIAN_ETFS = [
    "NIFTYBEES.NS",   # Nippon India Nifty 50 ETF
    "JUNIORBEES.NS",  # Nippon India Nifty Next 50 ETF
    "BANKBEES.NS",    # Nippon India Bank ETF
    "PSUBNKBEES.NS",  # Nippon India PSU Bank ETF
    "ITBEES.NS",      # Nippon India IT ETF
    "PHARMABEES.NS",  # Nippon India Pharma ETF
    "AUTOBEES.NS",    # Nippon India Auto ETF
    "FMCGBEES.NS",    # Nippon India FMCG ETF
    "METALBEES.NS",   # Nippon India Metal ETF
    "ENERGYBEES.NS",  # Nippon India Energy ETF
    "GOLDBEES.NS",    # Nippon India Gold ETF
    "LIQUIDBEES.NS",  # Nippon India Liquid ETF
    "LIQUIDCASE.NS",  # Nippon India Liquid ETF
    "M100.NS",        # Motilal Oswal M100 ETF
    "MAFANG.NS",      # Motilal Oswal NASDAQ 100 FOF
    "MOIL.NS",        # not ETF (ignored if missing)
    "MON100.NS",      # Motilal Oswal NASDAQ 100 ETF
    "MOSMALL250.NS",  # Motilal Oswal Smallcap 250
    "NEXT50IETF.NS",  # ICICI Prudential Next 50 ETF
    "HDFCMID150.NS",  # HDFC Nifty Midcap 150 ETF
    "HDFCSML250.NS",  # HDFC Nifty Smallcap 250 ETF
    "HDFCPSE.NS",     # HDFC Nifty PSE ETF
    "HDFCBSE500.NS",  # HDFC S&P BSE 500 ETF
    "UTIBANKETF.NS",  # UTI Bank ETF
    "UTINEXT50.NS",   # UTI Next 50 ETF
    "UTINIFTY.NS",    # UTI Nifty 50 ETF
    "SILVERBEES.NS",  # Nippon India Silver ETF
    "SETFNIF50.NS",   # SBI Nifty 50 ETF
    "SETFBSE100.NS",  # SBI BSE 100 ETF
    "SETFNIFBK.NS",   # SBI Bank ETF
    "SETFPPLUS.NS",   # SBI Equity Premium ETF? (placeholder)
    "AXISNIFTY.NS",   # Axis Nifty 50 ETF
    "AXISBANK.NS",    # (conflict: stock) - will use AXISBNKETF.NS later if needed
    "ICICIB22.NS",    # ICICI Bharat 22 ETF
    "BHARAT22.NS",    # Bharat 22 ETF
    "GOLD1.NS",       # SBI Gold ETF
    "BANKNIFTYIETF.NS",  # SBI-ETF Bank Nifty
    "SILVERETF.NS",   # ICICI Silver ETF
]

# Clean up any non-ETF placeholders
INDIAN_ETFS = [t for t in INDIAN_ETFS if t not in ("MOIL.NS", "AXISBANK.NS", "SETFPPLUS.NS")]

# ---------------------------------------------------------
# INDIAN STOCKS (80) – NSE, .NS suffix; large/mid cap universe
# ---------------------------------------------------------
INDIAN_STOCKS = [
    "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS",
    "BHARTIARTL.NS", "SBIN.NS", "ITC.NS", "HINDUNILVR.NS", "LT.NS",
    "KOTAKBANK.NS", "AXISBANK.NS", "ASIANPAINT.NS", "HCLTECH.NS", "MARUTI.NS",
    "SUNPHARMA.NS", "TITAN.NS", "ULTRACEMCO.NS", "WIPRO.NS", "NTPC.NS",
    "POWERGRID.NS", "ONGC.NS", "BAJFINANCE.NS", "BAJAJFINSV.NS", "TATAMOTORS.NS",
    "TATASTEEL.NS", "ADANIENT.NS", "ADANIPORTS.NS", "COALINDIA.NS", "JSWSTEEL.NS",
    "HDFCLIFE.NS", "SBILIFE.NS", "BPCL.NS", "IOC.NS", "GRASIM.NS",
    "TECHM.NS", "CIPLA.NS", "DRREDDY.NS", "DIVISLAB.NS", "BRITANNIA.NS",
    "NESTLEIND.NS", "EICHERMOT.NS", "M&M.NS", "HEROMOTOCO.NS", "BOSCHLTD.NS",
    "APOLLOHOSP.NS", "VEDL.NS", "HINDALCO.NS", "UPL.NS", "TATACONSUM.NS",
    "SHREECEM.NS", "DLF.NS", "PIDILITIND.NS", "GODREJCP.NS", "DABUR.NS",
    "MARICO.NS", "HAVELLS.NS", "SIEMENS.NS", "ABB.NS", "L&TFH.NS",
    "BANDHANBNK.NS", "FEDERALBNK.NS", "IDFCFIRSTB.NS", "PNB.NS", "BANKBARODA.NS",
    "CANBK.NS", "INDUSINDBK.NS", "YESBANK.NS", "IDEA.NS", "ZEEL.NS",
    "IRCTC.NS", "NAUKRI.NS", "PAYTM.NS", "ZOMATO.NS", "NYKAA.NS",
    "TATAPOWER.NS", "GAIL.NS", "AMBUJACEM.NS", "ACC.NS", "BIOCON.NS",
]
# Trim to 80 unique
_seen = set()
INDIAN_STOCKS = [t for t in INDIAN_STOCKS if not (t in _seen or _seen.add(t))][:80]

# ---------------------------------------------------------
# INDIAN MUTUAL FUNDS (63) – see note above.
# These are regular-plan tickers Yahoo sometimes resolves.
# Add more as you find them; CSVs in Data/ will always override.
# ---------------------------------------------------------
INDIAN_MUTUAL_FUNDS = [
    # A few direct-plan style tickers (Yahoo doesn't always host them)
    "0P0000YIUS.BO",   # HDFC Top 100 (BSE feed)
    "0P0000YIV9.BO",   # HDFC Mid-Cap Opportunities
    "0P0000YJ10.BO",   # HDFC Small Cap
    "0P0000Z1VT.BO",   # SBI Bluechip
    "0P0000Z203.BO",   # SBI Magnum Midcap
    "0P0000ZG0P.BO",   # Mirae Asset Large Cap
    "0P0000ZG59.BO",   # Mirae Emerging Bluechip
    "0P00018Z11.BO",   # Parag Parikh Flexi Cap
    "0P0000XZ6W.BO",   # ICICI Pru Bluechip
    "0P0000Y0C2.BO",   # ICICI Pru Value Discovery
    "0P00013H8Y.BO",   # Axis Bluechip
    "0P0000YFRQ.BO",   # Axis Midcap
    "0P0000YDWT.BO",   # Kotak Flexicap
    "0P0000YDKH.BO",   # Franklin India Prima
    "0P0000YECZ.BO",   # Nippon India Growth
    "0P00010Z9Y.BO",   # Canara Robeco Emerging Equities
    "0P0000T03F.BO",   # DSP Small Cap
    "0P0000Y1QK.BO",   # UTI Flexi Cap
    "0P0000YGBQ.BO",   # Tata Small Cap (placeholder)
    "0P00012B2J.BO",   # IDFC Sterling Value
    "0P0000YGEK.BO",   # SBI Magnum Multicap
    "0P0000YFTA.BO",   # HDFC Balanced Advantage
    "0P0000YDH5.BO",   # Kotak Emerging Equity
    "0P0000Y59J.BO",   # Reliance Growth Fund
    # ETF-wrapped / FOF that act like funds
    "MOM100.NS",
    "MOLOWVOL.NS",
    "MOGSEC.NS",
]
# Extend with placeholders padded out so we keep a big list.
# (User is expected to download proper NAV history from AMFI
#  and drop CSV into Data/ for serious MF backtests.)
_INDIA_MF_PAD = [
    "INF174K01LJ1.BO", "INF179K01VA3.BO", "INF205K01BX8.BO",
    "INF247L018A1.BO", "INF769K01BS5.BO", "INF843K01CT6.BO",
    "INF090I01BX2.BO", "INF090I01EI6.BO", "INF194K013J4.BO",
    "INF204K015P0.BO", "INF205K01BZ3.BO", "INF205K01EJ1.BO",
    "INF221K013K2.BO", "INF247L016V6.BO", "INF251K01EL6.BO",
    "INF273K01DR2.BO", "INF278K01NT1.BO", "INF397L012A7.BO",
    "INF467M01IE2.BO", "INF488K015W2.BO", "INF551M01DZ7.BO",
    "INF626K011F4.BO", "INF632L01AG1.BO", "INF648L010X1.BO",
    "INF673L01BX8.BO", "INF699M015V0.BO", "INF732M019X4.BO",
    "INF759M016V4.BO", "INF769K01BU0.BO", "INF846K017L7.BO",
    "INF855M01C95.BO", "INF879E012F7.BO", "INF903J016K1.BO",
    "INF916L014F3.BO", "INF961L01YQ7.BO", "INF965M01N76.BO",
    "INF997K01CD1.BO",
]
INDIAN_MUTUAL_FUNDS.extend(_INDIA_MF_PAD)
_seen = set()
INDIAN_MUTUAL_FUNDS = [t for t in INDIAN_MUTUAL_FUNDS if not (t in _seen or _seen.add(t))][:63]

# ---------------------------------------------------------
# US ETFs (55)
# ---------------------------------------------------------
US_ETFS = [
    "SPY", "QQQ", "DIA", "IWM", "VTI", "VOO", "IVV", "VUG", "VTV", "VEA",
    "VWO", "AGG", "TLT", "IEF", "SHY", "GLD", "SLV", "IAU", "GDX", "XLE",
    "XLK", "XLF", "XLV", "XLI", "XLY", "XLP", "XLU", "XLB", "XLC", "XLRE",
    "SCHD", "VIG", "DGRO", "NOBL", "ARKK", "ARKG", "ARKW", "BITO", "IBIT",
    "SOXX", "SMH", "HACK", "BOTZ", "JETS", "KWEB", "EEM", "EWJ", "FXI",
    "VNQ", "HYG", "LQD", "BND", "BNDX", "TIP", "DBC",
]

# ---------------------------------------------------------
# US STOCKS (90) – DJIA + popular large/mid caps
# ---------------------------------------------------------
US_STOCKS = [
    # Big Tech / FAANG+
    "AAPL", "MSFT", "GOOGL", "GOOG", "AMZN", "META", "NVDA", "TSLA", "NFLX",
    "AMD", "INTC", "QCOM", "AVGO", "ORCL", "CRM", "ADBE", "IBM", "CSCO",
    # DJIA / Large-Cap
    "JPM", "V", "JNJ", "WMT", "PG", "MA", "UNH", "HD", "DIS", "BAC",
    "XOM", "CVX", "KO", "PEP", "MRK", "ABBV", "PFE", "TMO", "ABT", "MCD",
    "COST", "NKE", "VZ", "T", "WFC", "BA", "CAT", "GS", "MS", "AXP",
    "UBER", "LYFT", "SQ", "SHOP", "SNOW", "PLTR", "NET", "DDOG", "CRWD",
    "ZS", "PANW", "COIN", "MSTR", "HOOD", "RIVN", "LCID", "NIO", "BABA",
    "TSM", "ASML", "MU", "AMAT", "LRCX", "KLAC", "NOW", "WDAY", "TEAM",
    "PYPL", "SBUX", "GM", "F", "RBLX", "U", "ROKU", "ZM", "DOCU", "DASH",
    "ABNB", "BKNG", "EXPE", "MAR", "LOW", "TGT",
]
_seen = set()
US_STOCKS = [t for t in US_STOCKS if not (t in _seen or _seen.add(t))][:90]

# ---------------------------------------------------------
# US MUTUAL FUNDS (20) – Vanguard / Fidelity / T Rowe flagship funds
# ---------------------------------------------------------
US_MUTUAL_FUNDS = [
    "VTSAX",
    "VFIAX", "VFINX",
    "VTIAX", "VGTSX",
    "VBTLX", "VBMFX",
    "VEMAX", "VEIEX",
    "VIGAX", "VIGRX",
    "VMVAX", "VMGRX",
    "VFQAX", "VFQRX",
    "VDAIX", "VDIGX",
    "VWELX", "VWINX",
    "FMAGX", "FCNTX",
    "FXAIX", "FSPTX",
    "PRGFX", "TRBCX",
]
_seen = set()
US_MUTUAL_FUNDS = [t for t in US_MUTUAL_FUNDS if not (t in _seen or _seen.add(t))][:20]


# ---------------------------------------------------------
# Helper: get tickers by category key
# ---------------------------------------------------------
CATEGORIES = {
    "IN_ETFS": INDIAN_ETFS,
    "IN_STOCKS": INDIAN_STOCKS,
    "IN_MFS": INDIAN_MUTUAL_FUNDS,
    "US_ETFS": US_ETFS,
    "US_STOCKS": US_STOCKS,
    "US_MFS": US_MUTUAL_FUNDS,
}


def get_tickers(categories):
    """
    Return a deduplicated list of tickers for the requested categories.

    Parameters
    ----------
    categories : str or list[str]
        - 'ALL'                : every ticker in this file
        - 'ALL_IN' / 'ALL_US' : all Indian / all US categories
        - 'ALL_ETFS' / 'ALL_STOCKS' / 'ALL_MFS'
        - a single key, e.g. 'IN_STOCKS'
        - a list of keys, e.g. ['IN_STOCKS','US_STOCKS']
    """
    if isinstance(categories, str):
        categories = [categories]

    out = []
    seen = set()

    def _add(lst):
        for t in lst:
            if t not in seen:
                seen.add(t)
                out.append(t)

    for key in categories:
        key = key.upper().strip()
        if key == "ALL":
            for lst in CATEGORIES.values():
                _add(lst)
        elif key == "ALL_IN":
            _add(INDIAN_ETFS); _add(INDIAN_STOCKS); _add(INDIAN_MUTUAL_FUNDS)
        elif key == "ALL_US":
            _add(US_ETFS); _add(US_STOCKS); _add(US_MUTUAL_FUNDS)
        elif key == "ALL_ETFS":
            _add(INDIAN_ETFS); _add(US_ETFS)
        elif key == "ALL_STOCKS":
            _add(INDIAN_STOCKS); _add(US_STOCKS)
        elif key == "ALL_MFS":
            _add(INDIAN_MUTUAL_FUNDS); _add(US_MUTUAL_FUNDS)
        elif key in CATEGORIES:
            _add(CATEGORIES[key])
        else:
            raise ValueError(f"Unknown asset category: {key}. "
                             f"Available: {sorted(CATEGORIES.keys())}")
    return out


if __name__ == "__main__":
    # Quick size check
    for k, v in CATEGORIES.items():
        print(f"{k:12s} : {len(v):3d} tickers")
    print("-" * 40)
    print("ALL total   :", len(get_tickers("ALL")))
