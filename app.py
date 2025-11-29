# app/app.py
import streamlit as st
import pandas as pd
import joblib
import os

MODEL_PATH = os.path.join('models','xgb_model.joblib')
SCALER_PATH = os.path.join('models','scaler.joblib')

@st.cache_resource
def load_artifacts():
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    return model, scaler

st.title("Fraud Detection — Demo")

model, scaler = load_artifacts()

uploaded = st.file_uploader("Upload transactions CSV", type=["csv","parquet"])
if uploaded is not None:
    # read CSV or parquet
    if uploaded.name.endswith('.parquet'):
        df = pd.read_parquet(uploaded)
    else:
        df = pd.read_csv(uploaded)

    st.write("Sample data (first 5 rows):")
    st.dataframe(df.head())

    # ensure model features exist
    required = ['amount','amount_log','hour','dayofweek','user_mean_5']
    if not all(col in df.columns for col in required):
        st.error(f"Missing required columns. Required: {required}")
    else:
        X = df[required].copy()
        Xs = scaler.transform(X)
        probs = model.predict_proba(Xs)[:,1]
        df['fraud_score'] = probs
        st.success("Scoring complete — top risky transactions:")
        st.dataframe(df.sort_values('fraud_score', ascending=False).head(20))

        # option to download scored CSV
        st.download_button("Download scored CSV", data=df.to_csv(index=False), file_name="scored_transactions.csv")
