import pandas as pd
import numpy as np

from sklearn.preprocessing import MinMaxScaler
import joblib

from tensorflow.keras.models import Sequential # type: ignore
from tensorflow.keras.layers import LSTM, Dense # type: ignore

print("Loading dataset...")

# Read CSV
df = pd.read_csv("dataset/sales.csv")

print(df.head())

# Use only total column
data = df["total"].values.reshape(-1, 1)

# Normalize data
scaler = MinMaxScaler()
scaled_data = scaler.fit_transform(data)

# Save scaler
joblib.dump(scaler, "ml/scaler.pkl")

print("Scaler saved.")

# Create sequences
X = []
y = []

sequence_length = 3

for i in range(sequence_length, len(scaled_data)):
    X.append(scaled_data[i-sequence_length:i])
    y.append(scaled_data[i])

X = np.array(X)
y = np.array(y)

print("Training samples:", len(X))

# Build LSTM Model
model = Sequential()

model.add(LSTM(50, input_shape=(X.shape[1], 1)))

model.add(Dense(1))

model.compile(
    optimizer="adam",
    loss="mse"
)

print("Training model...")

model.fit(
    X,
    y,
    epochs=20,
    batch_size=1,
    verbose=1
)

# Save model
model.save("ml/sales_model.keras")

print("Model saved successfully!")