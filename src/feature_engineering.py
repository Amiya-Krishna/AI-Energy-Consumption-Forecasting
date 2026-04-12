def create_features(df):
    # Time features
    df['hour'] = df['timestamp'].dt.hour
    df['day'] = df['timestamp'].dt.day
    df['month'] = df['timestamp'].dt.month
    df['weekday'] = df['timestamp'].dt.weekday

    # 🔥 Lag Features (IMPORTANT)
    df['lag_1'] = df['Consumption'].shift(1)
    df['lag_2'] = df['Consumption'].shift(2)
    df['lag_3'] = df['Consumption'].shift(3)

    # 🔥 Rolling Mean
    df['rolling_mean_3'] = df['Consumption'].rolling(window=3).mean()

    # Drop NaN rows created by lagging
    df = df.dropna()

    return df