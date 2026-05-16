"""
Parametric Confidence Interval Module
Calculates confidence intervals using t-distribution
"""

import numpy as np
from scipy import stats


def parametric_ci(series, confidence_level=0.95):
    """
    Calculate parametric confidence interval using t-distribution.
    
    The parametric 95% CI for the mean (when σ is unknown) is:
    x̄ ± t(α/2, n-1) · s/√n
    
    Parameters:
    -----------
    series : pandas.Series
        The data series
    confidence_level : float
        Confidence level (default 0.95 for 95% CI)
    
    Returns:
    --------
    tuple : (lower_bound, upper_bound, mean, std_error, t_critical)
    """
    n = len(series)
    mean = series.mean()
    std = series.std(ddof=1)
    std_error = std / np.sqrt(n)
    
    # Calculate critical t-value
    alpha = 1 - confidence_level
    df = n - 1
    t_critical = stats.t.ppf(1 - alpha/2, df)
    
    # Calculate confidence interval
    margin_of_error = t_critical * std_error
    lower_bound = mean - margin_of_error
    upper_bound = mean + margin_of_error
    
    return lower_bound, upper_bound, mean, std_error, t_critical


def print_parametric_results(variable_name, ci_result):
    """
    Print parametric CI results in formatted way.
    
    Parameters:
    -----------
    variable_name : str
        Name of the variable
    ci_result : tuple
        Result from parametric_ci function
    """
    lower_bound, upper_bound, mean, std_error, t_critical = ci_result
    
    print(f"\n{variable_name}:")
    print(f"  Mean: {mean:.4f}")
    print(f"  Standard Error: {std_error:.4f}")
    print(f"  t-critical: {t_critical:.4f}")
    print(f"  95% CI: [{lower_bound:.4f}, {upper_bound:.4f}]")
    print(f"  CI Width: {upper_bound - lower_bound:.4f}")
