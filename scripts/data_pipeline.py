import pandas as pd
import sqlite3
import os

# Configuration
RAW_DATA_PATH = 'data/raw/indian_ecommerce_data.csv'
DB_PATH = 'database/retail_data.db'

def run_etl():
    print("🚀 Starting SmartRetail-Engine Pipeline...")
    
    # 1. EXTRACT
    if not os.path.exists(RAW_DATA_PATH):
        print(f"❌ Error: File not found at {RAW_DATA_PATH}!")
        return
    df = pd.read_csv(RAW_DATA_PATH)
    
    # 2. TRANSFORM (Fixed with your actual column names)
    print("🧹 Transforming and cleaning data...")
    
    # These now match your printed terminal output exactly
    DATE_COL = 'order_date'      
    REV_COL = 'revenue'    
    DISC_COL = 'discount_percent'

    try:
        # Convert date and handle missing values
        df[DATE_COL] = pd.to_datetime(df[DATE_COL])
        df[DISC_COL] = df[DISC_COL].fillna(df[DISC_COL].median())
        
        # Calculate Price Elasticity (Business Metric)
        df['price_elasticity'] = df[REV_COL] / (df[DISC_COL] + 1)
        print("✅ Feature engineering complete.")
    except KeyError as e:
        print(f"❌ Column Name Error: Could not find {e}. Check your CSV headers!")
        return

    # 3. LOAD
    conn = sqlite3.connect(DB_PATH)
    df.to_sql('cleaned_retail_data', conn, if_exists='replace', index=False)
    conn.close()
    print(f"✅ Pipeline Success! Data loaded into {DB_PATH}")

if __name__ == "__main__":
    run_etl()