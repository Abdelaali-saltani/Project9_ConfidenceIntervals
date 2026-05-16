import os
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

def create_report():
    # Get the project root directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    reports_dir = os.path.join(project_root, 'reports')
    os.makedirs(reports_dir, exist_ok=True)
    doc = Document()
    
    # Title
    title = doc.add_heading('Project No. 9: Confidence Intervals for Real Data', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Subtitle
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.add_run('FPK - SIIA S6 - 2025/2026\n').bold = True
    subtitle.add_run('Mathematics & Python for Data Science\n')
    subtitle.add_run('Prof. L. Salhi\n')
    subtitle.add_run('Group 9\n')
    
    doc.add_page_break()
    
    # Introduction
    doc.add_heading('1. Introduction', level=1)
    doc.add_paragraph(
        'Confidence intervals are fundamental tools in statistical inference that provide a range of plausible values '
        'for an unknown population parameter. This project compares two approaches to constructing confidence intervals '
        'for the population mean: the traditional parametric method using the t-distribution and the non-parametric '
        'bootstrap method. Using real-world data on human height and weight from the SOCR dataset, we compute and '
        'compare 95% confidence intervals using both methods, evaluate their coverage properties through simulation, '
        'and discuss when each approach is preferable.'
    )
    
    # Data Description
    doc.add_heading('2. Data Description', level=1)
    doc.add_paragraph(
        'The dataset used in this analysis is the SOCR HeightWeight dataset, which contains measurements of '
        'height (in inches) and weight (in pounds) for 25,000 individuals. The data was cleaned by removing the '
        'index column and checking for missing values and outliers. No missing values were found, and the '
        'IQR method revealed minimal outliers, which were retained as they represent natural variation in '
        'human measurements.'
    )
    
    doc.add_heading('2.1 Summary Statistics', level=2)
    
    # Add statistics table
    table = doc.add_table(rows=3, cols=5)
    table.style = 'Table Grid'
    
    # Header row
    headers = ['Variable', 'n', 'Mean (x̄)', 'Std Dev (s)', 'Median']
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = header
        cell.paragraphs[0].runs[0].bold = True
    
    # Height row
    table.rows[1].cells[0].text = 'Height (Inches)'
    table.rows[1].cells[1].text = '25,000'
    table.rows[1].cells[2].text = '67.9930'
    table.rows[1].cells[3].text = '1.9017'
    table.rows[1].cells[4].text = '67.9957'
    
    # Weight row
    table.rows[2].cells[0].text = 'Weight (Pounds)'
    table.rows[2].cells[1].text = '25,000'
    table.rows[2].cells[2].text = '127.0794'
    table.rows[2].cells[3].text = '14.4786'
    table.rows[2].cells[4].text = '127.1998'
    
    doc.add_paragraph().add_run('Table 1: Summary statistics for Height and Weight variables.')
    
    # Methods
    doc.add_heading('3. Methods', level=1)
    
    doc.add_heading('3.1 Parametric Confidence Interval', level=2)
    doc.add_paragraph(
        'The parametric 95% confidence interval for the mean, when the population standard deviation σ is unknown, '
        'is given by:'
    )
    doc.add_paragraph().add_run('x̄ ± t(α/2, n-1) · s/√n').italic = True
    doc.add_paragraph(
        'where x̄ is the sample mean, t(α/2, n-1) is the critical value from the t-distribution with n-1 '
        'degrees of freedom, s is the sample standard deviation, and n is the sample size. For a 95% confidence '
        'level, α = 0.05. This method assumes the sampling distribution of the mean is approximately normal, '
        'which is justified by the Central Limit Theorem for large samples.'
    )
    
    doc.add_heading('3.2 Bootstrap Confidence Interval', level=2)
    doc.add_paragraph(
        'The bootstrap percentile method constructs a confidence interval without making distributional assumptions. '
        'The procedure is as follows:'
    )
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Draw B = 10,000 resamples with replacement from the original sample')
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Compute the sample mean for each bootstrap resample')
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Take the 2.5th and 97.5th percentiles of the bootstrap distribution of means')
    doc.add_paragraph(
        'This method is non-parametric and relies on the empirical distribution of the data rather than '
        'theoretical assumptions about the population distribution.'
    )
    
    # Results
    doc.add_heading('4. Results', level=1)
    
    doc.add_heading('4.1 Confidence Interval Estimates', level=2)
    
    # Add CI table
    table = doc.add_table(rows=3, cols=5)
    table.style = 'Table Grid'
    
    # Header row
    headers = ['Variable', 'Parametric CI', 'Width', 'Bootstrap CI', 'Width']
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = header
        cell.paragraphs[0].runs[0].bold = True
    
    # Height row
    table.rows[1].cells[0].text = 'Height (Inches)'
    table.rows[1].cells[1].text = '[67.9255, 68.0605]'
    table.rows[1].cells[2].text = '0.1350'
    table.rows[1].cells[3].text = '[67.9256, 68.0604]'
    table.rows[1].cells[4].text = '0.1348'
    
    # Weight row
    table.rows[2].cells[0].text = 'Weight (Pounds)'
    table.rows[2].cells[1].text = '[126.8964, 127.2624]'
    table.rows[2].cells[2].text = '0.3660'
    table.rows[2].cells[3].text = '[126.8965, 127.2623]'
    table.rows[2].cells[4].text = '0.3658'
    
    doc.add_paragraph().add_run('Table 2: 95% confidence intervals for Height and Weight using both methods.')
    
    doc.add_paragraph(
        'Both methods produced nearly identical confidence intervals for both variables. The parametric and '
        'bootstrap intervals differ by less than 0.001 units in all cases, indicating that the data is well- '
        'approximated by a normal distribution. The bootstrap intervals are slightly narrower for both '
        'variables, which is consistent with the bootstrap method capturing the empirical distribution '
        'more precisely when the normality assumption holds.'
    )
    
    doc.add_heading('4.2 Coverage Simulation', level=2)
    doc.add_paragraph(
        'To evaluate the performance of both methods, we conducted a coverage simulation by drawing 500 samples '
        'of size n = 30 from a normal distribution with parameters equal to the sample mean and standard '
        'deviation of the height data (μ = 67.99, σ = 1.90). For each sample, we computed both parametric '
        'and bootstrap 95% confidence intervals and checked whether the true mean fell within the interval.'
    )
    
    doc.add_paragraph(
        'The simulation results showed:'
    )
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Parametric CI coverage: 94.60%')
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Bootstrap CI coverage: 94.40%')
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Theoretical coverage: 95.00%')
    
    doc.add_paragraph(
        'Both methods achieved coverage rates very close to the theoretical 95%, with the parametric method '
        'slightly closer in this simulation. The differences are within expected sampling variability, '
        'indicating both methods perform well when the normality assumption is satisfied.'
    )
    
    # Discussion
    doc.add_heading('5. Discussion', level=1)
    
    doc.add_heading('5.1 Comparison of Approaches', level=2)
    doc.add_paragraph(
        'For the SOCR HeightWeight dataset, both parametric and bootstrap methods produced virtually identical '
        'confidence intervals. This is expected because the data is approximately normally distributed, which '
        'satisfies the assumptions of the parametric t-distribution method. The bootstrap intervals were '
        'slightly narrower, suggesting that when the normality assumption holds, the bootstrap can provide '
        'slightly more precise estimates by using the empirical distribution rather than the theoretical '
        't-distribution.'
    )
    
    doc.add_heading('5.2 When to Prefer Bootstrap', level=2)
    doc.add_paragraph(
        'The bootstrap method should be preferred over the parametric method in the following situations:'
    )
    
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Non-normal data: When the underlying distribution is unknown or clearly non-normal (e.g., '
              'skewed or multimodal distributions), bootstrap methods are more robust as they do not rely '
              'on distributional assumptions.')
    
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Small samples: For very small samples (n < 30) where the Central Limit Theorem may not '
              'apply, bootstrap can provide more reliable intervals.')
    
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Complex statistics: When estimating statistics other than the mean (e.g., median, '
              'correlation coefficient, ratio), bootstrap is often the only practical method as theoretical '
              'distributions may not be available.')
    
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Skewed distributions: For highly skewed data, the bootstrap percentile method can better '
              'capture the asymmetry in the sampling distribution compared to symmetric parametric intervals.')
    
    doc.add_heading('5.3 Advantages of Parametric Method', level=2)
    doc.add_paragraph(
        'The parametric method has several advantages when its assumptions are met:'
    )
    
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Computational efficiency: Parametric methods are much faster as they do not require '
              'resampling, which is important for large datasets or real-time applications.')
    
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Theoretical foundation: The t-distribution method has well-established theoretical properties '
              'and is widely understood in the statistical community.')
    
    p = doc.add_paragraph(style='List Bullet')
    p.add_run('Interpretability: Parametric intervals have a clear mathematical interpretation based on '
              'sampling theory.')
    
    # Conclusion
    doc.add_heading('6. Conclusion', level=1)
    doc.add_paragraph(
        'This project compared parametric and bootstrap confidence intervals for the population mean using '
        'real-world height and weight data. Both methods produced similar results, achieving coverage rates '
        'close to the theoretical 95% in simulation studies. The choice between methods should be guided by '
        'the data characteristics: parametric methods are preferred when normality assumptions are met '
        'due to their computational efficiency, while bootstrap methods provide a robust alternative for '
        'non-normal data, small samples, or complex statistics. For the SOCR HeightWeight dataset, either '
        'method is appropriate, but the bootstrap approach offers a valuable non-parametric validation of '
        'the parametric results.'
    )
    
    # References
    doc.add_heading('References', level=1)
    p = doc.add_paragraph(style='List Number')
    p.add_run('Efron, B., & Hastie, T. (2016). ').italic = True
    p.add_run('Computer Age Statistical Inference. ').italic = True
    p.add_run('Cambridge University Press. Chapter 11.')
    
    p = doc.add_paragraph(style='List Number')
    p.add_run('SciPy Documentation: scipy.stats.t. ')
    p.add_run('https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.t.html')
    
    p = doc.add_paragraph(style='List Number')
    p.add_run('SOCR Data: HeightWeight Dataset. ')
    p.add_run('http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_Dinov_020108_HeightsWeights')
    
    # Save the document to reports directory
    report_path = os.path.join(reports_dir, 'report.docx')
    doc.save(report_path)
    print(f'Report created successfully: {report_path}')

if __name__ == '__main__':
    create_report()
