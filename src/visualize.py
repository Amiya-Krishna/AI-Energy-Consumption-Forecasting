import matplotlib.pyplot as plt
import os

def plot_results(y_test, y_pred):
    os.makedirs("outputs", exist_ok=True)

    plt.figure()
    plt.plot(y_test.values, label="Actual")
    plt.plot(y_pred, label="Predicted")
    plt.legend()
    plt.title("Energy Forecasting")

    plt.savefig("outputs/prediction_plot.png")
    print("📈 Graph saved → outputs/prediction_plot.png")