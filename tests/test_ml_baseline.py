import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_ml_baseline_runs_and_reports_oracle():
    result = subprocess.run(
        [sys.executable, str(ROOT / "ml_baseline.py")],
        capture_output=True,
        text=True,
        check=True,
    )
    payload = json.loads(result.stdout)
    assert payload["dataset"]["rows_total"] == 5000
    assert payload["dataset"]["test_rows"] == 1000
    names = {item["model"] for item in payload["results"]}
    assert names == {"logistic_regression", "random_forest", "bayes_oracle_ceiling"}
    for item in payload["results"]:
        assert 0.0 <= item["roc_auc"] <= 1.0
        assert 0.0 <= item["brier_score"] <= 1.0
