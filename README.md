# COVID-19 Data Analysis Project

## Description
This project focuses on analyzing global COVID-19 data to uncover trends and insights regarding confirmed cases, deaths, and recoveries. Using a dataset provided by the Johns Hopkins University, we performed data cleaning, aggregation, and visualization to better understand the pandemic's impact across different countries and regions.

## Dataset Source
The data used in this analysis is sourced from the **Johns Hopkins University Center for Systems Science and Engineering (JHU CSSE)** COVID-19 dataset. The specific file analyzed is the daily report from `01-01-2022`.

## Tools Used
- **Python**: Core programming language.
- **Pandas**: Data manipulation and analysis.
- **Matplotlib**: Creating static visualizations.
- **Seaborn**: Enhanced statistical data visualization.
- **Jupyter Notebook**: Interactive environment for code and insights.

## 5 Key Findings
1.  **Top Affected Countries**: The United States, Brazil, and India reported the highest number of confirmed COVID-19 cases as of January 2022.
2.  **Death Rate Disparity**: Some countries exhibited significantly higher death rates relative to their confirmed cases, suggesting differences in healthcare infrastructure or reporting.
3.  **Recovery Trends**: The recovery counts generally track with confirmed cases, but specific regions show varying recovery ratios.
4.  **Case Concentration**: The top 5 most affected countries account for a substantial percentage (over 40%) of the world's total confirmed cases.
5.  **Metric Correlations**: There is a very strong positive correlation between Confirmed cases and Deaths, as expected, with a strong correlation also seen with Recovery numbers.

## How to Run the Project
1.  Ensure you have Python installed.
2.  Install the required libraries:
    ```bash
    pip install pandas matplotlib seaborn
    ```
3.  Place the `01-01-2022.csv` file in a directory named `data/`.
4.  Open and run the `COVID_Analysis.ipynb` notebook or execute the `run_analysis.py` script to generate results and visualizations.
