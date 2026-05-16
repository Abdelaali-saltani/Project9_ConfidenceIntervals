# Project No. 9: Confidence Intervals for Real Data

**FPK - SIIA S6 - 2025/2026**  
**Mathematics & Python for Data Science**  
**Prof. L. Salhi**  
**Group 9**

## Overview

This project compares parametric and bootstrap confidence intervals for the population mean using real-world data. The analysis uses the SOCR HeightWeight dataset to compute and evaluate 95% confidence intervals using both the traditional t-distribution method and the non-parametric bootstrap percentile method.

## Project Structure

```
Project9_ConfidenceIntervals/
├── data/
│   └── SOCR-HeightWeight.csv          # Dataset
├── reports/
│   └── report.docx                    # Written report (2-3 pages)
├── src/
│   ├── main.py                       # Main analysis script
│   ├── app.py                        # Flask web application
│   ├── templates/
│   │   └── index.html                # Web UI template
│   ├── data_loading.py               # Data loading and cleaning
│   ├── parametric_ci.py              # Parametric CI calculations
│   ├── bootstrap_ci.py               # Bootstrap CI calculations
│   ├── visualization.py              # Plotting functions
│   ├── coverage_simulation.py        # Coverage simulation
│   └── create_report.py              # Script to generate report
├── outputs/                          # Generated plots (created when analysis runs)
├── requirements.txt                  # Python dependencies
└── README.md                          # This file
```

## Requirements

- Python 3.8+
- NumPy >= 1.24.0
- SciPy >= 1.10.0
- Pandas >= 2.0.0
- Matplotlib >= 3.7.0
- python-docx >= 0.8.11
- Flask >= 2.3.0 (for web UI)

## Installation

1. Clone or download this project
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Analysis

To run the complete analysis:

```bash
cd src
python main.py
```

This will:
- Load and clean the SOCR HeightWeight dataset
- Compute descriptive statistics for Height and Weight
- Calculate parametric 95% CIs using t-distribution
- Calculate bootstrap 95% CIs using percentile method (10,000 resamples)
- Generate visualizations comparing both methods
- Perform coverage simulation (500 samples of n=30)
- Display summary results and discussion
- Save plots to the `outputs/` directory

### Web UI

To run the Flask web application:

```bash
cd src
python app.py
```

This will launch a web server at `http://localhost:5000` with an interactive dashboard featuring:
- Adjustable parameters (confidence level, bootstrap resamples, simulation settings)
- Real-time analysis execution
- Interactive data tables and visualizations
- Beautiful formatted results display
- Coverage simulation results
- Discussion and key findings

Open your web browser and navigate to `http://localhost:5000` to access the UI.

### Generating the Report

To generate the written report:

```bash
cd src
python create_report.py
```

This will create `report.docx` in the `reports/` directory.

## Analysis Summary

### Dataset
- **Source**: SOCR HeightWeight Dataset
- **Variables**: Height (inches), Weight (pounds)
- **Sample Size**: 25,000 individuals

### Methods

1. **Parametric CI**: Uses t-distribution
   - Formula: x̄ ± t(α/2, n-1) · s/√n
   - Assumes normality of sampling distribution

2. **Bootstrap CI**: Percentile method
   - 10,000 bootstrap resamples with replacement
   - Uses 2.5th and 97.5th percentiles
   - Non-parametric, no distributional assumptions

### Key Findings

- Both methods produced nearly identical confidence intervals
- Parametric CI coverage: ~94.6%
- Bootstrap CI coverage: ~94.4%
- Both methods achieve coverage close to theoretical 95%
- Bootstrap is preferred for non-normal data, small samples, or complex statistics
- Parametric method is computationally more efficient when assumptions hold

## Outputs

When main.py is run, the following files are generated in the `outputs/` directory:
- `distributions.png` - Distribution plots for Height and Weight
- `ci_comparison.png` - Side-by-side comparison of confidence intervals
- `bootstrap_distributions.png` - Bootstrap distribution of means

## References

1. Efron, B., & Hastie, T. (2016). *Computer Age Statistical Inference*. Cambridge University Press. Chapter 11.
2. SciPy Documentation: scipy.stats.t - https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.t.html
3. SOCR Data: HeightWeight Dataset - http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_Dinov_020108_HeightsWeights

## License

This project is created for academic purposes as part of the Mathematics & Python for Data Science course.
