# GTA Readiness Index — Permanent-Based Min-Max Normalization

This repository contains two independent Python scripts that implement a
**matrix permanent** based readiness assessment method, using the min-max
normalization approach described in **Mohanta & Mahanty (2024)**.

The method models a system as a set of interdependent dimensions
(e.g., Technology, Management, People, Innovation, Collaboration,
Sustainability). Each dimension is scored, in isolation, using expert
input on its internal sub-factors; the resulting scores are then combined
into a single 6x6 matrix to produce one final system-level readiness
index.

## How the method works

1. **Sub-matrices (per dimension):** Each dimension `A1...A6` is
   represented as a small square matrix (3x3 or 4x4), where entries are
   expert-elicited scores (0-9) capturing relationships between the
   dimension's internal sub-factors.
2. **Permanent calculation:** For each sub-matrix, is computed (via `sympy`).
3. **Min-max normalization:** The permanent is normalized against two
   theoretical bounds — the permanent of the same matrix with the
   diagonal set to `0` (worst case) and with the diagonal set to `9`
   (best case) — producing:
   - a **% readiness** (0-100%) for that dimension, and
   - a **DMS (Dimension Maturity Score)** rescaled to a 1-9 scale.
4. **Main matrix:** The six DMS values become the diagonal of a 6x6
   matrix. The off-diagonal entries are expert-elicited dependency
   weights between dimensions. The same permanent + min-max procedure is
   applied to this main matrix to produce the **final system readiness
   index** (1-9 scale) and overall **% readiness**.

## Files

| File | Description |
|---|---|
| `gta_submatrices_dms.py` | **Script 1** — computes the normalized DMS (1-9) for each of the 6 dimensions from their sub-matrices. |
| `gta_main_matrix.py` | **Script 2** — builds the 6x6 main matrix (DMS values on the diagonal + dependency weights off-diagonal) and computes the final system readiness index. |

The two scripts are **independent** of each other at runtime — Script 2
does **not** import or call Script 1. This is intentional: the DMS values
produced by Script 1 must be manually reviewed and pasted into the `A`
matrix diagonal in Script 2. This manual step is a deliberate checkpoint
so that intermediate results can be validated before they feed into the
final calculation.

## Requirements

```bash
pip install sympy numpy
```

## Usage

1. Run Script 1 and read off the six `DMS (1-9)` values:

   ```bash
   python3 gta_submatrices_dms.py
   ```

2. Copy those six values into the diagonal of matrix `A` in
   `gta_main_matrix.py` (they are already pre-filled with the current
   run's results — update them if you change any sub-matrix input).

3. Run Script 2 to get the final index:

   ```bash
   python3 gta_main_matrix.py
   ```

## Example output

```
Per_real(A)               = 162,808,499.50
Per_min(A)  (diagonal=0)  = 89,408,448.00
Per_max(A)  (diagonal=9)  = 264,057,408.00
System readiness %        = 42.03%
Final index (1-9 scale)   = 4.3622
```

## Reference

Mohanta, K. K., & Mahanty, B. (2024). *[Min-max permanent-based
normalization method for readiness assessment]*. Please replace this
placeholder with the exact citation (journal, volume, DOI) once
confirmed, before publishing.

## Notes

- All matrix values (0-9 scale) are assumed to come from expert
  elicitation; this repository only implements the calculation, not the
  data-collection process.
- If you update any sub-matrix in Script 1, remember to manually update
  the corresponding diagonal value in Script 2 — the update is **not**
  automatic.
