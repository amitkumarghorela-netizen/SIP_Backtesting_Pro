"""
=========================================================
Strategy Manager
---------------------------------------------------------
Loads the selected strategy from config.py

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

from config import ACTIVE_STRATEGY

from strategies.traditional_sip import TraditionalSIPStrategy
from strategies.lump_sum import LumpSumStrategy
from strategies.adaptive_sip_v1 import AdaptiveSIPV1Strategy
from strategies.adaptive_sip_v2 import AdaptiveSIPV2Strategy
from strategies.mean_reversion_sip import MeanReversionSIPStrategy

# Legacy strategies (kept for backwards compatibility)
from strategies.normal_sip import NormalSIPStrategy
from strategies.dynamic_drawdown import DynamicDrawdownStrategy
from strategies.adaptive_sip import AdaptiveSIPStrategy  # drawdown-based


class StrategyManager:
    """
    Strategy Loader
    """

    STRATEGIES = {

        # --- New UI strategies (per screenshot) ---
        "traditional_sip":    TraditionalSIPStrategy,
        "dca":                TraditionalSIPStrategy,   # alias
        "lump_sum":           LumpSumStrategy,
        "adaptive_sip_v1":    AdaptiveSIPV1Strategy,
        "adaptive_sip_v2":    AdaptiveSIPV2Strategy,
        "mean_reversion_sip": MeanReversionSIPStrategy,

        # --- Legacy aliases ---
        "normal_sip":             NormalSIPStrategy,        # same as traditional_sip
        "dynamic_drawdown":       DynamicDrawdownStrategy,
        "adaptive_sip":           AdaptiveSIPStrategy,      # bull/sideways/bear by drawdown
        "drawdown_adaptive_sip":  AdaptiveSIPStrategy,      # explicit alias
    }

    @classmethod
    def get_strategy(cls, portfolio):

        strategy_name = ACTIVE_STRATEGY.lower().strip()

        if strategy_name not in cls.STRATEGIES:
            available = ", ".join(sorted(cls.STRATEGIES.keys()))
            raise ValueError(
                f"""
Unknown Strategy : {ACTIVE_STRATEGY}

Available Strategies :

{available}
"""
            )

        return cls.STRATEGIES[strategy_name](portfolio)

    @classmethod
    def available_strategies(cls):
        return sorted(cls.STRATEGIES.keys())
