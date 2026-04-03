"""
SCALING LAWS INTERVIEW - Simplified Version
============================================

This is a working scaling law fitting script based on real research code.

YOUR TASK (45 minutes):
1. Read and understand the code (15 min)
2. Run it on real data (10 min)
3. Answer design questions (20 min)

The script fits the Chinchilla scaling law to real benchmark data:
    L(N, D) = A·N^(-α) + B·D^(-β) + L₀

INPUT: CSV files from ~/Downloads/ScalingFilesMar28/
OUTPUT: Fitted parameters, cross-validation metrics

NOTE: Some sections are commented out to keep it focused.
"""

import numpy as np
import csv
import os
from scipy.optimize import curve_fit
from sklearn.model_selection import KFold

# =============================================================================
# CORE SCALING LAW FUNCTIONS
# =============================================================================

def scaling_law_2d(x, A, alpha, B, beta, L0):
    """
    Chinchilla 2D scaling law.

    Args:
        x: tuple of (N, D) arrays
        A, alpha: Model size scaling coefficients
        B, beta: Data size scaling coefficients
        L0: Irreducible loss

    Returns:
        Loss predictions
    """
    N, D = x
    return A * (N ** (-alpha)) + B * (D ** (-beta)) + L0


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def parse_size_to_float(label):
    """Convert '30M', '1.2B' to float."""
    label = str(label).upper()
    if 'B' in label:
        return float(label.replace('B', '').replace('_TOK', '')) * 1e9
    elif 'M' in label:
        return float(label.replace('M', '').replace('_TOK', '')) * 1e6
    elif 'K' in label:
        return float(label.replace('K', '').replace('_TOK', '')) * 1e3
    else:
        try:
            return float(label.replace('X', ''))
        except:
            return 0.0


def parse_params_from_filename(fname):
    """Extract model size from filename like 'aggregated_30m_k5.csv'."""
    base = fname.replace('aggregated_', '').replace('_k5.csv', '')
    base = base.replace('_seed43', '').replace('_seed44', '')
    return parse_size_to_float(base)


# =============================================================================
# DATA LOADING
# =============================================================================

def harvest_data(directory, target_metric='perplexity,none'):
    """
    Load all CSV files from directory and extract (N, D, Loss) data.

    Args:
        directory: Path to folder with aggregated_*.csv files
        target_metric: Metric to extract (e.g., 'perplexity,none', 'acc,none')

    Returns:
        Dictionary mapping task name to {'N': [], 'D': [], 'y': []}
    """
    obs = {}

    if not os.path.exists(directory):
        print(f"Error: Directory not found: {directory}")
        return obs

    csv_files = [f for f in os.listdir(directory) if f.endswith('.csv')]

    for fname in csv_files:
        # Extract model size from filename
        N = parse_params_from_filename(fname)
        if N == 0:
            continue

        filepath = os.path.join(directory, fname)

        with open(filepath, 'r') as f:
            for row in csv.DictReader(f):
                # Filter for target metric
                if row['metric_key'] != target_metric:
                    continue

                # Only use baseline (no retrieval)
                if row['variant'] != 'baseline':
                    continue

                task = row['task']

                # Initialize task if needed
                if task not in obs:
                    obs[task] = {'N': [], 'D': [], 'y': []}

                # Calculate D from model_scale (e.g., "5x" means D = N * 5)
                D = N * parse_size_to_float(row['model_scale'])
                y_val = float(row['metric_value'])

                # For accuracy, convert to error
                if 'acc' in target_metric:
                    y_val = 1.0 - y_val

                obs[task]['N'].append(N)
                obs[task]['D'].append(D)
                obs[task]['y'].append(y_val)

    return obs


# =============================================================================
# CROSS-VALIDATION
# =============================================================================

def run_with_cv(N, D, L, p0, bounds, n_folds=5):
    """
    K-Fold Cross-Validation.

    Returns:
        popt: Fitted parameters
        cv_mse: Cross-validation MSE
        cv_r2: Cross-validation R²
    """
    kf = KFold(n_splits=n_folds, shuffle=True, random_state=42)

    test_mses = []
    all_y_true, all_y_pred = [], []

    for train_idx, test_idx in kf.split(L):
        N_train, N_test = N[train_idx], N[test_idx]
        D_train, D_test = D[train_idx], D[test_idx]
        L_train, L_test = L[train_idx], L[test_idx]

        try:
            popt_fold, _ = curve_fit(
                scaling_law_2d,
                (N_train, D_train),
                L_train,
                p0=p0,
                bounds=bounds,
                maxfev=20000
            )

            L_pred = scaling_law_2d((N_test, D_test), *popt_fold)

            test_mses.append(np.mean((L_test - L_pred) ** 2))
            all_y_true.extend(L_test)
            all_y_pred.extend(L_pred)
        except:
            continue

    # Fit on full data
    popt_final, _ = curve_fit(
        scaling_law_2d,
        (N, D),
        L,
        p0=p0,
        bounds=bounds,
        maxfev=20000
    )

    # Compute metrics
    cv_mse = np.mean(test_mses) if test_mses else 0.0

    if len(all_y_true) > 0:
        all_y_true = np.array(all_y_true)
        all_y_pred = np.array(all_y_pred)
        ss_res = np.sum((all_y_true - all_y_pred) ** 2)
        ss_tot = np.sum((all_y_true - np.mean(all_y_true)) ** 2)
        cv_r2 = 1 - (ss_res / ss_tot) if ss_tot > 0 else 0.0
    else:
        cv_r2 = 0.0

    return popt_final, cv_mse, cv_r2


def run_with_lomo_cv(N, D, L, p0, bounds):
    """
    Leave-One-Model-Out Cross-Validation.
    Tests extrapolation to unseen model sizes.

    Returns:
        popt: Fitted parameters
        lomo_mse: LOMO MSE
        lomo_r2: LOMO R²
    """
    unique_N = np.unique(N)

    if len(unique_N) < 2:
        return p0, 0.0, 0.0

    test_mses = []
    all_y_true, all_y_pred = [], []

    for held_out_N in unique_N:
        train_mask = (N != held_out_N)
        test_mask = (N == held_out_N)

        if not np.any(train_mask) or not np.any(test_mask):
            continue

        N_train, N_test = N[train_mask], N[test_mask]
        D_train, D_test = D[train_mask], D[test_mask]
        L_train, L_test = L[train_mask], L[test_mask]

        try:
            popt_fold, _ = curve_fit(
                scaling_law_2d,
                (N_train, D_train),
                L_train,
                p0=p0,
                bounds=bounds,
                maxfev=20000
            )

            L_pred = scaling_law_2d((N_test, D_test), *popt_fold)

            test_mses.append(np.mean((L_test - L_pred) ** 2))
            all_y_true.extend(L_test)
            all_y_pred.extend(L_pred)
        except:
            continue

    # Fit on full data
    popt_final, _ = curve_fit(
        scaling_law_2d,
        (N, D),
        L,
        p0=p0,
        bounds=bounds,
        maxfev=20000
    )

    # Compute metrics
    lomo_mse = np.mean(test_mses) if test_mses else 0.0

    if len(all_y_true) > 0:
        all_y_true = np.array(all_y_true)
        all_y_pred = np.array(all_y_pred)
        ss_res = np.sum((all_y_true - all_y_pred) ** 2)
        ss_tot = np.sum((all_y_true - np.mean(all_y_true)) ** 2)
        lomo_r2 = 1 - (ss_res / ss_tot) if ss_tot > 0 else 0.0
    else:
        lomo_r2 = 0.0

    return popt_final, lomo_mse, lomo_r2


# =============================================================================
# MAIN FITTING FUNCTION
# =============================================================================

def run_traditional(task, data, metric_key):
    """
    Fit 2D scaling law to data.

    Args:
        task: Task name (for logging)
        data: Dict with keys 'N', 'D', 'y'
        metric_key: Metric being fitted

    Returns:
        popt: Fitted parameters [A, alpha, B, beta, L0]
        overall_are: Overall absolute relative error (%)
        cv_are: Cross-validation ARE
        lomo_are: Leave-one-model-out ARE
        cv_r2: CV R²
        lomo_r2: LOMO R²
    """
    N = np.array(data['N'])
    D = np.array(data['D'])
    y = np.array(data['y'])

    if len(N) < 10:
        print(f"Warning: Only {len(N)} data points for {task}")
        return None, 0, 0, 0, 0, 0

    # Initial guess and bounds
    avg_y = np.mean(y)
    min_y = np.min(y)

    # Data-driven L₀ bounds: prevent degenerate solutions
    L0_lower = max(0.5, min_y * 0.5)  # At least 50% below min observed
    L0_upper = avg_y * 1.5  # Up to 150% of average

    p0 = [avg_y * 0.1, 0.35, avg_y * 0.1, 0.3, min_y * 0.9]
    bounds = (
        [0, 0, 0, 0, L0_lower],
        [np.inf, 2.0, np.inf, 2.0, L0_upper]
    )

    # Fit with CV and LOMO
    popt, cv_mse, cv_r2 = run_with_cv(N, D, y, p0, bounds)
    popt_lomo, lomo_mse, lomo_r2 = run_with_lomo_cv(N, D, y, p0, bounds)

    # Overall ARE
    y_pred = scaling_law_2d((N, D), *popt)
    overall_are = np.mean(np.abs((y - y_pred) / y)) * 100

    # CV ARE (approximate from R²)
    cv_are = (1 - cv_r2) * 100 if cv_r2 > 0 else 100
    lomo_are = (1 - lomo_r2) * 100 if lomo_r2 > 0 else 100

    return popt, overall_are, cv_are, lomo_are, cv_r2, lomo_r2


# =============================================================================
# MAIN EXECUTION
# =============================================================================

def main():
    """Run fitting on all benchmarks."""

    print("\n" + "=" * 80)
    print("SCALING LAW FITTING - INTERVIEW VERSION")
    print("=" * 80)
    print("\nFitting: L(N, D) = A·N^(-α) + B·D^(-β) + L₀")
    print("\nMETRIC DEFINITIONS:")
    print("-" * 80)
    print("ARE (Absolute Relative Error):")
    print("  ARE = (1/n) Σ |y_true - y_pred| / y_true × 100%")
    print("  Measures average % error. ARE < 5% is excellent.\n")

    print("R² (Coefficient of Determination):")
    print("  R² = 1 - (SS_res / SS_tot)")
    print()
    print("  where:")
    print("    SS_res = Σ(y_true - y_pred)²  [Residual Sum of Squares]")
    print("           = Error LEFT OVER after fitting (unexplained variance)")
    print()
    print("    SS_tot = Σ(y_true - ȳ)²       [Total Sum of Squares]")
    print("           = Total variance in data (ȳ = mean of y)")
    print("           = Error if you just predicted the mean")
    print()
    print("  Interpretation:")
    print("    R² = 1.0   → Perfect fit (SS_res = 0, no errors)")
    print("    R² = 0.0   → Model no better than predicting mean")
    print("    R² < 0.0   → Model WORSE than mean (red flag!)")
    print("    R² = 0.95  → Model explains 95% of variance\n")

    print("CV (K-Fold Cross-Validation):")
    print("  Randomly splits data into K folds, trains on K-1, tests on 1.")
    print("  Tests INTERPOLATION quality (within observed distribution).\n")

    print("LOMO (Leave-One-Model-Out):")
    print("  Holds out all data from one model size N, trains on rest.")
    print("  Tests EXTRAPOLATION quality (to unseen model scales).")
    print("  Gap: |CV R² - LOMO R²| indicates universality breakdown.\n")
    print("=" * 80)
    print()

    # Load data - try local data/ folder first, then fallback to ~/Downloads
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(script_dir, "data")

    if not os.path.exists(data_dir):
        # Fallback to ~/Downloads/ScalingFilesMar28
        data_dir = os.path.expanduser("~/Downloads/ScalingFilesMar28")

    if not os.path.exists(data_dir):
        print(f"ERROR: Data directory not found!")
        print(f"  Looked in: {os.path.join(script_dir, 'data')}")
        print(f"  Also tried: ~/Downloads/ScalingFilesMar28")
        print("\nPlease ensure data files are in the 'data/' folder.")
        return

    print(f"Loading data from: {data_dir}")
    data = harvest_data(data_dir, target_metric='perplexity,none')

    if not data:
        print("No data loaded! Check the directory path.")
        return

    print(f"✓ Loaded {len(data)} benchmarks\n")

    # Print header
    print("=" * 80)
    print(f"{'BENCHMARK':<20} | {'Overall ARE':<11} | {'CV ARE':<8} | {'LOMO ARE':<9} | "
          f"{'CV R²':<8} | {'LOMO R²':<8}")
    print("-" * 80)

    results = {}
    failed = []

    # Fit each benchmark
    for task, entries in sorted(data.items()):
        try:
            popt, overall_are, cv_are, lomo_are, cv_r2, lomo_r2 = run_traditional(
                task, entries, 'perplexity,none'
            )

            if popt is None:
                print(f"{task:<20} | FAILED (insufficient data)")
                failed.append((task, "insufficient data"))
                continue

            A, alpha, B, beta, L0 = popt

            print(f"{task:<20} | {overall_are:<11.2f} | {cv_are:<8.2f} | {lomo_are:<9.2f} | "
                  f"{cv_r2:<8.4f} | {lomo_r2:<8.4f}")

            results[task] = {
                'popt': popt,
                'overall_are': overall_are,
                'cv_r2': cv_r2,
                'lomo_r2': lomo_r2,
                'cv_are': cv_are,
                'lomo_are': lomo_are
            }

        except Exception as e:
            error_msg = str(e).split(':')[0] if ':' in str(e) else str(e)
            print(f"{task:<20} | FAILED ({error_msg[:50]})")
            failed.append((task, error_msg[:50]))

    print("=" * 80)

    # Print detailed parameters for each benchmark
    print("\n" + "=" * 80)
    print("FITTED PARAMETERS")
    print("=" * 80)
    print(f"{'BENCHMARK':<20} | {'A':<10} | {'α':<8} | {'B':<10} | {'β':<8} | {'L₀':<8}")
    print("-" * 80)

    for task, res in sorted(results.items()):
        A, alpha, B, beta, L0 = res['popt']
        print(f"{task:<20} | {A:<10.4f} | {alpha:<8.4f} | {B:<10.4f} | {beta:<8.4f} | {L0:<8.4f}")

    print("=" * 80)

    # Summary
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"\n✓ Successfully fitted: {len(results)} benchmarks")
    print(f"  {', '.join(sorted(results.keys()))}")

    if failed:
        print(f"\n✗ Failed to fit: {len(failed)} benchmarks")
        for task, reason in failed:
            print(f"  - {task}: {reason}")

    # Identify benchmarks with large LOMO gaps (extrapolation issues)
    print("\n" + "-" * 80)
    print("EXTRAPOLATION QUALITY CHECK:")
    print("-" * 80)
    risky = []
    for task, res in sorted(results.items()):
        gap = res['cv_r2'] - res['lomo_r2']
        if gap > 0.15:  # Large gap = poor extrapolation
            risky.append((task, gap, res['cv_r2'], res['lomo_r2']))

    if risky:
        print("⚠️  Large CV-LOMO gaps (risky for production extrapolation):")
        for task, gap, cv_r2, lomo_r2 in risky:
            print(f"  {task:<20} | Gap: {gap:.3f} | CV R²: {cv_r2:.4f} → LOMO R²: {lomo_r2:.4f}")
        print("\n  → These benchmarks may not extrapolate reliably to larger models.")
    else:
        print("✓ All benchmarks show good extrapolation (CV-LOMO gap < 0.15)")

    print("=" * 80)
    print("\n✓ Fitting complete!")
    print("\nNOTE: Data from real experiments (~/Downloads/ScalingFilesMar28)")
    print("      Model sizes: 30M, 136M, 233M, 728M, 1B, 3B")
    print("      Training ratios: 1x, 3x, 5x, 10x, 20x, 50x, 100x")

    return results


# =============================================================================
# COMMENTED OUT SECTIONS
# =============================================================================

# The following sections are commented out to keep the interview focused.
# In the full research code (fit_scaling_law_csv_v7.py), these would include:
#
# 1. PLOTTING FUNCTIONS
#    - Visualizing fits vs data
#    - Loss vs N and D plots
#    - Residual analysis
#
# 2. SUBSTITUTION RATIO CALCULATIONS (σ)
#    - Computing how many pretraining tokens are "saved" by retrieval
#    - σ = (D_eff - D) / R
#
# 3. MARGINAL BENEFIT CALCULATIONS (κ)
#    - Loss improvement per billion retrieval tokens
#    - κ = (L_baseline - L_rag) / (R / 1B)
#
# 4. 3D SCALING LAW FITTING
#    - Extension to include retrieval: L(N, D, R)
#    - Different retrieval models: power, log, hill, interaction
#
# 5. LODO (Leave-One-Data-size-Out) CV
#    - Tests extrapolation across different pretraining ratios
#
# These are intentionally omitted to focus on core concepts.


if __name__ == "__main__":
    results = main()

    # INTERVIEW QUESTIONS START HERE
    # (See accompanying INTERVIEW_QUESTIONS.md)
