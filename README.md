# Customer Segmentation & Churn Prediction using Machine Learning

## Project Overview
This project focuses on analyzing customer behavior using clustering techniques and building a predictive model to identify customers likely to churn. Customer segmentation helps businesses understand different groups of customers and design strategies to retain them.

The project uses clustering algorithms to segment customers and a Random Forest model to predict churn.

---

## Objectives
- Segment customers based on behavioral data
- Identify different customer groups
- Build predictive models for churn prediction
- Evaluate model performance using multiple metrics
- Provide business recommendations based on findings

---

## Dataset
Dataset used: **customer_churn.csv**

Features include:
- Tenure
- MonthlyCharges
- TotalCharges
- Contract
- PaymentMethod
- PaperlessBilling
- SeniorCitizen
- Churn (Target Variable)

Rows: 500  
Columns: 9

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Seaborn
- Jupyter Notebook

---

## Project Structure
customer-segmentation-ml
│
├── data
│ └── customer_churn.csv
│
├── notebooks
│ └── customer_segmentation.ipynb
│
├── src
│ ├── data_preprocessing.py
│ ├── clustering.py
│ ├── modeling.py
│ ├── evaluation.py
│ └── visualization.py
│
├── results
│ ├── model_evaluation_results.csv
│ └── segment_profiles.csv
│
├── reports
│ └── business_recommendations.md
│
├── requirements.txt
└── README.md


---

## Machine Learning Techniques Used

### 1. Clustering Algorithms
- K-Means Clustering
- Hierarchical Clustering
- DBSCAN Clustering

These algorithms help group customers with similar characteristics.

---

### 2. Prediction Model
Random Forest Classifier was used to predict customer churn.

---

### 3. Model Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1 Score

These metrics help evaluate the performance of the classification model.

---

### 4. Hyperparameter Tuning
GridSearchCV was used to optimize Random Forest parameters.

---

## Results

Example model performance:

| Metric | Score |
|------|------|
| Accuracy | 0.89 |
| Precision | 0.87 |
| Recall | 0.86 |
| F1 Score | 0.86 |

---

## Customer Segments

Example segments discovered:

1️⃣ Loyal Customers  
Long tenure and low churn probability

2️⃣ At-Risk Customers  
High monthly charges and higher churn probability

3️⃣ New Customers  
Low tenure and moderate churn risk

---

## Business Recommendations

### Loyal Customers
Offer loyalty rewards and premium plans.

### At-Risk Customers
Provide discounts and retention campaigns.

### New Customers
Improve onboarding experience and support.

---

## Setup Instructions

Clone the repository


git clone https://github.com/Akhand-3110/customer-segmentation-ml.git


Install dependencies


pip install -r requirements.txt


Run Jupyter Notebook


jupyter notebook


Open


notebooks/customer_segmentation.ipynb


---

## Future Improvements

- Deploy model using Streamlit dashboard
- Use larger datasets
- Apply advanced clustering techniques
- Add feature engineering

---

## Author

Akhand Pratap Singh  
B.Tech Computer Science (AI)  
Pranveer Singh Institute of Technology