"""Analytic Hierarchy Process utilities.

The implementation follows the standard Saaty workflow used in the report:
pairwise comparison matrix, priority vector, lambda max, CI and CR.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


RI_BY_SIZE = {
    1: 0.00,
    2: 0.00,
    3: 0.58,
    4: 0.90,
    5: 1.12,
    6: 1.24,
    7: 1.32,
    8: 1.40,
    9: 1.45,
    10: 1.49,
}


@dataclass(frozen=True)
class AHPResult:
    weights: np.ndarray
    lambda_max: float
    ci: float
    cr: float
    is_consistent: bool


def _validate_pairwise_matrix(matrix: np.ndarray) -> np.ndarray:
    matrix = np.asarray(matrix, dtype=float)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("La matrice AHP doit etre carree.")
    if np.any(matrix <= 0):
        raise ValueError("Toutes les valeurs AHP doivent etre strictement positives.")
    if not np.allclose(matrix * matrix.T, np.ones_like(matrix), atol=1e-4):
        raise ValueError("La matrice AHP doit etre reciproque: a_ij = 1 / a_ji.")
    return matrix


def consistency_ratio(matrix: np.ndarray, weights: np.ndarray) -> tuple[float, float, float]:
    """Return lambda_max, CI and CR for a pairwise comparison matrix."""

    matrix = _validate_pairwise_matrix(matrix)
    weights = np.asarray(weights, dtype=float)
    n = matrix.shape[0]
    if n <= 2:
        return float(n), 0.0, 0.0

    weighted_sum = matrix @ weights
    lambda_max = float(np.mean(weighted_sum / weights))
    ci = (lambda_max - n) / (n - 1)
    ri = RI_BY_SIZE.get(n)
    if ri is None:
        raise ValueError("RI non defini pour plus de 10 criteres.")
    cr = ci / ri if ri else 0.0
    return lambda_max, float(ci), float(cr)


def ahp_from_pairwise(matrix: np.ndarray) -> AHPResult:
    """Compute AHP weights using column normalization and row averages."""

    matrix = _validate_pairwise_matrix(matrix)
    column_sums = matrix.sum(axis=0)
    normalized = matrix / column_sums
    weights = normalized.mean(axis=1)
    weights = weights / weights.sum()
    lambda_max, ci, cr = consistency_ratio(matrix, weights)
    return AHPResult(
        weights=weights,
        lambda_max=lambda_max,
        ci=ci,
        cr=cr,
        is_consistent=cr <= 0.10,
    )
