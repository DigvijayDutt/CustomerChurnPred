import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import shap
from streamlit.components.v1 import components
dataframe = pd.read_csv("./WA_Fn-UseC_-Telco-Customer-Churn.csv")
ds = dataframe.dropna()
le = LabelEncoder()
for col in ds.select_dtypes(include = ["object"]):
    ds[col] = le.fit_transform(ds[col])

X = ds.drop("Churn", axis=1)
y = ds["Churn"]

sc = StandardScaler()
X_scaled = sc.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

rf = RandomForestClassifier().fit(X_train, y_train)

st.title("📈 Customer Churn Prediction Dashboard")

uploaded_file = st.file_uploader("Upload your CSV", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("Data Preview", df.head())

    for col in df.select_dtypes(include=['object']):
        df[col] = le.fit_transform(df[col])
    X = df.drop('Churn', axis=1)
    y = df['Churn']
    X_scaled = sc.transform(X)

    churn_probs = rf.predict_proba(X_scaled)[:, 1]
    df['Churn_Probability'] = churn_probs
    st.subheader("Predicted Churn Probabilities")
    st.write(df[['customerID', 'Churn_Probability']])

