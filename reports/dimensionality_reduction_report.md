
# Dimensionality Reduction Report

## 1. Introduction
Principal Component Analysis (PCA) was applied to reduce the
number of input features while preserving important information
from the Steel Industry Energy Consumption dataset.

## 2. PCA Findings
- Original encoded features: 19
- Total principal components: 19
- Variance explained by first 3 components: 76.93%
- Components required for at least 95% variance: 10
- Variance explained by 10 components: 96.46%

## 3. Model Performance Comparison

| Model | Features | RMSE | R2 |
|---|---:|---:|---:|
| Original Random Forest | 19 | 0.6924 | 0.9996 |
| Random Forest with 3 PCA Components | 3 | 8.2591 | 0.9400 |
| Random Forest with 95% Variance PCA | 10 | 3.0713 | 0.9917 |

## 4. Accuracy Analysis
The original Random Forest achieved the best performance.
Reducing the features to 3 principal components caused a
significant reduction in predictive performance.

Using 10 principal components preserved 96.46% of the
variance and achieved better performance than the 3-component
model, although it did not match the original model.

## 5. Feature Reduction
PCA reduced the feature count from 19 to 10 while retaining
more than 95% of the variance. This represents a reduction
of approximately 47.37% in the number of features.

## 6. Recommendation
The original Random Forest model is recommended when prediction
accuracy is the main priority.

The 10-component PCA model may be considered when reducing
feature dimensions is important and a small loss in predictive
performance is acceptable.

The 3-component model is not recommended for this task because
its prediction error is considerably higher.

## 7. Conclusion
PCA successfully reduced the dimensionality of the dataset.
However, the experiment shows that preserving variance does
not necessarily guarantee the same predictive performance.
The original Random Forest remains the strongest model based
on the evaluated test results.
