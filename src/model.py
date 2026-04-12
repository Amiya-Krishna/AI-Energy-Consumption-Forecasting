from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

def train_model(df):
    # 🔥 USE ALL FEATURES (FIXED)
    X = df[['hour', 'day', 'month', 'weekday',
            'lag_1', 'lag_2', 'lag_3', 'rolling_mean_3']]
    
    y = df['Consumption']

    # Time-series split (no shuffle)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    # 🔥 Improved Model
    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=10,
        random_state=42
    )

    model.fit(X_train, y_train)

    return model, X_test, y_test


def predict(model, X):
    return model.predict(X)