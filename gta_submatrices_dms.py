"""
SCRIPT 1 of 2 — Normalized DMS calculation for each dimension (sub-matrices)
============================================================================
This script is independent from Script 2 (6x6 main matrix).

WHAT IT DOES:
  For each of the 6 dimensions (A1...A6), it computes the permanent of the
  respective sub-matrix (3x3 or 4x4) and normalizes it to a 1-9 scale,
  using the min-max method from Mohanta & Mahanty (2024).

HOW TO USE THE RESULT:
  Run this script and note the 6 values in the "DMS (1-9)" column printed
  at the end. These values must be manually copied into the diagonal of
  the main matrix in Script 2 (gta_main_matrix.py).

Min-max normalization (Mohanta & Mahanty, 2024)
Real collection scale: 0 to 9
----------------------------------------------------------
Requires: sympy, numpy  (pip install sympy numpy)
"""

from sympy import Matrix
import numpy as np


def permanent(matrix):
    return float(Matrix(matrix).per())


def per_with_fixed_diagonal(matrix, diag_value):
    M = np.array(matrix, dtype=float).copy()
    np.fill_diagonal(M, diag_value)
    return permanent(M.tolist())


def normalize(matrix, scale_min=0, scale_max=9, target_min=1, target_max=9):
    per_real = permanent(matrix)
    per_min = per_with_fixed_diagonal(matrix, scale_min)
    per_max = per_with_fixed_diagonal(matrix, scale_max)

    pct_readiness = (per_real - per_min) / (per_max - per_min) * 100
    normalized_dms = target_min + (per_real - per_min) / (per_max - per_min) * (target_max - target_min)

    return per_real, per_min, per_max, pct_readiness, normalized_dms


# ----------------------------------------------------------------
# Sub-matrices (dimensions A1 to A6)
# ----------------------------------------------------------------
sub_matrices = {
    'A1 (Technology)': [[7.00, 8.0, 8.0], [8.0, 7.00, 7.0], [5.0, 7.0, 6.32]],
    'A2 (Management)': [[6.48, 8.0, 8.0], [7.0, 5.92, 7.0], [7.0, 7.0, 7.00]],
    'A3 (People)': [[4.24, 9.0, 9.0, 8.0], [8.0, 5.48, 8.0, 8.0],
                     [5.0, 7.0, 6.32, 8.0], [9.0, 8.0, 5.0, 4.47]],
    'A4 (Innovation)': [[6.00, 9.0, 9.0, 8.0], [9.0, 4.24, 9.0, 8.0],
                         [8.0, 8.0, 4.24, 8.0], [8.0, 8.0, 8.0, 4.90]],
    'A5 (Collaboration)': [[5.92, 9.0, 9.0], [9.0, 3.87, 9.0], [9.0, 9.0, 5.92]],
    'A6 (Sustainability)': [[5.92, 8.0, 8.0], [8.0, 5.48, 8.0], [8.0, 8.0, 3.16]],
}

print(f"{'Dimension':22}{'Per_real':>14}{'Per_min(0)':>14}{'Per_max(9)':>14}"
      f"{'% Readiness':>14}{'DMS (1-9)':>13}")

macro_diagonal = {}
for name, M in sub_matrices.items():
    per_real, per_min, per_max, pct, dms = normalize(M)
    macro_diagonal[name] = dms
    print(f"{name:22}{per_real:14.2f}{per_min:14.2f}{per_max:14.2f}"
          f"{pct:14.2f}{dms:13.4f}")
