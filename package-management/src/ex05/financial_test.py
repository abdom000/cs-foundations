#!/usr/bin/env python3
import sys
from pathlib import Path
import importlib.util
import pytest

def _load_financial_module():
    root = Path(__file__).resolve().parents[1]  # src/
    candidates = [
        root / "ex04" / "financial.py",
        root / "ex03" / "financial.py",
    ]
    for path in candidates:
        if path.exists():
            spec = importlib.util.spec_from_file_location("financial_mod", str(path))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)  # type: ignore
            return mod
    raise RuntimeError("financial.py not found in ex04/ or ex03/")

@pytest.fixture(scope="module")
def financial():
    return _load_financial_module()

@pytest.fixture
def sample_html():
    return """
    <html><body>
      <div data-test="fin-table">
        <table>
          <tr>
            <td>Total Revenue</td>
            <td>134,249,000</td>
            <td>125,843,000</td>
            <td>110,360,000</td>
            <td>89,950,000</td>
            <td>85,320,000</td>
          </tr>
        </table>
      </div>
    </body></html>
    """

def test_financial_row_returns_expected_tuple(financial, monkeypatch, sample_html):
    monkeypatch.setattr(financial.time, "sleep", lambda s: None)
    monkeypatch.setattr(financial, "_fetch_financial_page", lambda s, t: sample_html)
    out = financial.financial_row("MSFT", "Total Revenue")
    assert out == (
        "Total Revenue",
        "134,249,000",
        "125,843,000",
        "110,360,000",
        "89,950,000",
        "85,320,000",
    )

def test_financial_row_type_is_tuple(financial, monkeypatch, sample_html):
    monkeypatch.setattr(financial.time, "sleep", lambda s: None)
    monkeypatch.setattr(financial, "_fetch_financial_page", lambda s, t: sample_html)
    out = financial.financial_row("MSFT", "Total Revenue")
    assert isinstance(out, tuple)

def test_invalid_ticker_raises(financial, monkeypatch):
    monkeypatch.setattr(financial.time, "sleep", lambda s: None)
    def _boom(session, ticker):  # simulate 404 / blocked
        raise RuntimeError(f"Failed to fetch financial data for {ticker}. All URLs failed.")
    monkeypatch.setattr(financial, "_fetch_financial_page", _boom)
    with pytest.raises(RuntimeError):
        financial.financial_row("NOPE", "Total Revenue")

def test_field_not_found_raises(financial, monkeypatch):
    monkeypatch.setattr(financial.time, "sleep", lambda s: None)
    html = """
    <html><body>
      <div data-test="fin-table">
        <table>
          <tr><td>Gross Profit</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td></tr>
        </table>
      </div>
    </body></html>
    """
    monkeypatch.setattr(financial, "_fetch_financial_page", lambda s, t: html)
    with pytest.raises(RuntimeError):
        financial.financial_row("MSFT", "Total Revenue")
