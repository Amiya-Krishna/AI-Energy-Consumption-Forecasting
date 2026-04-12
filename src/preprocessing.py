import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df

def clean_data(df):
    # Convert to datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # Sort data (VERY IMPORTANT for time series)
    df = df.sort_values(by='timestamp')

    # Rename column (ensure consistency)
    if 'energy' in df.columns:
        df.rename(columns={'energy': 'Consumption'}, inplace=True)

    # Drop missing
    df = df.dropna()

    return df