import os
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(os.getenv('DB_URI'))
df = pd.read_parquet('data/processed.parquet')

# select and cast columns to match your schema
trans_df = df[['user_id','merchant_id','device_id','amount','trans_time','is_fraud']].copy()

#convert is_fraud from boolean to int type
trans_df['is_fraud'] = df['is_fraud'].astype(int)

# to_sql (method='multi' for speed)
trans_df.to_sql('transactions', engine, if_exists='append', index=False)
print('Ingested', len(trans_df), 'rows into transactions')