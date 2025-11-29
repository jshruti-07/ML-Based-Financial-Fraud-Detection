import pandas as pd
import numpy as np
import sys

def load_and_transform(path):
    df = pd.read_csv(path)
    df['trans_time'] = pd.to_datetime(df['time'], unit='s', origin='2013-09-01')
    df.rename(columns={'class':'is_fraud','Amount':'amount'}, inplace=True)
    df['hour'] = df['trans_time'].dt.hour
    df['dayofweek'] = df['trans_time'].dt.dayofweek
    df['amount_log'] = np.log1p(df['amount'])
    # create synthetic user/device/merchant mapping for demo
    df['user_id'] = np.random.randint(1, 2000, size=len(df))
    df['merchant_id'] = np.random.randint(1, 500, size=len(df))
    df['device_id'] = np.random.randint(1, 1000, size=len(df))
    return df


if __name__ == "__main__":
    df = load_and_transform(sys.argv[1])
    df.to_parquet('data/processed.parquet', index=False)
    print('Saved data/processed.parquet')