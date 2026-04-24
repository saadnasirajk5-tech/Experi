"""
RAP BATTLE AI - Agents Package
=============================
AI Agents for rap generation and fact-checking.
"""

from rap_battle_ai.agents.rapper import (
    RapperAgent,
    Verse,
    FlowPattern,
    AdLib,
    BattleOptimizer,
    create_rapper
)

from rap_battle_ai.agents.fact_checker import (
    FactChecker,
    Claim,
    get_fact_checker
)

__all__ = [
    "RapperAgent",
    "Verse", 
    "FlowPattern",
    "AdLib",
    "BattleOptimizer",
    "create_rapper",
    "FactChecker",
    "Claim",
    "get_fact_checker"
]