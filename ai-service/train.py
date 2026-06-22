import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.model_selection import train_test_split
from model import build_lstm_model

# ---------------- LOAD DATA ----------------
print("Loading dataset...")

df = pd.read_csv("data/cicids.csv", skiprows=4)   # 👉 change path if needed

# ---------------- CLEAN DATA ----------------
df.columns = df.columns.str.strip()

# Replace infinities
df.replace([np.inf, -np.inf], np.nan, inplace=True)
df.dropna(inplace=True)

# ---------------- LABEL ENCODING ----------------
print("Encoding labels...")

df['Label'] = df['Label'].apply(lambda x: 0 if x == "BENIGN" else 1)

# ---------------- FEATURE SELECTION ----------------
X = df.drop(columns=['Label'])
y = df['Label']

# Convert to numeric
X = X.select_dtypes(include=[np.number])

# ---------------- NORMALIZATION ----------------
scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)

# ---------------- TRAIN TEST SPLIT ----------------
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# ---------------- RESHAPE FOR LSTM ----------------
# LSTM expects 3D input: (samples, timesteps, features)
X_train = X_train.reshape(X_train.shape[0], 1, X_train.shape[1])
X_test = X_test.reshape(X_test.shape[0], 1, X_test.shape[1])

# ---------------- BUILD MODEL ----------------
model = build_lstm_model((1, X_train.shape[2]))

# ---------------- TRAIN ----------------
print("Training model...")

model.fit(
    X_train,
    y_train,
    epochs=5,
    batch_size=64,
    validation_data=(X_test, y_test)
)

# ---------------- SAVE MODEL ----------------
model.save("ids_model.h5")

print("✅ Model trained and saved as ids_model.h5")