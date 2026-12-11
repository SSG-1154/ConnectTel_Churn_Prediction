# ConnectTel Customer Churn Prediction
## Business Insights and Recommendations

### 1. Project Overview

The objective of this project is to predict customer churn using Machine Learning and identify customers who may leave ConnectTel.

Two Machine Learning models were evaluated:
- Logistic Regression
- Random Forest

Logistic Regression was selected as the best model based on its F1 Score.

### 2. Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 73.81% |
| Precision | 50.43% |
| Recall | 78.34% |
| F1 Score | 61.36% |

The model correctly identified 293 out of 374 actual churn customers.

### 3. Key Business Insights

Based on the Logistic Regression feature coefficients:

1. **Fiber Optic Internet:** Shows a strong positive association with churn predictions.
2. **Month-to-Month Contracts:** Customers with month-to-month contracts show higher predicted churn risk.
3. **Customer Tenure:** Longer tenure is associated with lower predicted churn risk.
4. **Two-Year Contracts:** Shows a negative association with churn predictions.
5. **Monthly Charges:** Shows a negative coefficient in this trained model.
6. **Total Charges:** Shows a positive coefficient in this trained model.

These are model associations, not proof of direct causation.

### 4. Business Recommendations

**Recommendation 1: Improve Customer Retention**

Identify customers with month-to-month contracts and provide suitable long-term contract benefits.

**Recommendation 2: Focus on New Customers**

Provide onboarding assistance, regular follow-ups, and early customer support to customers with shorter tenure.

**Recommendation 3: Improve Fiber Optic Experience**

Investigate service quality, customer complaints, connectivity issues, and satisfaction among fiber optic customers.

**Recommendation 4: Personalized Retention Offers**

Use customer preferences and service usage to recommend relevant upgrades, support plans, or discounts.

**Recommendation 5: Monitor High-Risk Customers**

Use the churn prediction model to create a list of customers who may need retention support.

### 5. Model Limitations

- Model accuracy is 73.81%.
- Precision is 50.43%, so some customers predicted to churn may actually stay.
- The model may not identify every customer who will churn.
- Feature coefficients show associations and do not establish causation.
- Model performance should be monitored on new customer data.

### 6. Conclusion

The ConnectTel Customer Churn Prediction project demonstrates how Machine Learning can help identify customers at risk of leaving a telecom service provider.

Logistic Regression achieved a recall of 78.34% and an F1 Score of 61.36%.

The model can support customer retention strategies by helping the business identify potential churn customers and plan targeted retention activities.
