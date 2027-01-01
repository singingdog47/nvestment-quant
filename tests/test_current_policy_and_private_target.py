from types import SimpleNamespace
from unittest.mock import Mock
from src.company_intel.policy import build_policy_guardrails
from src import private_drive

def test_policy_no_blanket_block_or_allocation_constraints():
    p = build_policy_guardrails({"regime_label":"RISK_OFF"},{"actionable":False})
    assert p["decision_gate"] == "PARTIAL_EVIDENCE_REVIEW"
    assert p["analysis_allowed"] and not p["execution_authorized"]
    assert "cash_target_range" not in p and "max_single_stock_weight" not in p

def _fake(monkeypatch, *, permissions, duplicates=False):
    service=Mock()
    api=service.files.return_value
    api.list.return_value.execute.return_value={"files":[{"id":"a"}] + ([{"id":"b"}] if duplicates else [])}
    api.get.return_value.execute.return_value={
        "name":"investment_state_latest.json","parents":["folder"],"capabilities":{"canEdit":True},
        "permissions":permissions}
    monkeypatch.setattr(private_drive,"_service",lambda:service)
    monkeypatch.setattr(private_drive,"_folder_id",lambda:"folder")
    monkeypatch.setattr(private_drive,"_credentials",lambda:SimpleNamespace(service_account_email="svc@example.invalid"))
    return api

def test_private_target_must_be_unique_and_restricted(monkeypatch):
    import pytest
    allowed=[{"type":"user","role":"owner"},{"type":"user","role":"writer","emailAddress":"svc@example.invalid"}]
    api=_fake(monkeypatch,permissions=allowed)
    assert private_drive.verified_private_output_target("investment_state_latest.json") == "a"
    assert not api.create.called and not api.update.called
    _fake(monkeypatch,permissions=allowed,duplicates=True)
    with pytest.raises(ValueError):
        private_drive.verified_private_output_target("investment_state_latest.json")
    _fake(monkeypatch,permissions=allowed+[{"type":"anyone","role":"reader"}])
    with pytest.raises(ValueError):
        private_drive.verified_private_output_target("investment_state_latest.json")
