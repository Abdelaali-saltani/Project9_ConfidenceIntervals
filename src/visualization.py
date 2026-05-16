"""
Visualization Module
Creates plots for data distributions and confidence intervals
"""

import matplotlib.pyplot as plt
import numpy as np
import os


def plot_distributions(df, mean_height, mean_weight, outputs_dir):
    """
    Plot distributions for both variables.
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Dataset with Height and Weight columns
    mean_height : float
        Mean height value
    mean_weight : float
        Mean weight value
    outputs_dir : str
        Directory to save plots
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Height distribution
    axes[0].hist(df['Height(Inches)'], bins=30, density=True, alpha=0.7, 
                 color='steelblue', edgecolor='black')
    axes[0].axvline(mean_height, color='red', linestyle='--', linewidth=2, 
                    label=f'Mean: {mean_height:.2f}')
    axes[0].set_xlabel('Height (Inches)', fontsize=12)
    axes[0].set_ylabel('Density', fontsize=12)
    axes[0].set_title('Distribution of Height', fontsize=14, fontweight='bold')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    
    # Weight distribution
    axes[1].hist(df['Weight(Pounds)'], bins=30, density=True, alpha=0.7, 
                 color='coral', edgecolor='black')
    axes[1].axvline(mean_weight, color='red', linestyle='--', linewidth=2, 
                    label=f'Mean: {mean_weight:.2f}')
    axes[1].set_xlabel('Weight (Pounds)', fontsize=12)
    axes[1].set_ylabel('Density', fontsize=12)
    axes[1].set_title('Distribution of Weight', fontsize=14, fontweight='bold')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(os.path.join(outputs_dir, 'distributions.png'), dpi=300, bbox_inches='tight')
    plt.close()


def plot_ci_comparison(ci_height_param, ci_height_boot, ci_weight_param, ci_weight_boot,
                       mean_height, mean_weight, outputs_dir):
    """
    Create visualization comparing both CIs.
    
    Parameters:
    -----------
    ci_height_param : tuple
        Parametric CI for height
    ci_height_boot : tuple
        Bootstrap CI for height
    ci_weight_param : tuple
        Parametric CI for weight
    ci_weight_boot : tuple
        Bootstrap CI for weight
    mean_height : float
        Mean height value
    mean_weight : float
        Mean weight value
    outputs_dir : str
        Directory to save plots
    """
    fig, axes = plt.subplots(2, 1, figsize=(12, 10))
    
    # Height CI comparison
    y_pos = 1
    axes[0].plot([ci_height_param[0], ci_height_param[1]], [y_pos, y_pos], 
                 'o-', linewidth=4, markersize=10, color='blue', label='Parametric CI')
    axes[0].plot([ci_height_boot[0], ci_height_boot[1]], [y_pos+0.3, y_pos+0.3], 
                 's-', linewidth=4, markersize=10, color='red', label='Bootstrap CI')
    axes[0].axvline(mean_height, color='green', linestyle='--', linewidth=2, 
                    label=f'Sample Mean: {mean_height:.2f}')
    axes[0].set_xlabel('Height (Inches)', fontsize=12)
    axes[0].set_yticks([y_pos, y_pos+0.3])
    axes[0].set_yticklabels(['Parametric', 'Bootstrap'])
    axes[0].set_title('95% Confidence Intervals for Height', fontsize=14, fontweight='bold')
    axes[0].legend(loc='upper right')
    axes[0].grid(True, alpha=0.3)
    axes[0].set_ylim([0.5, 1.8])
    
    # Weight CI comparison
    y_pos = 1
    axes[1].plot([ci_weight_param[0], ci_weight_param[1]], [y_pos, y_pos], 
                 'o-', linewidth=4, markersize=10, color='blue', label='Parametric CI')
    axes[1].plot([ci_weight_boot[0], ci_weight_boot[1]], [y_pos+0.3, y_pos+0.3], 
                 's-', linewidth=4, markersize=10, color='red', label='Bootstrap CI')
    axes[1].axvline(mean_weight, color='green', linestyle='--', linewidth=2, 
                    label=f'Sample Mean: {mean_weight:.2f}')
    axes[1].set_xlabel('Weight (Pounds)', fontsize=12)
    axes[1].set_yticks([y_pos, y_pos+0.3])
    axes[1].set_yticklabels(['Parametric', 'Bootstrap'])
    axes[1].set_title('95% Confidence Intervals for Weight', fontsize=14, fontweight='bold')
    axes[1].legend(loc='upper right')
    axes[1].grid(True, alpha=0.3)
    axes[1].set_ylim([0.5, 1.8])
    
    plt.tight_layout()
    plt.savefig(os.path.join(outputs_dir, 'ci_comparison.png'), dpi=300, bbox_inches='tight')
    plt.close()


def plot_bootstrap_distributions(ci_height_boot_means, ci_weight_boot_means, 
                                  ci_height_boot, ci_weight_boot, outputs_dir):
    """
    Visualize bootstrap distributions.
    
    Parameters:
    -----------
    ci_height_boot_means : numpy.ndarray
        Bootstrap means for height
    ci_weight_boot_means : numpy.ndarray
        Bootstrap means for weight
    ci_height_boot : tuple
        Bootstrap CI for height
    ci_weight_boot : tuple
        Bootstrap CI for weight
    outputs_dir : str
        Directory to save plots
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Height bootstrap distribution
    axes[0].hist(ci_height_boot_means, bins=50, density=True, alpha=0.7, 
                 color='steelblue', edgecolor='black')
    axes[0].axvline(np.mean(ci_height_boot_means), color='red', linestyle='--', 
                    linewidth=2, label='Bootstrap Mean')
    axes[0].axvline(ci_height_boot[0], color='green', linestyle='--', 
                    linewidth=2, label='2.5th Percentile')
    axes[0].axvline(ci_height_boot[1], color='green', linestyle='--', 
                    linewidth=2, label='97.5th Percentile')
    axes[0].set_xlabel('Bootstrap Mean Height (Inches)', fontsize=12)
    axes[0].set_ylabel('Density', fontsize=12)
    axes[0].set_title('Bootstrap Distribution of Height Means', fontsize=14, fontweight='bold')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    
    # Weight bootstrap distribution
    axes[1].hist(ci_weight_boot_means, bins=50, density=True, alpha=0.7, 
                 color='coral', edgecolor='black')
    axes[1].axvline(np.mean(ci_weight_boot_means), color='red', linestyle='--', 
                    linewidth=2, label='Bootstrap Mean')
    axes[1].axvline(ci_weight_boot[0], color='green', linestyle='--', 
                    linewidth=2, label='2.5th Percentile')
    axes[1].axvline(ci_weight_boot[1], color='green', linestyle='--', 
                    linewidth=2, label='97.5th Percentile')
    axes[1].set_xlabel('Bootstrap Mean Weight (Pounds)', fontsize=12)
    axes[1].set_ylabel('Density', fontsize=12)
    axes[1].set_title('Bootstrap Distribution of Weight Means', fontsize=14, fontweight='bold')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(os.path.join(outputs_dir, 'bootstrap_distributions.png'), dpi=300, bbox_inches='tight')
    plt.close()
