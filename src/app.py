"""
Flask Web Application
Real web UI to present confidence intervals analysis results
"""

from flask import Flask, render_template, jsonify, request, session, redirect, send_from_directory
import numpy as np
import pandas as pd
import os
import json
import warnings
warnings.filterwarnings('ignore')

# Import custom modules
from data_loading import load_data, calculate_stats
from parametric_ci import parametric_ci
from bootstrap_ci import bootstrap_ci
from visualization import plot_distributions, plot_ci_comparison, plot_bootstrap_distributions
from coverage_simulation import coverage_simulation

# Set random seed for reproducibility
np.random.seed(42)

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Required for session

# Get project directories
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
outputs_dir = os.path.join(project_root, 'outputs')
results_file = os.path.join(outputs_dir, 'results.json')
os.makedirs(outputs_dir, exist_ok=True)


@app.route('/')
def index():
    """Render the home page"""
    return render_template('home.html')


@app.route('/analysis')
def analysis():
    """Render the analysis page"""
    return render_template('analysis.html')


@app.route('/results')
def results():
    """Render the results page"""
    # Load results from JSON file
    if not os.path.exists(results_file):
        return redirect('/analysis')
    
    try:
        with open(results_file, 'r') as f:
            results = json.load(f)
        return render_template('results.html', results=results)
    except Exception as e:
        return redirect('/analysis')


@app.route('/api/run-analysis', methods=['POST'])
def run_analysis():
    """Run the analysis and return results as JSON"""
    try:
        data = request.json
        confidence_level = float(data.get('confidence_level', 0.95))
        n_bootstrap = int(data.get('n_bootstrap', 10000))
        n_simulations = int(data.get('n_simulations', 500))
        sample_size = int(data.get('sample_size', 30))
        
        # Load data
        df = load_data()
        
        # Calculate statistics
        n_height, mean_height, std_height, median_height = calculate_stats(
            df['Height(Inches)'], 'Height (Inches)')
        n_weight, mean_weight, std_weight, median_weight = calculate_stats(
            df['Weight(Pounds)'], 'Weight (Pounds)')
        
        # Calculate parametric CIs
        ci_height_param = parametric_ci(df['Height(Inches)'], confidence_level)
        ci_weight_param = parametric_ci(df['Weight(Pounds)'], confidence_level)
        
        # Calculate bootstrap CIs
        ci_height_boot_lower, ci_height_boot_upper, ci_height_boot_means = \
            bootstrap_ci(df['Height(Inches)'], n_bootstrap, confidence_level)
        ci_weight_boot_lower, ci_weight_boot_upper, ci_weight_boot_means = \
            bootstrap_ci(df['Weight(Pounds)'], n_bootstrap, confidence_level)
        
        ci_height_boot = (ci_height_boot_lower, ci_height_boot_upper)
        ci_weight_boot = (ci_weight_boot_lower, ci_weight_boot_upper)
        
        # Generate plots and save to files
        plot_distributions(df, mean_height, mean_weight, outputs_dir)
        plot_ci_comparison(ci_height_param, ci_height_boot, ci_weight_param, ci_weight_boot,
                          mean_height, mean_weight, outputs_dir)
        plot_bootstrap_distributions(ci_height_boot_means, ci_weight_boot_means,
                                    ci_height_boot, ci_weight_boot, outputs_dir)
        
        # Coverage simulation
        coverage_results = coverage_simulation(mean_height, std_height, 
                                                sample_size, n_simulations, confidence_level)
        
        # Prepare results
        results = {
            'success': True,
            'stats': {
                'height': {
                    'n': n_height,
                    'mean': mean_height,
                    'std': std_height,
                    'median': median_height,
                    'min': df['Height(Inches)'].min(),
                    'max': df['Height(Inches)'].max()
                },
                'weight': {
                    'n': n_weight,
                    'mean': mean_weight,
                    'std': std_weight,
                    'median': median_weight,
                    'min': df['Weight(Pounds)'].min(),
                    'max': df['Weight(Pounds)'].max()
                }
            },
            'parametric_ci': {
                'height': {
                    'lower': ci_height_param[0],
                    'upper': ci_height_param[1],
                    'width': ci_height_param[1] - ci_height_param[0],
                    'mean': ci_height_param[2],
                    'std_error': ci_height_param[3],
                    't_critical': ci_height_param[4]
                },
                'weight': {
                    'lower': ci_weight_param[0],
                    'upper': ci_weight_param[1],
                    'width': ci_weight_param[1] - ci_weight_param[0],
                    'mean': ci_weight_param[2],
                    'std_error': ci_weight_param[3],
                    't_critical': ci_weight_param[4]
                }
            },
            'bootstrap_ci': {
                'height': {
                    'lower': ci_height_boot[0],
                    'upper': ci_height_boot[1],
                    'width': ci_height_boot[1] - ci_height_boot[0],
                    'bootstrap_mean': np.mean(ci_height_boot_means),
                    'bootstrap_std': np.std(ci_height_boot_means)
                },
                'weight': {
                    'lower': ci_weight_boot[0],
                    'upper': ci_weight_boot[1],
                    'width': ci_weight_boot[1] - ci_weight_boot[0],
                    'bootstrap_mean': np.mean(ci_weight_boot_means),
                    'bootstrap_std': np.std(ci_weight_boot_means)
                }
            },
            'coverage': {
                'theoretical': coverage_results['theoretical_coverage'],
                'parametric': coverage_results['parametric_coverage'],
                'bootstrap': coverage_results['bootstrap_coverage']
            },
            'plots': {
                'distributions': '/outputs/distributions.png',
                'ci_comparison': '/outputs/ci_comparison.png',
                'bootstrap_distributions': '/outputs/bootstrap_distributions.png'
            }
        }
        
        # Save results to JSON file
        with open(results_file, 'w') as f:
            json.dump(results, f)
        
        return jsonify(results)
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/outputs/<path:filename>')
def serve_outputs(filename):
    """Serve generated plot files"""
    return send_from_directory(outputs_dir, filename)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
