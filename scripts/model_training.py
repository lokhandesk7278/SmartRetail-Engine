import pandas as pd
import sqlite3
from sklearn.linear_model import LinearRegression
import pickle

def train_model():
    print("🤖 Training demand forecasting model...")
    conn = sqlite3.connect('database/retail_data.db')
    
    # We use 'discount_percent' to match your data
    df = pd.read_sql("SELECT revenue, discount_percent, price_elasticity FROM cleaned_retail_data", conn)
    conn.close()

    X = df[['discount_percent', 'price_elasticity']]
    y = df['revenue']

    model = LinearRegression()
    model.fit(X, y)

    with open('scripts/demand_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("✅ Model trained and saved as demand_model.pkl")

if __name__ == "__main__":
    train_model()