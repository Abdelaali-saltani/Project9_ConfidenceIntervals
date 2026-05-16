"""
Bootstrap Confidence Interval Module
Calculates confidence intervals using bootstrap percentile method
"""

import numpy as np


def bootstrap_ci(series, n_bootstrap=10000, confidence_level=0.95):
    """
    Calculate bootstrap confidence interval using percentile method.
    
    The bootstrap percentile CI is obtained by:
    1. Drawing B resamples with replacement from the original sample
    2. Computing the sample mean for each resample
    3. Taking the 2.5th and 97.5th percentiles of the bootstrap distribution
    
    Parameters:
    -----------
    series : pandas.Series
        The data series
    n_bootstrap : int
        Number of bootstrap resamples (default 10000)
    confidence_level : float
        Confidence level (default 0.95 for 95% CI)
    
    Returns:
    --------
    tuple : (lower_bound, upper_bound, bootstrap_means)
    """
    n = len(series)
    bootstrap_means = np.zeros(n_bootstrap)
    
    # Generate bootstrap resamples
    for i in range(n_bootstrap):
        # Resample with replacement
        resample = np.random.choice(series, size=n, replace=True)
        # Calculate mean of resample
        bootstrap_means[i] = np.mean(resample)
    
    # Calculate percentile-based CI
    alpha = 1 - confidence_level
    lower_bound = np.percentile(bootstrap_means, 100 * alpha/2)
    upper_bound = np.percentile(bootstrap_means, 100 * (1 - alpha/2))
    
    return lower_bound, upper_bound, bootstrap_means


def print_bootstrap_results(variable_name, ci_result, bootstrap_means):
    """
    Print bootstrap CI results in formatted way.
    
    Parameters:
    -----------
    variable_name : str
        Name of the variable
    ci_result : tuple
        Tuple of (lower_bound, upper_bound)
    bootstrap_means : numpy.ndarray
        Array of bootstrap means
    """
    lower_bound, upper_bound = ci_result
    
    print(f"\n{variable_name}:")
    print(f"  Bootstrap mean: {np.mean(bootstrap_means):.4f}")
    print(f"  Bootstrap std: {np.std(bootstrap_means):.4f}")
    print(f"  95% CI: [{lower_bound:.4f}, {upper_bound:.4f}]")
    print(f"  CI Width: {upper_bound - lower_bound:.4f}")
