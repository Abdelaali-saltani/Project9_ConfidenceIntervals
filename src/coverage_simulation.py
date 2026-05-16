"""
Coverage Simulation Module
Simulates coverage of parametric and bootstrap CIs
"""

import numpy as np
from scipy import stats


def coverage_simulation(true_mean, true_std, n=30, n_simulations=500, confidence_level=0.95):
    """
    Simulate coverage of parametric and bootstrap CIs.
    
    To evaluate the performance of both methods, we simulate 500 samples 
    of size n=30 from a known normal distribution and check the empirical coverage rate.
    
    Parameters:
    -----------
    true_mean : float
        True population mean
    true_std : float
        True population standard deviation
    n : int
        Sample size (default 30)
    n_simulations : int
        Number of simulations (default 500)
    confidence_level : float
        Confidence level (default 0.95)
    
    Returns:
    --------
    dict : Coverage rates for both methods
    """
    parametric_covered = 0
    bootstrap_covered = 0
    
    for i in range(n_simulations):
        # Generate sample from known distribution
        sample = np.random.normal(true_mean, true_std, n)
        
        # Parametric CI
        sample_mean = np.mean(sample)
        sample_std = np.std(sample, ddof=1)
        std_error = sample_std / np.sqrt(n)
        alpha = 1 - confidence_level
        t_critical = stats.t.ppf(1 - alpha/2, n-1)
        margin = t_critical * std_error
        parametric_lower = sample_mean - margin
        parametric_upper = sample_mean + margin
        
        # Bootstrap CI
        n_bootstrap = 1000  # Use fewer for speed in simulation
        bootstrap_means = np.zeros(n_bootstrap)
        for j in range(n_bootstrap):
            resample = np.random.choice(sample, size=n, replace=True)
            bootstrap_means[j] = np.mean(resample)
        bootstrap_lower = np.percentile(bootstrap_means, 100 * alpha/2)
        bootstrap_upper = np.percentile(bootstrap_means, 100 * (1 - alpha/2))
        
        # Check coverage
        if parametric_lower <= true_mean <= parametric_upper:
            parametric_covered += 1
        if bootstrap_lower <= true_mean <= bootstrap_upper:
            bootstrap_covered += 1
    
    parametric_coverage = parametric_covered / n_simulations
    bootstrap_coverage = bootstrap_covered / n_simulations
    
    return {
        'parametric_coverage': parametric_coverage,
        'bootstrap_coverage': bootstrap_coverage,
        'theoretical_coverage': confidence_level
    }


def print_coverage_results(coverage_results, mean_height, std_height):
    """
    Print coverage simulation results.
    
    Parameters:
    -----------
    coverage_results : dict
        Results from coverage_simulation function
    mean_height : float
        Mean height used for simulation
    std_height : float
        Standard deviation used for simulation
    """
    print("="*60)
    print("COVERAGE SIMULATION")
    print("="*60)
    print(f"\nSimulating 500 samples of size n=30 from N({mean_height:.2f}, {std_height:.2f})")
    
    print(f"\nResults:")
    print(f"  Theoretical coverage: {coverage_results['theoretical_coverage']:.4f} (95%)")
    print(f"  Parametric CI coverage: {coverage_results['parametric_coverage']:.4f} ({coverage_results['parametric_coverage']*100:.2f}%)")
    print(f"  Bootstrap CI coverage: {coverage_results['bootstrap_coverage']:.4f} ({coverage_results['bootstrap_coverage']*100:.2f}%)")
    
    print(f"\nDifference from theoretical:")
    print(f"  Parametric: {abs(coverage_results['parametric_coverage'] - coverage_results['theoretical_coverage']):.4f}")
    print(f"  Bootstrap: {abs(coverage_results['bootstrap_coverage'] - coverage_results['theoretical_coverage']):.4f}")
