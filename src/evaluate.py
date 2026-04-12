from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

def evaluate_model(y_true, y_pred):
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    r2 = r2_score(y_true, y_pred)

    print("\n📊 MODEL PERFORMANCE")
    print("----------------------")
    print("RMSE:", round(rmse, 2))
    print("R2 Score:", round(r2, 3))

    if r2 < 0:
        print("⚠️ Model is underfitting. Improve features.")
    elif r2 < 0.5:
        print("⚠️ Moderate performance. Can improve.")
    else:
        print("✅ Good model performance!")

    return rmse, r2