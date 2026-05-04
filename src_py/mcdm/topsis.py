"""TOPSIS implementation for crisp IoT technology data."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class TOPSISResult:
    normalized_matrix: pd.DataFrame
    weighted_matrix: pd.DataFrame
    ideal_positive: pd.Series
    ideal_negative: pd.Series
    distances_positive: pd.Series
    distances_negative: pd.Series
    ranking: pd.DataFrame


def topsis(
    decision_matrix: pd.DataFrame,
    weights: np.ndarray,
    criteria_types: dict[str, str],
) -> TOPSISResult:
    """Rank alternatives with TOPSIS.

    criteria_types values must be "benefit" for max criteria or "cost" for min
    criteria. The final score is the closeness coefficient:
    S- / (S+ + S-).
    """

    if decision_matrix.empty:
        raise ValueError("La matrice de decision est vide.")

    matrix = decision_matrix.astype(float)
    weights = np.asarray(weights, dtype=float)
    if len(weights) != matrix.shape[1]:
        raise ValueError("Le nombre de poids doit correspondre au nombre de criteres.")
    if np.any(weights < 0) or np.isclose(weights.sum(), 0):
        raise ValueError("Les poids doivent etre positifs et non tous nuls.")
    weights = weights / weights.sum()

    denominator = np.sqrt((matrix**2).sum(axis=0)).replace(0, np.nan)
    normalized = matrix / denominator
    if normalized.isna().any().any():
        raise ValueError("Un critere contient uniquement des zeros.")

    weighted = normalized * weights
    ideal_positive = {}
    ideal_negative = {}
    for criterion in matrix.columns:
        kind = criteria_types.get(criterion, "benefit")
        if kind == "benefit":
            ideal_positive[criterion] = weighted[criterion].max()
            ideal_negative[criterion] = weighted[criterion].min()
        elif kind == "cost":
            ideal_positive[criterion] = weighted[criterion].min()
            ideal_negative[criterion] = weighted[criterion].max()
        else:
            raise ValueError(f"Type de critere inconnu pour {criterion}: {kind}")

    ideal_positive = pd.Series(ideal_positive)
    ideal_negative = pd.Series(ideal_negative)
    d_positive = np.sqrt(((weighted - ideal_positive) ** 2).sum(axis=1))
    d_negative = np.sqrt(((weighted - ideal_negative) ** 2).sum(axis=1))
    closeness = d_negative / (d_positive + d_negative)

    ranking = pd.DataFrame(
        {
            "Score TOPSIS": closeness,
            "Distance ideale +": d_positive,
            "Distance ideale -": d_negative,
        }
    )
    ranking["Rang"] = ranking["Score TOPSIS"].rank(ascending=False, method="dense").astype(int)
    ranking = ranking.sort_values(["Rang", "Score TOPSIS"], ascending=[True, False])

    return TOPSISResult(
        normalized_matrix=normalized,
        weighted_matrix=weighted,
        ideal_positive=ideal_positive,
        ideal_negative=ideal_negative,
        distances_positive=d_positive,
        distances_negative=d_negative,
        ranking=ranking,
    )
