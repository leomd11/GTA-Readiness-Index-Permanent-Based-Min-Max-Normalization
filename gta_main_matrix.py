"""
SCRIPT 2 of 2 — Main Matrix (6x6) calculation and final index
============================================================================
This script is independent from Script 1 (sub-matrices).

WHAT IT DOES:
  Builds the 6x6 main matrix, where:
    - the DIAGONAL receives the normalized DMS values for each dimension
      (A1...A6), manually calculated in Script 1 (gta_submatrices_dms.py)
      and pasted below as fixed numbers;
    - the EDGES (off-diagonal) receive the dependency weights between
      dimensions, collected from experts.
  It then computes the real permanent, the min/max bounds, and the final
  system readiness index (normalized to a 1-9 scale).

IMPORTANT: if you recalculate Script 1 and the DMS values change, you must
manually update the diagonal values of matrix A below.

Min-max normalization (Mohanta & Mahanty, 2024)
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
# Main matrix A (6x6)
# Diagonal = normalized DMS for each dimension (already calculated in the previous step)
# Off-diagonal = dependency weights between dimensions (collected from experts)
# ----------------------------------------------------------------
A = [
    [6.0794, 9, 9, 9, 9, 7],
    [9, 5.8102, 9, 9, 7, 4],
    [5, 9, 4.4440, 9, 9, 9],
    [9, 9, 9, 4.1830, 9, 9],
    [9, 9, 9, 9, 4.8632, 9],
    [6, 7, 8, 9, 9, 4.3679],
]

per_real, per_min, per_max, pct, dms_final = normalize(A)

print(f"Per_real(A)               = {per_real:,.2f}")
print(f"Per_min(A)  (diagonal=0)  = {per_min:,.2f}")
print(f"Per_max(A)  (diagonal=9)  = {per_max:,.2f}")
print(f"System readiness %        = {pct:.2f}%")
print(f"Final index (1-9 scale)   = {dms_final:.4f}")
