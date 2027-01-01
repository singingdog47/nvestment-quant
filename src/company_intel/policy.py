from __future__ import annotations
from pathlib import Path
import yaml

def _label(regime):
    if not isinstance(regime,dict): return "unknown"
    for k in ("regime","label","state","market_regime","regime_label"):
        v=regime.get(k)
        if isinstance(v,str) and v.strip(): return v.strip().lower()
    return "unknown"

def build_policy_guardrails(regime, quality):
    cfg=yaml.safe_load(Path("config/policy_v1_6.yml").read_text(encoding="utf-8"))
    label=_label(regime)
    quality_ok = bool(quality.get("actionable", False))
    return {
      "policy_revision": cfg["policy_revision"],
      "regime_label": label,
      "absolute_defense_cash_jpy": cfg["absolute_defense_cash_jpy"],
      "decision_gate": "OPEN_FOR_ANALYSIS" if quality_ok else "PARTIAL_EVIDENCE_REVIEW",
      "analysis_allowed": True,
      "evidence_complete": quality_ok,
      "execution_authorized": False,
      "note": "Analyze supported evidence; withhold unsupported conclusions. Buy and sell independently. No automatic orders."
    }
