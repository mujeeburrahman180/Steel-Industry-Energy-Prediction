
# SteelAI – Steel Industry Energy Prediction

## Project Overview

SteelAI is a machine learning-based web application designed to predict energy consumption in the steel industry using industrial operating parameters.

The project uses dimensionality reduction techniques and machine learning models to analyze energy consumption patterns and provide predictions through an interactive Flask dashboard.

## Project Objectives

- Analyze steel industry energy consumption data.
- Apply data preprocessing and feature engineering.
- Perform Principal Component Analysis (PCA).
- Compare multiple machine learning regression models.
- Develop an interactive energy prediction web application.
- Visualize energy consumption patterns.

## Dataset

**Dataset:** UCI Steel Industry Energy Consumption Dataset

- Total Records: 35,040
- Target Variable: `Usage_kWh`
- Original Encoded Features: 19

## Machine Learning Models

The following regression models were evaluated:

- Linear Regression
- Ridge Regression
- Decision Tree Regressor
- Random Forest Regressor

### Model Comparison

| Model | RMSE | R² |
|---|---:|---:|
| Linear Regression | 8.3329 | 0.9389 |
| Ridge Regression | 8.3332 | 0.9389 |
| Decision Tree | 1.1726 | 0.9988 |
| Random Forest | 0.6924 | 0.9996 |

**Best Model:** Random Forest Regressor

## PCA Results

| PCA Configuration | Features | Explained Variance |
|---|---:|---:|
| PCA - 3 Components | 3 | 76.93% |
| PCA - 10 Components | 10 | 96.46% |

The original Random Forest model achieved the best prediction performance.

## Web Application

The Flask application includes:

- Home Page
- Energy Analytics Dashboard
- Energy Consumption Prediction Form
- Machine Learning Prediction Results

## Dashboard Visualizations

The dashboard includes:

1. Energy Consumption by Hour
2. Energy Consumption by Load Type
3. Correlation Heatmap

## Prediction Testing

Three prediction tests were successfully completed.

| Test | Predicted Energy |
|---|---:|
| Test 1 | 26.9937 kWh |
| Test 2 | 42.0719 kWh |
| Test 3 | 19.7459 kWh |

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Flask
- HTML
- CSS
- Google Colab

## Project Structure

```text
Steel-Industry-Energy-Prediction/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── raw/
│   └── processed/
├── models/
│   └── model.joblib
├── notebooks/
├── reports/
├── static/
│   ├── energy_by_hour.png
│   ├── energy_by_load.png
│   └── correlation_heatmap.png
└── templates/
    ├── index.html
    ├── dashboard.html
    └── predict.html
