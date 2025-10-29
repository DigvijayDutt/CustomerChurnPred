📊 Customer Churn Prediction Dashboard

An interactive Streamlit dashboard for predicting customer churn using a Random Forest Classifier trained on the Telco Customer Churn dataset.
This app allows users to upload their own CSV files, visualize churn probabilities, and analyze feature importance using SHAP (SHapley Additive exPlanations).

🚀 Features

📁 Upload your own CSV dataset
Upload a file in the same format as the Telco Customer Churn dataset to get predictions.

🔍 Churn probability predictions
The app calculates the probability of each customer churning.

📉 Churn distribution visualization
Displays a histogram of churn probabilities using Seaborn.

⚠️ Top 10 at-risk customers
Automatically lists the customers most likely to churn.

🧠 Explainable AI (SHAP)
Generates a SHAP summary plot to interpret model feature importance.

🧩 Tech Stack
Category	Technology
Frontend	Streamlit

Data Handling	Pandas
, NumPy

Machine Learning	Scikit-learn
, Random Forest Classifier

Visualization	Matplotlib
, Seaborn
, SHAP
📦 Installation

Clone this repository and install dependencies:

git clone https://github.com/yourusername/customer-churn-dashboard.git
cd customer-churn-dashboard
pip install -r requirements.txt

Example requirements.txt
streamlit
pandas
scikit-learn
matplotlib
seaborn
shap

▶️ Usage

Run the Streamlit app locally:

streamlit run app.py


Then open your browser at http://localhost:8501

📁 Project Structure
customer-churn-dashboard/
│
├── app.py                             # Main Streamlit app
├── WA_Fn-UseC_-Telco-Customer-Churn.csv  # Sample dataset
├── requirements.txt                    # Dependencies
└── README.md                           # Project documentation

📊 Example Output
1. Upload Dataset

Easily upload your Telco Customer Churn dataset.

2. Predicted Churn Probabilities

Displays each customer's predicted churn likelihood.

3. Churn Distribution

A histogram of predicted churn probabilities.

4. Top 10 At-Risk Customers

Lists customers with the highest churn probability.

5. SHAP Feature Importance

Shows which features contribute most to churn.

📘 Dataset Information

Dataset: Telco Customer Churn
Source: IBM Sample Data

Each row represents a customer, with various features like tenure, monthly charges, and services subscribed.
The target column “Churn” indicates whether the customer left the company.

⚙️ Model Workflow

Label Encoding: Converts categorical features to numerical values.

Standard Scaling: Normalizes feature distributions.

Train-Test Split: 80% training / 20% testing.

Model Training: Random Forest Classifier.

Prediction & Visualization: Generates churn probabilities and SHAP plots.

📈 Screenshot (Optional)

Add a screenshot of your Streamlit app interface here:

![Dashboard Screenshot](images/dashboard.png)

💡 Future Enhancements

Add support for multiple ML models (e.g., XGBoost, Logistic Regression)

Deploy to Streamlit Cloud, Vercel, or Azure

Add real-time API endpoint for model inference

Improve UI styling and add interactive filters
