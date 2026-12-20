"""Baseline supervisionado (scikit-learn) para o dataset sintético Impacto Bets.

Nota metodológica (Integridade Epistêmica):
Os dados de `clientes_risco_apostas.csv` são gerados por regra fixa em
`gerador_dados.py`: clientes com comprometimento de renda > 15% recebem
probabilidade de inadimplência de 0,75; os demais, 0,10. Portanto, este
script NÃO comprova causalidade nem performance de crédito no mundo real.
Ele serve como baseline técnico auditável comparado ao teto teórico de Bayes
(o classificador oráculo que conhece a regra exata do gerador).
"""

from pathlib import Path
import json

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score,
    brier_score_loss,
    confusion_matrix,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

DATA_PATH = Path(__file__).parent / "clientes_risco_apostas.csv"
FEATURES = ["Idade", "Renda_Mensal", "Gasto_Mensal_Bets", "Comprometimento_Renda_%"]
TARGET = "Inadimplente"
SEED = 42


def evaluate_predictions(name: str, y_true: np.ndarray, y_prob: np.ndarray, threshold: float = 0.5) -> dict:
    y_pred = (y_prob >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()
    return {
        "model": name,
        "roc_auc": round(float(roc_auc_score(y_true, y_prob)), 4),
        "pr_auc": round(float(average_precision_score(y_true, y_prob)), 4),
        "brier_score": round(float(brier_score_loss(y_true, y_prob)), 4),
        "confusion_matrix": {"tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp)},
        "accuracy": round(float((tn + tp) / len(y_true)), 4),
    }


def main() -> None:
    df = pd.read_csv(DATA_PATH, sep=";", decimal=",")
    X = df[FEATURES]
    y = (df[TARGET].str.strip().str.lower() == "sim").astype(int).to_numpy()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=SEED, stratify=y
    )

    models = {
        "logistic_regression": Pipeline(
            [
                ("scaler", StandardScaler()),
                ("clf", LogisticRegression(random_state=SEED, max_iter=1000)),
            ]
        ),
        "random_forest": RandomForestClassifier(
            n_estimators=200,
            max_depth=6,
            random_state=SEED,
            n_jobs=-1,
        ),
    }

    results = []
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_prob = model.predict_proba(X_test)[:, 1]
        results.append(evaluate_predictions(name, y_test, y_prob))

    # Teto teórico de Bayes calculado a partir da regra real do gerador sintético:
    # (gasto / renda > 0.15) -> P(default)=0.75, senão P(default)=0.10.
    ratio_test = (X_test["Gasto_Mensal_Bets"] / X_test["Renda_Mensal"]).to_numpy()
    bayes_prob = np.where(ratio_test > 0.15, 0.75, 0.10)
    results.append(evaluate_predictions("bayes_oracle_ceiling", y_test, bayes_prob))

    output = {
        "dataset": {
            "rows_total": int(len(df)),
            "train_rows": int(len(X_train)),
            "test_rows": int(len(X_test)),
            "positive_rate_total": round(float(y.mean()), 4),
            "positive_rate_test": round(float(y_test.mean()), 4),
            "seed": SEED,
            "features": FEATURES,
        },
        "disclaimer": (
            "Dados 100% sintéticos gerados por regra determinística (limite de 15%). "
            "Métricas refletem apenas aderência ao gerador, não validade preditiva real."
        ),
        "results": results,
    }

    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
