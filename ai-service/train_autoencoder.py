import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from autoencoder import build_autoencoder

# -------- LOAD DATA --------
print("Loading dataset...")
df = pd.read_csv("data/cicids.csv", skiprows=4)

df.columns = df.columns.str.strip()

# -------- CLEAN DATA --------
df.replace([np.inf, -np.inf], np.nan, inplace=True)
df.dropna(inplace=True)

# -------- USE ONLY NORMAL DATA --------
df = df[df['Label'] == 'BENIGN']

# -------- SELECT FEATURES (IMPORTANT) --------
X = df[['Total Fwd Packets', 'Total Length of Fwd Packets']]

# -------- NORMALIZE --------
scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)

# -------- BUILD MODEL --------
autoencoder = build_autoencoder()

# -------- TRAIN --------
print("Training autoencoder...")

autoencoder.fit(
    X_scaled,
    X_scaled,
    epochs=10,
    batch_size=64,
    validation_split=0.2
)

# -------- SAVE MODEL --------
autoencoder.save("autoencoder.h5")

print("✅ Autoencoder trained and saved")