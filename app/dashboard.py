import streamlit as st
import pandas as pd
import sqlite3
import pickle

st.set_page_config(page_title="SmartRetail-Engine", layout="wide")
st.title("📊 SmartRetail-Engine: India Growth Analytics")

conn = sqlite3.connect('database/retail_data.db')
df = pd.read_sql('SELECT * FROM cleaned_retail_data', conn)
conn.close()

st.subheader("Regional Revenue Performance")
st.bar_chart(df.groupby('state')['revenue'].sum())

st.sidebar.header("Demand Predictor")
discount = st.sidebar.slider("Simulate Discount %", 0, 50, 10)

# Updated prediction logic in app/dashboard.py
with open('scripts/demand_model.pkl', 'rb') as f:
    model = pickle.load(f)
    avg_elasticity = df['price_elasticity'].mean()
    
    # Create a small DataFrame to match training format
    input_data = pd.DataFrame([[discount, avg_elasticity]], 
                               columns=['discount_percent', 'price_elasticity'])
    
    prediction = model.predict(input_data)
    st.sidebar.metric("Predicted Revenue", f"₹{prediction[0]:,.2f}")