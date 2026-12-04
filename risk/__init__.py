# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""
Risk Module — Independent Pre-Execution Safety Layer.

Public API:
    - RiskGuard, RiskVerdict, Verdict, CircuitBreakerState (from risk.risk_guard)
"""

from risk.risk_guard import CircuitBreakerState, RiskGuard, RiskVerdict, Verdict

__all__ = [
    "RiskGuard",
    "RiskVerdict",
    "Verdict",
    "CircuitBreakerState",
]
