import numpy as np
import pandas as pd
import joblib
from tensorflow.keras.models import load_model # type: ignore

# Load trained model
model = load_model("ml/sales_model.keras")

# Load scaler
scaler = joblib.load("ml/scaler.pkl")


def predict_sales():
    # Read dataset
    df = pd.read_csv("dataset/sales.csv")

    # Get only total column
    data = df["total"].values.reshape(-1, 1)

    # Take the last 3 sales values
    last_values = data[-3:]

    # Scale the values
    scaled_values = scaler.transform(last_values)

    # Reshape for LSTM
    X = np.array([scaled_values])

    # Predict
    prediction = model.predict(X, verbose=0)

    # Convert back to original value
    predicted_value = scaler.inverse_transform(prediction)

    return round(float(predicted_value[0][0]), 2)


# Run directly for testing
if __name__ == "__main__":
    print("Predicted Sales:", predict_sales())