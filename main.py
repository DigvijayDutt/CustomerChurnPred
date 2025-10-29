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

    
    st.subheader("Churn Distribution")
    fig, ax = plt.subplots()
    with st.spinner("Loading...", show_time = True):
        sns.histplot(df['Churn_Probability'], bins=20, kde=True, ax=ax)
        st.pyplot(fig)

    top_risks = df.sort_values("Churn_Probability", ascending=False).head(10)
    st.subheader("🚨 Top 10 At-Risk Customers")
    with st.spinner("Writing Values...", show_time = True):
        st.table(top_risks[['customerID', 'Churn_Probability']])


    st.subheader("🧠 SHAP Feature Importance")
    with st.spinner("Loading...", show_time = True):
        explainer = shap.Explainer(rf, X)
        shap_values = explainer(X)
        fig_shap = shap.summary_plot(shap_values, X, plot_type="bar", show=False)
        st.pyplot(plt.gcf())
