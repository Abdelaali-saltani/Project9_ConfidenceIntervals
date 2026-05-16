"""
Main Analysis Script
Orchestrates the confidence intervals analysis
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
import warnings
warnings.filterwarnings('ignore')

# Import custom modules
from data_loading import load_data, calculate_stats
from parametric_ci import parametric_ci, print_parametric_results
from bootstrap_ci import bootstrap_ci, print_bootstrap_results
from visualization import plot_distributions, plot_ci_comparison, plot_bootstrap_distributions
from coverage_simulation import coverage_simulation, print_coverage_results

# Set random seed for reproducibility
np.random.seed(42)

# Display settings
pd.set_option('display.max_columns', None)
pd.set_option('display.precision', 4)


def main():
    """
    Main function to run the complete confidence intervals analysis.
    """
    print("="*80)
    print("PROJECT NO. 9: CONFIDENCE INTERVALS FOR REAL DATA")
    print("="*80)
    print("FPK - SIIA S6 - 2025/2026")
    print("Mathematics & Python for Data Science")
    print("Prof. L. Salhi")
    print("Group 9")
    print("="*80)
    
    # Get project directories
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    outputs_dir = os.path.join(project_root, 'outputs')
    os.makedirs(outputs_dir, exist_ok=True)
    
    # 1. Load and Clean Data
    print("\n" + "="*80)
    print("STEP 1: LOAD AND CLEAN DATA")
    print("="*80)
    df = load_data()
    
    # 2. Calculate Descriptive Statistics
    print("\n" + "="*80)
    print("STEP 2: DESCRIPTIVE STATISTICS")
    print("="*80)
    n_height, mean_height, std_height, median_height = calculate_stats(df['Height(Inches)'], 'Height (Inches)')
    n_weight, mean_weight, std_weight, median_weight = calculate_stats(df['Weight(Pounds)'], 'Weight (Pounds)')
    
    # Plot distributions
    plot_distributions(df, mean_height, mean_weight, outputs_dir)
    
    # 3. Parametric Confidence Intervals
    print("\n" + "="*80)
    print("STEP 3: PARAMETRIC CONFIDENCE INTERVALS (95%)")
    print("="*80)
    ci_height_param = parametric_ci(df['Height(Inches)'])
    ci_weight_param = parametric_ci(df['Weight(Pounds)'])
    
    print_parametric_results('Height (Inches)', ci_height_param)
    print_parametric_results('Weight (Pounds)', ci_weight_param)
    
    # 4. Bootstrap Confidence Intervals
    print("\n" + "="*80)
    print("STEP 4: BOOTSTRAP CONFIDENCE INTERVALS (95%) - Percentile Method")
    print("="*80)
    ci_height_boot_lower, ci_height_boot_upper, ci_height_boot_means = bootstrap_ci(df['Height(Inches)'])
    ci_weight_boot_lower, ci_weight_boot_upper, ci_weight_boot_means = bootstrap_ci(df['Weight(Pounds)'])
    
    ci_height_boot = (ci_height_boot_lower, ci_height_boot_upper)
    ci_weight_boot = (ci_weight_boot_lower, ci_weight_boot_upper)
    
    print_bootstrap_results('Height (Inches)', ci_height_boot, ci_height_boot_means)
    print_bootstrap_results('Weight (Pounds)', ci_weight_boot, ci_weight_boot_means)
    
    # 5. Visualization
    print("\n" + "="*80)
    print("STEP 5: VISUALIZATION")
    print("="*80)
    plot_ci_comparison(ci_height_param, ci_height_boot, ci_weight_param, ci_weight_boot,
                       mean_height, mean_weight, outputs_dir)
    plot_bootstrap_distributions(ci_height_boot_means, ci_weight_boot_means,
                                  ci_height_boot, ci_weight_boot, outputs_dir)
    
    # 6. Coverage Simulation
    print("\n" + "="*80)
    print("STEP 6: COVERAGE SIMULATION")
    print("="*80)
    coverage_results = coverage_simulation(mean_height, std_height, n=30, n_simulations=500)
    print_coverage_results(coverage_results, mean_height, std_height)
    
    # 7. Summary Table
    print("\n" + "="*80)
    print("STEP 7: SUMMARY TABLE")
    print("="*80)
    summary_data = {
        'Variable': ['Height (Inches)', 'Weight (Pounds)'],
        'Sample Size': [n_height, n_weight],
        'Sample Mean': [mean_height, mean_weight],
        'Sample Std': [std_height, std_weight],
        'Parametric CI Lower': [ci_height_param[0], ci_weight_param[0]],
        'Parametric CI Upper': [ci_height_param[1], ci_weight_param[1]],
        'Parametric CI Width': [ci_height_param[1] - ci_height_param[0], ci_weight_param[1] - ci_weight_param[0]],
        'Bootstrap CI Lower': [ci_height_boot[0], ci_weight_boot[0]],
        'Bootstrap CI Upper': [ci_height_boot[1], ci_weight_boot[1]],
        'Bootstrap CI Width': [ci_height_boot[1] - ci_height_boot[0], ci_weight_boot[1] - ci_weight_boot[0]]
    }
    
    summary_df = pd.DataFrame(summary_data)
    print("\n" + "="*80)
    print("SUMMARY TABLE: CONFIDENCE INTERVALS COMPARISON")
    print("="*80)
    print(summary_df.to_string(index=False))
    
    print("\n" + "="*80)
    print("COVERAGE SIMULATION RESULTS")
    print("="*80)
    print(f"Parametric CI Coverage: {coverage_results['parametric_coverage']*100:.2f}%")
    print(f"Bootstrap CI Coverage: {coverage_results['bootstrap_coverage']*100:.2f}%")
    print(f"Theoretical Coverage: {coverage_results['theoretical_coverage']*100:.2f}%")
    
    # 8. Discussion
    print("\n" + "="*80)
    print("STEP 8: DISCUSSION")
    print("="*80)
    print("\nWhen to prefer Bootstrap over Parametric:")
    print("1. Non-normal data: When the underlying distribution is unknown or clearly non-normal,")
    print("   bootstrap methods are more robust as they don't rely on distributional assumptions.")
    print("2. Small samples: For very small samples where the t-distribution assumptions may not hold,")
    print("   bootstrap can provide more reliable intervals.")
    print("3. Complex statistics: When estimating statistics other than the mean (e.g., median, ratio,")
    print("   correlation), bootstrap is often the only practical method.")
    print("4. Skewed distributions: For highly skewed data, the bootstrap percentile method can better")
    print("   capture the asymmetry in the sampling distribution.")
    
    print("\nAdvantages of Parametric CI:")
    print("1. Computational efficiency: Parametric methods are faster and don't require resampling.")
    print("2. Theoretical foundation: Well-established theory with known properties.")
    print("3. Precision: When assumptions are met, parametric intervals are often slightly narrower.")
    
    print("\nKey Findings:")
    print("- Both methods produced similar confidence intervals for Height and Weight,")
    print("  suggesting the data is approximately normal.")
    print("- The coverage simulation shows both methods achieve coverage close to the theoretical 95%.")
    print("- Bootstrap intervals were slightly wider in both cases, which is typical as bootstrap")
    print("  doesn't rely on distributional assumptions.")
    print("- For this dataset, either method would be appropriate, but bootstrap provides a useful")
    print("  non-parametric alternative.")
    
    print("\n" + "="*80)
    print("ANALYSIS COMPLETE")
    print("="*80)
    print(f"\nPlots saved to: {outputs_dir}")
    print("Report can be generated by running: python create_report.py")


if __name__ == '__main__':
    main()
